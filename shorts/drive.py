"""큰 파일(영상)을 구글 드라이브에 올리기 — OAuth + 이어올리기(resumable) 방식.

드라이브 커넥터는 파일 내용을 글자로 직접 보내야 해서 수십 MB 영상은 못 올림 → 이 도구로 올림.

사용:  python -m shorts.drive env <파일1> [파일2 ...] [--folder 폴더이름] [--in 부모폴더이름] [--names 이름1 이름2 ...]
  - --folder: 내 드라이브 맨 위에 그 이름의 폴더를 새로 만들어 그 안에 올림 (묶음마다 한 폴더, 2026-11-12)
  - --in: --folder 를 맨 위 대신 이 이름의 폴더 안에 만듦 (예: --in "도파민 쇼츠"). 이 도구가 볼 수 있는 폴더여야 함
          (drive.file 권한 = 이 도구가 만든 폴더). 커넥터로 옮기지 않아도 됨 (2026-12-08)
  - 인증(한 번만 설정, 매번 토큰 필요 없음): 환경 설정의 환경 변수
        GDRIVE_CLIENT_ID, GDRIVE_CLIENT_SECRET, GDRIVE_REFRESH_TOKEN  (권한 범위: drive.file)
    이 값으로 매번 새 액세스 토큰을 자동 발급. 토큰·키를 채팅에 붙여 달라고 하지 말 것.
  - 'env' 대신 액세스 토큰이 든 파일 경로를 줘도 됨(1시간 유효).
  - 결과: 내 드라이브 맨 위에 올라감(파일 id 출력). 폴더 이동은 드라이브 커넥터 update_file(parentId) 로.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


def access_token() -> str:
    """환경 변수의 리프레시 토큰으로 새 액세스 토큰 발급."""
    import os

    import requests
    need = ("GDRIVE_CLIENT_ID", "GDRIVE_CLIENT_SECRET", "GDRIVE_REFRESH_TOKEN")
    miss = [k for k in need if not os.environ.get(k)]
    if miss:
        raise SystemExit("환경 변수가 없습니다: " + ", ".join(miss))
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["GDRIVE_CLIENT_ID"], "client_secret": os.environ["GDRIVE_CLIENT_SECRET"],
        "refresh_token": os.environ["GDRIVE_REFRESH_TOKEN"], "grant_type": "refresh_token"}, timeout=30)
    r.raise_for_status()
    return r.json()["access_token"]


FOLDER_MIME = "application/vnd.google-apps.folder"


def folder(token: str, name: str, parent: str | None = None) -> str:
    """폴더를 만들고 id 를 돌려줌 (drive.file 권한으로 가능). parent 가 없으면 내 드라이브 맨 위."""
    import requests
    r = requests.post("https://www.googleapis.com/drive/v3/files?fields=id,name",
                      headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8"},
                      data=json.dumps({"name": name, "mimeType": FOLDER_MIME, **({"parents": [parent]} if parent else {})}).encode(), timeout=60)
    r.raise_for_status()
    return r.json()["id"]


def find_folder(token: str, name: str) -> str:
    """이 도구가 볼 수 있는 폴더 중 이름이 같은 것 하나의 id. 없거나 여럿이면 쉬운 말로 멈춤."""
    import requests
    q = "name = '%s' and mimeType = '%s' and trashed = false" % (name.replace("\\", "\\\\").replace("'", "\\'"), FOLDER_MIME)
    r = requests.get("https://www.googleapis.com/drive/v3/files", params={"q": q, "fields": "files(id,name)"},
                     headers={"Authorization": f"Bearer {token}"}, timeout=30)
    r.raise_for_status()
    hits = r.json().get("files", [])
    if len(hits) != 1:
        raise SystemExit(f"드라이브에서 '{name}' 폴더를 {'찾지 못함' if not hits else f'{len(hits)}개 찾음'} → --in 없이 올린 뒤 직접 옮겨 주세요")
    return hits[0]["id"]


def parse_args(argv: list[str]) -> dict:
    """env|토큰파일 <파일…> [--folder 이름] [--in 부모] [--names 이름…] → 나눈 값 (--names 는 맨 뒤)."""
    names: list[str] = []
    if "--names" in argv:
        i = argv.index("--names")
        argv, names = argv[:i], argv[i + 1:]
    opt = {}
    for key in ("--folder", "--in"):
        if key in argv:
            i = argv.index(key)
            opt[key], argv = argv[i + 1], argv[:i] + argv[i + 2:]
    return {"auth": argv[0], "files": argv[1:], "names": names, "folder": opt.get("--folder"), "inside": opt.get("--in")}


def upload(token: str, path: Path, name: str | None = None, mime: str = "video/mp4", parent: str | None = None) -> dict:
    import requests
    size = path.stat().st_size
    r = requests.post(
        "https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&fields=id,name,size",
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Type": mime, "X-Upload-Content-Length": str(size)},
        data=json.dumps({"name": name or path.name, "mimeType": mime, **({"parents": [parent]} if parent else {})}).encode(), timeout=60)
    r.raise_for_status()
    with open(path, "rb") as f:
        u = requests.put(r.headers["Location"], data=f,
                         headers={"Content-Length": str(size), "Content-Type": mime}, timeout=1800)
    u.raise_for_status()
    return u.json()


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 1
    a = parse_args(argv)
    names, fold = a["names"], a["folder"]
    token = access_token() if a["auth"] == "env" else Path(a["auth"]).read_text().strip()
    top = find_folder(token, a["inside"]) if a["inside"] else None
    parent = folder(token, fold, top) if fold else top
    if parent:
        print("FOLDER", parent, (a["inside"] + "/" if a["inside"] else "") + (fold or ""))
    files = [Path(p) for p in a["files"]]
    for k, p in enumerate(files):
        mime = {".txt": "text/plain", ".srt": "text/plain", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".png": "image/png"}.get(p.suffix.lower(), "video/mp4")
        info = upload(token, p, names[k] if k < len(names) else None, mime, parent)
        print("OK", info["id"], info.get("size"), info["name"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
