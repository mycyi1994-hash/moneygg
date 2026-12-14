"""언리얼 엔진 5 안에서 돌리는 스크립트 — m3d 장면 하나를 같은 카메라로 다시 찍어 PNG 묶음으로 렌더.

사용자 PC(윈도우 · UE 5.8.4 · D:\\M3D\\M3D.uproject)에서 첫 연결하며 고침 (2026-11-02).

입력: output/m3d/unreal/<편>/<장면>.json  (python -c "from shorts.motion.m3d import export_cams; ...")
      프레임마다 카메라 위치·바라보는 점(언리얼 좌표 cm)·세로 화각. three.js 장면과 같은 자리라 HUD 이름표가 그대로 맞음.
출력: shorts/motion/web/assets/unreal/<편>/<장면>/0001.png … (1080×1000) → m3d 가 그 장면만 언리얼 그림으로 바꿔 씀.

돌리는 법 (윈도우, 두 단계 — -ExecutePythonScript 는 스크립트가 끝나면 에디터를 닫아 비동기 렌더가 잘리므로 나눔):
  ① 장면·시퀀스·렌더 설정 만들어 저장:
     "D:\\UE_5.8\\Engine\\Binaries\\Win64\\UnrealEditor.exe" "D:\\M3D\\M3D.uproject" ^
        -ExecutePythonScript="D:/CRTmovieyoutube/shorts/unreal/build_shot.py cooper stairs" -unattended
  ② Movie Render Queue 커맨드라인 렌더 (끝나면 스스로 닫힘):
     "D:\\UE_5.8\\Engine\\Binaries\\Win64\\UnrealEditor.exe" "D:\\M3D\\M3D.uproject" /Game/M3D/Maps/Cooper_Sky -game ^
        -LevelSequence=/Game/M3D/Sequences/SEQ_cooper_stairs -MoviePipelineConfig=/Game/M3D/Render/MRQ_cooper_stairs ^
        -windowed -resx=1080 -resy=1000 -unattended -log
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import unreal

REPO = Path(__file__).resolve().parents[2]
# 장면마다 쓸 소재 — 전부 무료(CC0·퍼블릭 도메인·무료 표시 Fab·Sketchfab CC0/CC-BY). 가져온 뒤 콘텐츠 브라우저 경로로 바꿔 적음 (없으면 회색 상자)
ASSETS = {
    "cooper/stairs": {
        "map": "/Game/M3D/Maps/Cooper_Sky",
        "plane": "/Game/M3D/Props/SM_Trijet",                    # 꼬리 엔진 3개 여객기 (Sketchfab CC0/CC-BY 또는 직접 조립, 로고 없음), 뱃머리 = +X
        "person": "/Game/Characters/Mannequins/Meshes/SKM_Manny",  # 실루엣만 (얼굴 안 보임)
        "rain": "/Game/M3D/FX/NS_Rain",                          # Niagara 비 (기본 템플릿에서 만든 것)
        "ground_z": -42000,                                       # 숲 높이 (three.js y -420 m)
        "night": True,
    },
}


def _load(path):
    return unreal.EditorAssetLibrary.load_asset(path) if path and unreal.EditorAssetLibrary.does_asset_exist(path) else None


def _spawn(cls, loc=(0, 0, 0), rot=(0, 0, 0)):
    sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    return sub.spawn_actor_from_class(cls, unreal.Vector(*loc), unreal.Rotator(*rot))


def _mesh(asset, loc=(0, 0, 0), rot=(0, 0, 0), scale=1.0, stand_in=(100, 100, 100)):
    """정적 메시 배치. 소재가 아직 없으면 같은 크기의 회색 상자로 대신 (카메라·구도 확인용)."""
    a = _spawn(unreal.StaticMeshActor, loc, rot)
    mesh = _load(asset) if isinstance(asset, str) else None
    if not isinstance(mesh, unreal.StaticMesh):
        mesh = _load("/Engine/BasicShapes/Cube")
        a.set_actor_scale3d(unreal.Vector(stand_in[0] / 100, stand_in[1] / 100, stand_in[2] / 100))
    else:
        a.set_actor_scale3d(unreal.Vector(scale, scale, scale))
    a.static_mesh_component.set_static_mesh(mesh)
    return a


def _fresh(path):
    """다시 돌릴 때 같은 이름의 맵·시퀀스가 있으면 지우고 새로 만듦."""
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        unreal.EditorAssetLibrary.delete_asset(path)


def build_world(cfg):
    """밤하늘: 대기·구름·안개(볼류메트릭)·달빛·스카이라이트 + 비행기·사람·비·숲 바닥."""
    les = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
    if unreal.EditorAssetLibrary.does_asset_exist(cfg["map"]):              # 다시 돌릴 때: 맵을 열어 안의 액터를 다 비우고 새로 채움
        les.load_level(cfg["map"])
        sub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
        sub.destroy_actors(sub.get_all_level_actors())
    elif not les.new_level(cfg["map"]):
        raise RuntimeError(f"새 레벨을 못 만듦: {cfg['map']}")
    _spawn(unreal.SkyAtmosphere)
    _spawn(unreal.VolumetricCloud)
    fog = _spawn(unreal.ExponentialHeightFog)
    fc = fog.component
    fc.set_editor_property("fog_density", 0.04)
    fc.set_editor_property("enable_volumetric_fog", True)
    fc.set_editor_property("fog_inscattering_luminance", unreal.LinearColor(0.02, 0.03, 0.05, 1))
    moon = _spawn(unreal.DirectionalLight, rot=(0, -35, 40))
    lc = moon.light_component
    lc.set_editor_property("intensity", 0.6 if cfg.get("night") else 10)
    lc.set_editor_property("light_color", unreal.Color(170, 195, 255, 255))
    lc.set_editor_property("atmosphere_sun_light", True)
    sky = _spawn(unreal.SkyLight)
    sky.light_component.set_editor_property("real_time_capture", True)
    _mesh(cfg.get("plane"), (0, 0, 0), stand_in=(4600, 400, 400))           # 727 ≈ 46 m
    _mesh(cfg.get("person"), (-2150, 0, -460), stand_in=(50, 50, 180))
    _mesh(None, (0, 0, cfg.get("ground_z", -42000)), stand_in=(400000, 400000, 100))
    rain = _load(cfg.get("rain"))
    if rain:
        n = _spawn(unreal.NiagaraActor, (0, 0, 3000))
        n.niagara_component.set_asset(rain)


def build_sequence(shot, cam_json, out_dir):
    """카메라 JSON → 레벨 시퀀스(30fps, 시네 카메라 위치·회전·초점거리 키) → Movie Render Queue PNG."""
    d = json.loads(Path(cam_json).read_text(encoding="utf-8"))
    fps, n = d["fps"], d["frames"]
    tools = unreal.AssetToolsHelpers.get_asset_tools()
    _fresh(f"/Game/M3D/Sequences/SEQ_{d['episode']}_{shot}")
    seq = tools.create_asset(f"SEQ_{d['episode']}_{shot}", "/Game/M3D/Sequences", unreal.LevelSequence, unreal.LevelSequenceFactoryNew())
    seq.set_display_rate(unreal.FrameRate(fps, 1))
    seq.set_playback_start(0)
    seq.set_playback_end(n)
    cam = _spawn(unreal.CineCameraActor)
    cc = cam.get_cine_camera_component()
    fb = cc.get_editor_property("filmback")
    fb.set_editor_property("sensor_width", 25.92)                            # 가로:세로 = 1080:1000
    fb.set_editor_property("sensor_height", 24.0)
    cc.set_editor_property("filmback", fb)
    bind = seq.add_possessable(cam)
    tr = bind.add_track(unreal.MovieScene3DTransformTrack).add_section()
    tr.set_range(0, n)
    ch = tr.get_all_channels()                                               # 위치 x,y,z · 회전 roll,pitch,yaw · 크기 x,y,z
    comp_bind = seq.add_possessable(cc)
    fl = comp_bind.add_track(unreal.MovieSceneFloatTrack)
    fl.set_property_name_and_path("CurrentFocalLength", "CurrentFocalLength")
    fls = fl.add_section()
    fls.set_range(0, n)
    flc = fls.get_all_channels()[0]
    for k, c in enumerate(d["cam"]):
        if "pos" not in c:
            continue
        p, q = unreal.Vector(*c["pos"]), unreal.Vector(*c["target"])
        r = unreal.MathLibrary.find_look_at_rotation(p, q)
        f = unreal.FrameNumber(k)
        for j, v in enumerate((p.x, p.y, p.z, r.roll, r.pitch, r.yaw)):
            ch[j].add_key(f, v)
        flc.add_key(f, (24.0 / 2) / math.tan(math.radians(c["vfov"]) / 2))  # 세로 화각 → 초점거리 (센서 높이 24 mm)
    cut = seq.add_track(unreal.MovieSceneCameraCutTrack).add_section()
    cut.set_range(0, n)
    cut.set_camera_binding_id(seq.get_binding_id(bind))
    unreal.EditorAssetLibrary.save_loaded_asset(seq)
    unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).save_current_level()

    # 렌더 설정은 에셋으로 저장 → 커맨드라인 렌더(-game -LevelSequence -MoviePipelineConfig)가 씀 (맨 위 '돌리는 법' ②)
    cfg_path = f"/Game/M3D/Render/MRQ_{d['episode']}_{shot}"
    _fresh(cfg_path)
    conf = tools.create_asset(cfg_path.rsplit("/", 1)[1], "/Game/M3D/Render", unreal.MoviePipelinePrimaryConfig, None)
    out = conf.find_or_add_setting_by_class(unreal.MoviePipelineOutputSetting)
    out.output_resolution = unreal.IntPoint(1080, 1000)
    out.output_directory = unreal.DirectoryPath(str(out_dir))
    out.file_name_format = "{frame_number}"
    out.zero_pad_frame_numbers = 4
    out.frame_number_offset = 1                                              # 0001.png 부터 (m3d 가 읽는 이름)
    conf.find_or_add_setting_by_class(unreal.MoviePipelineDeferredPassBase)
    conf.find_or_add_setting_by_class(unreal.MoviePipelineImageSequenceOutput_PNG)
    aa = conf.find_or_add_setting_by_class(unreal.MoviePipelineAntiAliasingSetting)
    aa.temporal_sample_count = 8                                             # 비·카메라 흔들림이 부드럽게 (RTX 3080 기준 프레임당 수 초)
    aa.override_anti_aliasing = True
    conf.find_or_add_setting_by_class(unreal.MoviePipelineGameOverrideSetting)  # 렌더용 최고 품질(LOD·텍스처 스트리밍 끔)
    unreal.EditorAssetLibrary.save_loaded_asset(conf)
    unreal.log(f"M3D: 렌더 준비 끝 → 맵 {unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name().split('.')[0]}"
               f" · 시퀀스 {seq.get_path_name().split('.')[0]} · 설정 {cfg_path}")


def main(ep: str, shot: str):
    key = f"{ep}/{shot}"
    cfg = ASSETS[key]
    cam_json = REPO / "output" / "m3d" / "unreal" / ep / f"{shot}.json"
    out_dir = REPO / "shorts" / "motion" / "web" / "assets" / "unreal" / ep / shot
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.glob("*.png"):                                        # 프레임 수가 줄어도 옛 그림이 남지 않게
        old.unlink()
    build_world(cfg)
    build_sequence(shot, cam_json, out_dir)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    main(*(args[:2] or ["cooper", "stairs"]))
