"""폰트·국기 파일을 처음 한 번 내려받아 web/assets 에 보관합니다 (오픈 라이선스)."""

from __future__ import annotations

from pathlib import Path

import requests

WEB_DIR = Path(__file__).parent / "web"
ASSET_DIR = WEB_DIR / "assets"

_PRETENDARD = ("https://raw.githubusercontent.com/orioncactus/pretendard/main/"
               "packages/pretendard/dist/public/static/Pretendard-{w}.otf")
FONTS = {f"Pretendard-{w}.otf": _PRETENDARD.format(w=w)
         for w in ("Black", "ExtraBold", "Bold", "SemiBold", "Medium", "Regular")}
FONTS["BlackHanSans-Regular.ttf"] = ("https://raw.githubusercontent.com/google/fonts/main/"
                                     "ofl/blackhansans/BlackHanSans-Regular.ttf")
for _w in ("ExtraBold", "Bold", "Regular"):
    FONTS[f"NanumMyeongjo-{_w}.ttf"] = ("https://raw.githubusercontent.com/google/fonts/main/"
                                         f"ofl/nanummyeongjo/NanumMyeongjo-{_w}.ttf")
# 썸네일 편마다 다른 글꼴 (2026-11-12 사용자 '글꼴도 좀 더 신경쓰고') — 모두 SIL OFL
FONTS["Hahmlet-VF.ttf"] = "https://raw.githubusercontent.com/google/fonts/main/ofl/hahmlet/Hahmlet%5Bwght%5D.ttf"          # 오픈AI: 대비 큰 세리프
FONTS["IBMPlexSansKR-Bold.ttf"] = "https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsanskr/IBMPlexSansKR-Bold.ttf"   # 엔비디아: 설계된 고딕
FONTS["GowunBatang-Bold.ttf"] = "https://raw.githubusercontent.com/google/fonts/main/ofl/gowunbatang/GowunBatang-Bold.ttf"      # 앤트로픽: 문서 같은 인문 세리프
# 영수증 채널: 고정폭 한글 글꼴 (영수증 프린터 느낌)
for _w in ("Bold", "Regular"):
    FONTS[f"NanumGothicCoding-{_w}.ttf"] = ("https://raw.githubusercontent.com/google/fonts/main/"
                                             f"ofl/nanumgothiccoding/NanumGothicCoding-{_w}.ttf")
FONTS["NanumPenScript-Regular.ttf"] = ("https://raw.githubusercontent.com/google/fonts/main/"
                                       "ofl/nanumpenscript/NanumPenScript-Regular.ttf")   # 손글씨 (종이 콜라주)
FONTS["Gaegu-Bold.ttf"] = ("https://raw.githubusercontent.com/google/fonts/main/"
                           "ofl/gaegu/Gaegu-Bold.ttf")                                  # 굵은 손글씨 (폰에서도 또렷)
# 저작권이 끝난(퍼블릭 도메인) 그림 — 처음 한 번 위키미디어에서 받음
_WM = "https://upload.wikimedia.org/wikipedia/commons/"
IMAGES = {
    "semper_augustus.jpg": _WM + "thumb/c/cc/Semper_Augustus_Tulip_17th_century.jpg/960px-Semper_Augustus_Tulip_17th_century.jpg",
    # 얀 브뤼헐 2세 〈튤립 광풍 풍자〉 c.1640 — 투기꾼을 원숭이로 그림 (원본 1200px)
    "brueghel_monkeys.jpg": _WM + "6/6a/Jan_Brueghel_the_Younger%2C_Satire_on_Tulip_Mania%2C_c._1640.jpg",
    # 헨드릭 폿 〈플로라의 바보 마차〉 1637 — 바람에 밀려가는 마차
    "flora_wagon.jpg": _WM + ("thumb/a/aa/Flora%27s_Wagon_of_Fools_%28Flora%27s_Mallewagen%29_tulipomania%2C_Hendrik_Gerritsz_Pot_c1637.jpg/"
                              "960px-Flora%27s_Wagon_of_Fools_%28Flora%27s_Mallewagen%29_tulipomania%2C_Hendrik_Gerritsz_Pot_c1637.jpg"),
    # 에겐베르거(1822~1897) 〈1637년, 튤립 바람 장사〉 — 술집 거래 장면 (암스테르담 박물관 SA 4920)
    "windhandel.jpg": _WM + "thumb/8/8b/SA_4920-Anno_1637._De_tulpenwindhandel.jpg/960px-SA_4920-Anno_1637._De_tulpenwindhandel.jpg",
}


def _wm(name: str, width: int | None = 1280) -> list[str]:
    """위키미디어 공용 파일 이름 → 내려받을 주소 [줄인 그림, 원본] (주소의 폴더 = 파일 이름 md5 앞 1·2자리)."""
    import hashlib
    from urllib.parse import quote
    name = name.replace(" ", "_")
    h = hashlib.md5(name.encode("utf-8")).hexdigest()
    q = quote(name)
    orig = f"{_WM}{h[0]}/{h[:2]}/{q}"
    relay = "https://i0.wp.com/" + orig.split("://", 1)[1]                 # 위키미디어가 429 로 막힐 때 쓰는 이미지 중계 주소
    return ([f"{_WM}thumb/{h[0]}/{h[:2]}/{q}/{width}px-{q}"] if width else []) + [orig, relay]


# 종이 콜라주 2~9편 그림 (모두 퍼블릭 도메인 — 위키미디어 공용 파일 페이지의 라이선스를 확인함)
IMAGES.update({
    # 1929 대공황: 검은 목요일 증권거래소 앞 군중(1929.10) · 뉴욕타임스 1929.10.30 1면 · 1931 은행 앞 예금 인출 행렬 · 1931 시카고 무료 급식 줄
    "nyse_crowd_1929.jpg": _wm("Crowd_outside_nyse.jpg", None),
    "nyt_19291030.jpg": _wm("19291030_Crash_of_'29_-_New_York_Times.jpg", 1600),
    "bank_run_1931.gif": _wm("American_union_bank.gif", None),
    "soup_kitchen_1931.jpg": _wm("Unemployed_men_queued_outside_a_depression_soup_kitchen_opened_in_Chicago_by_Al_Capone,_02-1931_-_NARA_-_541927.jpg"),
    # 1923 독일: 빵 수레에 몰린 베를린 군중(1923.10, 아장스 뫼리스) · 돈다발로 노는 아이들(Literary Digest 1923.12.8) · 100조 마르크 지폐 · 10억 마르크 덧찍은 1,000마르크
    "berlin_bread_1923.jpg": _wm("Berlin - la foule assiège la voiture d'un boulanger et se dispute le pain à coup de millions de Marks - btv1b9024458p.jpg"),
    "marks_toys_1923.jpg": _wm("Children_using_bundles_of_marks_as_toys_in_Germany,_Literary_Digest_(1923-12-08),_p17.jpg"),
    "note_100billionen.jpg": _wm("100-Billionen-Geldschein.jpg"),
    "billionmarks.jpg": _wm("Billionmarks.jpg", None),
    # 1720 남해 거품: 호가스 〈남해 계획〉(1721) · 워드 〈남해 거품, 1720년 교환 골목〉(1847) · 크넬러풍 뉴턴 초상(1689) · 네덜란드 풍자 판화(1720)
    "hogarth_southsea.png": ["https://images.metmuseum.org/CRDImages/dp/original/DP824513.jpg"]   # 메트로폴리탄 미술관 공개(CC0)
                            + _wm("William_Hogarth_-_The_South_Sea_Scheme.png"),
    "ward_southsea.jpg": _wm("Edward_Matthew_Ward_(1816-1879)_-_The_South_Sea_Bubble,_a_Scene_in_'Change_Alley_in_1720_-_N00432_-_National_Gallery.jpg", None),
    "newton_kneller.jpg": _wm("GodfreyKneller-IsaacNewton-1689.jpg", 1000),
    "bubble_folly.jpg": _wm("Bubble.folly.jpg", None),
    # 일본: 히로시게 〈소토사쿠라다 벤케이보리〉(1856, 지금의 황궁 해자) · 고이즈미 기시오 〈가부토초 증권거래소〉(1937) · 니주바시(1895)
    "hiroshige_moat.jpg": ["https://tile.loc.gov/storage-services/service/pnp/jpd/02900/02924v.jpg"]      # 미국 의회도서관(제한 없음)
                          + _wm("Soto-sakurada bennkeibori kōjimachi LCCN2009631863.jpg"),
    "kabutocho_1937.jpg": _wm("Stock Exchange at Kabutochō; Koizumi Kishio.jpg"),
    "nijubashi_1895.jpg": _wm("The crowd gathered in front of Nijubashi bridge to welcome the Emperor Meiji (1895).jpg"),
})
# 지도: Natural Earth 1:50m 나라 경계 (퍼블릭 도메인) → 유럽만 줄여서 web/assets/geo/europe.json · 세계 world.json
NE50 = ("https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
        "ne_50m_admin_0_countries.geojson")
# npm 패키지 안의 파일: ("npm", 패키지, 버전, 파일경로)
NPM_FONTS = {"Galmuri11-Bold.ttf": ("galmuri", "2.40.3", "package/dist/Galmuri11-Bold.ttf"),
             "Galmuri11.ttf": ("galmuri", "2.40.3", "package/dist/Galmuri11.ttf")}
# 영어 'Mystery Lab' 수식 글꼴 (LaTeX 느낌, KaTeX 동봉 폰트 · MIT)
for _f in ("Main-Regular", "Main-Italic", "Main-Bold", "Math-Italic"):
    NPM_FONTS[f"KaTeX_{_f}.ttf"] = ("katex", "0.16.11", f"package/dist/fonts/KaTeX_{_f}.ttf")
FLAG_URL = "https://raw.githubusercontent.com/lipis/flag-icons/main/flags/{shape}/{code}.svg"


def _download(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    tmp = dest.with_suffix(dest.suffix + ".part")
    tmp.write_bytes(r.content)
    tmp.replace(dest)

# 맥도날드 롱폼: 미국 의회도서관 사진 (캐럴 하이스미스 기록·존 마골리스 로드사이드 아메리카 — 둘 다 "No known restrictions on publication")
_LOC = "https://tile.loc.gov/"
IMAGES.update({
    "mcd_desplaines.jpg": [_LOC + "image-services/iiif/service:pnp:highsm:12900:12949/full/pct:25/0/default.jpg"],   # 맥도날드 1호점(데스플레인스) 박물관 · 15센트 간판
    "mcd_downey.jpg": [_LOC + "storage-services/service/pnp/mrg/06900/06987v.jpg"],                                    # 다우니 매장 1985 (마골리스)
    "mcd_speedee.jpg": [_LOC + "storage-services/service/pnp/mrg/01500/01501v.jpg"],                                   # 다우니 간판 '5억 개 팔았다' 1985
    "mcd_columbus.jpg": [_LOC + "image-services/iiif/service:pnp:highsm:41600:41608/full/pct:25/0/default.jpg"],     # 콜럼버스 옛 디자인 매장 (밤)
    "mcd_muncie_sign.jpg": [_LOC + "storage-services/service/pnp/highsm/41300/41344v.jpg"],                            # 먼시 옛 간판 '990억 개 팔았다'
    "mcd_capegirardeau.jpg": [_LOC + "storage-services/service/pnp/highsm/65100/65177v.jpg"],                          # 케이프지라도 황금 아치 건물
    "mcd_neon.jpg": [_LOC + "image-services/iiif/service:pnp:highsm:42000:42079/full/pct:25/0/default.jpg"],         # 미국 간판 박물관의 옛 네온 간판
    "mcd_billboard.jpg": [_LOC + "storage-services/service/pnp/highsm/55100/55141v.jpg"],                              # 애리조나 더글러스 스페인어 광고판
    # 1961년 신문 광고 (코네티컷 〈The Town Crier〉 1961.8.2 11면, 의회도서관 Chronicling America): 햄버거 15센트·셰이크 20센트
    "mcd_ad1961.jpg": [_LOC + "image-services/iiif/service:ndnp:ct:batch_ct_hashbrown_ver01:data:sn92051499:0051699633A:1961080201:0317"
                       "/pct:57.6,5.9,17.8,17.4/pct:50/0/default.jpg"],
})


# 옛 기록 영화 (퍼블릭 도메인) — 종이 콜라주 조각 'footage' 가 짧은 구간을 프레임 그림으로 받아 옛 TV·필름·사진 틀 안에서 재생
_WILL = "https://archive.org/download/diamondminesofso00willuoft/page/"     # Gardner F. Williams 〈The Diamond Mines of South Africa〉 1902 (퍼블릭 도메인)
_CA = "https://tile.loc.gov/image-services/iiif/service:ndnp:"                  # Chronicling America 신문 지면 (IIIF 잘라내기)
IMAGES.update({   # 롱폼 2편 다이아몬드 (eps/diamond.py) — 출처·라이선스는 설명란 txt 에도 적음
    "dia_kimberley_kopje_jul1871_engraving.jpg": [_WILL + "n232_w800.jpg"],
    "dia_kimberley_mine_1874.jpg": [_WILL + "n294_w800.jpg"],
    "dia_kimberley_mine_1875_ropes.jpg": [_WILL + "n296_w800.jpg"],
    "dia_kimberley_mine_nook_1874.jpg": [_WILL + "n299_w800.jpg"],
    "dia_debeers_cheque_1889.jpg": [_WILL + "n384_w800.jpg"],
    "dia_rhodes_oxford_student.jpg": [_WILL + "n353_w800.jpg"],
    "dia_days_diamond_wash.jpg": [_WILL + "n496_w800.jpg"],
    "dia_sorting_gravel_for_diamonds.jpg": [_WILL + "n490_w800.jpg"],
    "dia_diamond_sorters_valuators.jpg": [_WILL + "n647_w800.jpg"],
    "dia_diamond_cleaving.jpg": [_WILL + "n675_w800.jpg"],
    "dia_debeers_share_certificate_1902.jpg": _wm("De_Beers_Consolidated_Mines_1902.jpg", 2400),
    "dia_oppenheimer_amsterdam_1945.jpg": _wm("Oppenheimer1945.jpg", 2000),                       # CC0 (Nationaal Archief)
    "dia_mclean_hope_diamond_1936.jpg": ["https://tile.loc.gov/storage-services/service/pnp/hec/22200/22278v.jpg"],
    "dia_jewelry_window_fstreet_dc_1942.jpg": ["https://tile.loc.gov/storage-services/service/pnp/fsa/8b37000/8b37400/8b37436v.jpg"],
    "dia_wedding_toast_buffalo_1943.jpg": ["https://tile.loc.gov/storage-services/service/pnp/fsa/8d17000/8d17300/8d17333v.jpg"],
    "dia_bride_bridesmaids_buffalo_1943.jpg": ["https://tile.loc.gov/storage-services/service/pnp/fsa/8d17000/8d17400/8d17439v.jpg"],
    "dia_news_1920_cablegram_price_never_lowered.jpg": [_CA + "wa:batch_wa_bumping_ver01:data:sn88085445:00211107583:1920102801:1002/pct:51,3.5,47,24/full/0/default.jpg"],
    "dia_news_1921_diamonds_are_not_precious.jpg": [_CA + "whi:batch_whi_emmental_ver01:data:sn83045293:00517013262:1921092001:0182/pct:73.5,64.5,26.5,21/full/0/default.jpg"],
    "dia_news_1956_harris_a_diamond_is_forever.jpg": [_CA + "dlc:batch_dlc_macbeth_ver01:data:sn83045462:00280607800:1956091401:1135/pct:30.5,8,22,27/full/0/default.jpg"],
    # 그 밖에 로컬에만 둔 것 (같은 출처에서 잘라 냄): dia_premier_diamond_mine_c1900 (LOC 2001705549, 제한 없음) ·
    # dia_kimberley_mine_snow_1876 · dia_excelsior_rough_diamond_1893 · dia_debeers_compound (Williams 1902)
    "dia_news_1957_debeers_raises_prices.jpg": [_CA + "dlc:batch_dlc_nina_ver01:data:sn83045462:00280607502:1957031301:1057/pct:4.24,10.74,28,20/full/0/default.jpg"],
})

_PNP = "https://tile.loc.gov/storage-services/service/pnp/"
IMAGES.update({   # 롱폼 3편 테라·루나 (eps/luna.py) — 미국 의회도서관 '이용 제한 없음' · 위키미디어 공용 PD/CC0
    "luna_bank_us_1930_crowd.jpg": [_PNP + "cph/3c10000/3c17000/3c17200/3c17261v.jpg"],       # 문 닫은 Bank of United States 예금자들 (NY World-Telegram)
    "luna_bank_failed_pati_1914.jpg": [_PNP + "ggbain/00200/00237v.jpg"],                       # 망한 '파티 앤 선' 은행 앞 (1914, Bain)
    "luna_bep_money_vault_1914.jpg": [_PNP + "npcc/31400/31482v.jpg"],                          # 조폐국 금고 (National Photo Co.)
    "luna_bep_printing_money_1929.jpg": [_PNP + "npcc/17700/17771v.jpg"],                       # 조폐국 돈 인쇄 1929
    "luna_bep_press_1940b.jpg": [_PNP + "hec/28200/28201v.jpg"],                                # 지폐 인쇄기 1940 (Harris & Ewing)
    "luna_brokers_1929_oct25.jpg": _wm("Stockbrokers_at_the_New_York_Stock_Exchange.jpg", 1800),   # 1929.10.25 (PD-US)
    "luna_nyse_federalhall_1929.jpg": _wm("Crowds_gathering_outside_New_York_Stock_Exchange_(3).jpg", 1800),
    "luna_podgorica_airport_2017.jpg": _wm("IMG-20170712-103354-podgorica-airport-july-2017.jpg", 1800),   # CC0
    "luna_puck_dame_rumor_1909.jpg": [_PNP + "ppmsca/26400/26408v.jpg"],                        # 퍽 〈소문 아주머니〉 1909
    "luna_puck_wallstreet_bubbles_1901.jpg": [_PNP + "cph/3g00000/3g07000/3g07800/3g07880v.jpg"],   # 퍽 〈월가의 거품〉 1901
    "luna_sec_entrance_1937.jpg": [_PNP + "hec/22300/22372v.jpg"],                              # SEC 건물 입구 1937
    "luna_seoul_hanriver_2010.jpg": _wm("Han_River_Seoul_skyline_Pixabay_1214950.jpg", 1800),   # CC0
    "luna_ticker_room_nyse_1922.jpg": [_PNP + "ds/06700/06719v.jpg"],                           # 증권거래소 시세기 통제실 1922
    "luna_us_courthouse_foley_sq_2019.jpg": [_LOC + "image-services/iiif/service:pnp:highsm:55400:55469/full/pct:25/0/default.jpg"],
    "luna_us_courtroom_marshall_2019.jpg": [_LOC + "image-services/iiif/service:pnp:highsm:55400:55451/full/pct:25/0/default.jpg"],
})

IMAGES.update({   # 롱폼 4편 아르헨티나 (eps/argentina.py) — 의회도서관 'No known restrictions'(npcc·ppmsca·stereo·cph) · 위키미디어 PD-AR-Photo·CC0
    # (로컬 사본은 유리판 흰 테두리를 9~10% 잘라 냄 — 새로 받으면 테두리가 남을 수 있음)
    "arg_stereo_avenida_de_mayo_1913.jpg": [_PNP + "stereo/1s10000/1s16000/1s16800/1s16896v.jpg"],     # 5월 대로 'the second Latin city in the world'
    "arg_ba_avenida_de_mayo_1908.jpg": [_PNP + "npcc/19900/19935v.jpg"],
    "arg_ba_plaza_de_mayo_1908.jpg": [_PNP + "npcc/19900/19934v.jpg"],
    "arg_ba_stock_exchange_1908.jpg": [_PNP + "npcc/19800/19890v.jpg"],
    "arg_ba_docks_1908.jpg": [_PNP + "npcc/19800/19892v.jpg"],
    "arg_rosario_wheat_port_1908.jpg": [_PNP + "npcc/19600/19635v.jpg"],
    "arg_threshing_1908.jpg": [_PNP + "npcc/19800/19831v.jpg"],
    "arg_stereo_grain_elevators_1914.jpg": [_PNP + "stereo/1s10000/1s16000/1s16800/1s16891v.jpg"],
    "arg_stereo_cattle_alfalfa_1914.jpg": [_PNP + "stereo/1s10000/1s16000/1s16900/1s16900v.jpg"],
    "arg_ba_plaza_victoria_photochrom_1890.jpg": [_PNP + "ppmsca/41200/41205v.jpg"],
    "arg_ba_palermo_photochrom_1890.jpg": [_PNP + "ppmsca/41200/41209v.jpg"],
    "arg_immigrant_hotel_1900.jpg": [_PNP + "cph/3c00000/3c04000/3c04000/3c04096v.jpg"],
    "arg_immigrants_wagon_1890.jpg": [_PNP + "cph/3c00000/3c00000/3c00700/3c00773v.jpg"],
    "arg_ba_armistice_crowd_1918.jpg": [_PNP + "npcc/20500/20595v.jpg"],
    "arg_plaza_mayo_centenario_1910.jpg": _wm("Plaza_de_mayo_multitud_en_centenario_25may1910.jpg", 1800),
    "arg_centenario_desfile_1910.jpg": _wm("Centenario_desfile.jpg", 1800),
    "arg_av_mayo_peru_1910.jpg": _wm("Av_de_mayo_y_peru_gathychaves.jpg", 1800),
    "arg_hotel_inmigrantes_1912.jpg": _wm("Hotel_de_Inmigrantes_Argentina_1912.jpg", 1800),
    "arg_golpe_1930_plaza_congreso.jpg": _wm("Plaza_del_Congreso_durante_el_golpe_de_Estado_de_Uriburu.png", None),
    "arg_peron_1948.jpg": _wm("Juan_Domingo_Perón-168.jpg", 1800),
    "arg_obelisco_20dic2001_cc0.jpg": _wm("Obelisco_20Dic01.jpg", None),                       # CC0
    "arg_casa_rosada_2024b_cc0.jpg": _wm("Casa_Rosada_31_(54034131300).jpg", 1800),            # CC0 (엘살바도르 대통령실)
    "arg_casa_rosada_2024_cc0.jpg": _wm("Casa_Rosada_15_(54033675711).jpg", 1800),             # CC0
})
# 아이슬란드 편 (모두 퍼블릭 도메인·이용 제한 없음 — CC-BY 사진은 행동강령 E 에 따라 쓰지 않음)
_FLK = "https://live.staticflickr.com/"
IMAGES.update({
    "isl_saltfish_kirkjusandur_pre1898.jpg": _wm("Saltfiskur.jpg", None),                       # 시그퓌스 에이뮌손(1837~1911)
    "isl_reykjavik_harbour_1910_fish.jpg": _wm("Reykjavík_harbour_in_1910,_offloading_of_fish_from_the_rowboat.jpg", 2400),
    "isl_reykjavik_fish_drying_1900.jpg": _wm("Reykjavík._Fish_drying_and_shark_oil_station._(4558216609).jpg", None),  # 코넬대 하월 컬렉션
    "isl_cod_flakes_isafjordur_1907.jpg": _wm("PSM_V71_D432_Cod_flakes_in_the_village_of_isafiord.png", None),         # Popular Science Monthly 1907
    "isl_cod_on_fiord_isafjordur_1907.jpg": _wm("PSM_V71_D433_Cod_on_fiord_in_isafiord.png", None),
    "isl_reykjavik_1862_taylor.jpg": [_PNP + "ppmsca/22800/22890v.jpg"],                       # 베이어드 테일러 1862 (LOC, No known restrictions)
    "isl_women_working_1862_taylor.jpg": [_PNP + "ppmsca/22800/22892v.jpg"],
    "isl_landsbanki_austurstraeti_1923.jpg": [_FLK + "2056/3545740632_303c052ab5_o.jpg"],       # 레이캬비크 사진박물관 (Flickr Commons)
    "isl_women_washing_saltfish_1910s.jpg": [_FLK + "8190/8077018061_5044cb4296_o.jpg"],
    "isl_trawler_jon_forseti_1908_1920.jpg": [_FLK + "8333/8076872526_ba87e64efb_o.jpg"],
    "isl_saltfish_handcarts_harbour_1914.jpg": [_FLK + "8184/8076638913_263b320187_o.jpg"],
    "isl_kirkjusandur_fish_house_1920.jpg": _wm("Kirkjusandur_um_1920.JPG", None),
    "isl_haarde_pentagon_2006_usdod.jpg": _wm("Geir_Haarde_at_the_Pentagon_2006-Oct-11_(USDoD_061011-F-5586B-010).jpg", None),  # 미 국방부
    "isl_althingi_for_sale_imf_sign.jpg": _wm("Althingi_IMF_protest.jpg", 1800),                # 작가가 퍼블릭 도메인으로 공개 (2008.11.22)
    "isl_iceland_modis_2019.jpg": _wm("Iceland_(MODIS_2019-02-14).jpg", 2400),                  # NASA
    "isl_eyjafjallajokull_hotspots_2010.jpg": _wm("Hot_spots_on_Iceland’s_Eyjafjallajökull_Volcano.jpg", 2400),  # NASA
    "isl_cod_gadus_callarias_1897.jpg": _wm("FMIB_32567_Gadus_Callarias.jpeg", None),           # 미국 수산위원회 1897
    "isl_parliament_river_1890.jpg": [_PNP + "ppmsc/08500/08560v.jpg"],                       # 런던 국회의사당 포토크롬 (LOC, No known restrictions)
})

# 실사 다큐 시안 '폰지': 의회도서관 사진은 원본 TIFF 를 받아 줄이고 잘라 씀({"tif", "w", "crop"(비율)}) — 1024px 사본은 화면 가득 쓰기엔 흐림.
# 1920년 신문은 Chronicling America IIIF 에서 원본 화소 좌표(x,y,w,h)로 잘라 받음 (95년 넘은 미국 신문 = 통째로 퍼블릭 도메인)
_MASTER = "https://tile.loc.gov/storage-services/master/pnp/"
_EW0730 = _CA + "nn:batch_nn_margalef_ver01:data:sn83030193:00237281512:1920073001:0242"
_EW0812 = _CA + "nn:batch_nn_margalef_ver01:data:sn83030193:00237281512:1920081201:0448"
_OG0811 = _CA + "uuml:batch_uuml_kloeden_ver01:data:sn85058393:print:1920081101:0538"
_WT0811 = _CA + "dlc:batch_dlc_saluki_ver01:data:sn84026749:00280764711:1920081101:0083"
_BU0812 = _CA + "ohi:batch_ohi_goyle_ver01:data:sn87076601:00516993868:1920081201:1015"
_TR0813 = _CA + "dlc:batch_dlc_eustachy_ver01:data:sn83030214:00206532543:1920081301:0319"
_RF0730 = _CA + "ct:batch_ct_kent_ver01:data:sn82015536:0041562072A:1920073001:0394"
_AT0805 = _CA + "gu:batch_gu_hydrus_ver01:data:sn89053713:00393343801:1920080501:0467"
_WH0814 = _CA + "dlc:batch_dlc_frenchbulldog_ver04:data:sn83045433:00280764115:1920081401:0297"
_AM1130 = _CA + "gu:batch_gu_draco_ver01:data:sn89053204:0039334359A:1920113001:1035"
_NB0629 = _CA + "ct:batch_ct_genesis_ver01:data:sn82014519:00414219706:1926062901:1058"
_NB1221 = _CA + "ct:batch_ct_hendrix_ver01:data:sn82014519:00414219652:1928122101:0996"
_IN1008 = _CA + "in:batch_in_jillette_ver01:data:sn82015313:00383349667:1934100801:0097"
_ES0118 = _CA + "dlc:batch_dlc_2goncharova_ver03:data:sn83045462:0028060527A:1949011801:0284"
_px = lambda base, r: [f"{base}/{r}/full/0/default.jpg"]                     # noqa: E731  원본 화소 좌표 잘라내기
IMAGES.update({
    "pz_portrait_bain.jpg": {"tif": _MASTER + "ggbain/30900/30981u.tif", "w": 1726},                  # 바인 뉴스 서비스 '찰스 폰지' (No known restrictions)
    "pz_franconia_boston_1911.jpg": {"tif": _MASTER + "det/4a20000/4a25000/4a25400/4a25441u.tif", "w": 2400,
                                     "crop": (0.035, 0.036, 0.966, 0.968)},                           # 보스턴 항구의 증기선 1911 (디트로이트 출판사)
    "pz_boston_harbor_1906.jpg": {"tif": _MASTER + "det/4a00000/4a09000/4a09900/4a09983u.tif", "w": 2400,
                                  "crop": (0.042, 0.06, 0.968, 0.975)},                              # 이스트 보스턴에서 본 보스턴 항구 1906
    "pz_steerage_1907.jpg": {"tif": _MASTER + "cph/3g00000/3g04000/3g04600/3g04635u.tif", "w": 2400,
                             "crop": (0.1423, 0.1171, 0.8661, 0.8601)},                             # 스티글리츠 〈The Steerage〉 1907
    "pz_montreal_stjames_1906.jpg": {"tif": _MASTER + "stereo/1s10000/1s18000/1s18600/1s18667u.tif", "w": 2400,
                                     "crop": (0.0925, 0.2018, 0.4758, 0.8814)},                     # 몬트리올 생자크 거리 1906 (H. C. 화이트 입체사진 왼쪽)
    "pz_ew0730_full.jpg": [_EW0730 + "/full/3000,/0/default.jpg"],                                  # 〈The Evening World〉 1920.7.30 1면
    "pz_ew0730_banner.jpg": _px(_EW0730, "70,145,5090,340"),                                         # PONZI WON'T REVEAL SECRET OF RICHES
    "pz_ew0730_16m.jpg": _px(_EW0730, "3845,1520,1310,1160"),                                        # TELLS OF $16,000,000 MADE …
    "pz_ew0812_full.jpg": [_EW0812 + "/full/3000,/0/default.jpg"],                                  # 1920.8.12 1면
    "pz_ew0812_banner.jpg": _px(_EW0812, "60,110,5380,830"),                                         # PONZI PLACED UNDER ARREST; …
    "pz_ew0812_owes.jpg": _px(_EW0812, "4030,1580,1270,1100"),                                       # PONZI OWES $7,000,000 …
    "pz_ogden0811_banner.jpg": _px(_OG0811, "295,1768,3430,377"),                                    # 〈Ogden Standard-Examiner〉 PONZI ONCE CONVICT; BANK CLOSED
    "pz_ogden0811_past.jpg": _px(_OG0811, "288,2210,874,1391"),                                      # MONEY WIZARD'S PAST BARED BY POLICE RECORDS
    "pz_ogden0811_photo.jpg": _px(_OG0811, "1152,2161,851,1948"),                                    # 신문에 실린 폰지 얼굴
    "pz_wt0811_full.jpg": [_WT0811 + "/full/3000,/0/default.jpg"],                                  # 〈The Washington Times〉 1920.8.11 1면
    "pz_wt0811_jail.jpg": _px(_WT0811, "735,1390,720,1740"),                                         # "WIZARD" HAS JAIL RECORD
    "pz_bucyrus0812.jpg": _px(_BU0812, "318,915,673,1741"),                                          # 〈Bucyrus Evening Telegraph〉 PONZI IS ARRESTED
    "pz_wt0811_banner.jpg": _px(_WT0811, "730,115,5040,280"),                                        # PONZI ADMITS HE SERVED PRISON TERM TO SHIELD FRIEND
    "pz_trib0813_col.jpg": _px(_TR0813, "0,630,1620,1800"),                                          # 〈New-York Tribune〉 Ponzi Is Arrested; Took in 20 Millions
    "pz_trib0813_full.jpg": [_TR0813 + "/full/3000,/0/default.jpg"],
    "pz_rf0730_full.jpg": [_RF0730 + "/full/3000,/0/default.jpg"],                                  # 〈Republican Farmer〉 1920.7.30 1면
    "pz_rf0730_head.jpg": _px(_RF0730, "300,590,740,1330"),                                          # PONZI IS PAYING BILLS (하루 100만 달러)
    "pz_rf0730_scheme.jpg": _px(_RF0730, "1040,600,1320,600"),                                       # PONZI'S SCHEME (폰지가 말한 쿠폰 수법: 1센트 → 5센트, 400%)
    "pz_rf0730_photo.jpg": _px(_RF0730, "1050,1200,1280,1440"),                                      # 폰지(동그라미 안)·아내 로즈·어머니 사진
    "pz_coolidge_1920.jpg": {"tif": _MASTER + "ds/07500/07523u.tif", "w": 1600},                    # 매사추세츠 주지사 캘빈 쿨리지, 보스턴 1920 (No known restrictions)
    # 본편 (조사 2차): 1920~1928년 지면은 통째로 퍼블릭 도메인, 1934·1949년 지면은 제목·기사 글자만 (통신사 사진 빼고 자름)
    "pz_atl0805_photo.jpg": _px(_AT0805, "2542,1037,1574,2120"),                                    # 〈Atlanta Tri-Weekly Journal〉 1920.8.5 폰지·아내 로즈·어머니
    "pz_wh0814_col.jpg": _px(_WH0814, "1175,1337,590,1110"),                                         # 〈Washington Herald〉 1920.8.14 To Have Been Fleeced (우정성 쿠폰 통계)
    "pz_wh0814_quote.jpg": _px(_WH0814, "1175,1765,590,106"),                                        # "There could not possibly have been more than 12,500,000 of coupons …"
    "pz_am1130_guilty.jpg": _px(_AM1130, "2263,1940,698,892"),                                       # 〈Americus Times-Recorder〉 1920.11.30 PONZI PLEADS GUILTY, GIVEN 5-YR. SENTENCE
    "pz_nb260629_arrest.jpg": _px(_NB0629, "169,442,569,1201"),                                      # 〈New Britain Herald〉 1926.6.29 PONZI ARRESTED, WAS IN DISGUISE
    "pz_nb281221_37.jpg": _px(_NB1221, "1983,1308,547,1132"),                                        # 〈New Britain Herald〉 1928.12.21 다섯째 배당 · 합계 37%
    "pz_in341008_rome.jpg": _px(_IN1008, "5645,2098,765,894"),                                       # 〈Indianapolis Times〉 1934.10.8 PONZI OFF FOR ROME (글자만)
    "pz_es490118_head.jpg": _px(_ES0118, "3443,6000,1297,262"),                                      # 〈Evening Star〉 1949.1.18 제목만 (옆 AP 사진 뺌)
    # 3차 (2026-10-20): 1920년 기사·사진(〈The Sun and New York Herald〉 1920.8.8 41면의 스쿨 스트리트 사무실 앞·파이 앨리 군중 사진 등)
    # 1934·1936년 지면 3장은 글자만. 영역은 원본 화소 좌표 (IIIF 가 느리면 같은 경로의 JP2 원본에서 잘라도 같음)
    "pz_nw0812_head.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:ct:batch_ct_canaan_ver01:data:sn82014086:00295866305:1920081201:0411", "4050,753,1300,909"),
    "pz_cd0812_atl.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:ak:batch_ak_finwhale_ver01:data:sn86072239:00279526491:1920081201:0291", "165,5015,987,915"),
    "pz_wt0730_stmt.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_akita_ver02:data:sn84026749:0028076470A:1920073001:0823", "2180,3316,728,630"),
    "pz_wt0730_photo.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_akita_ver02:data:sn84026749:0028076470A:1920073001:0823", "2190,222,703,1785"),
    "pz_tr0730_head.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_eustachy_ver01:data:sn83030214:00206532531:1920073001:0727", "3294,660,798,1375"),
    "pz_bh0727_head.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:au:batch_au_dean_ver01:data:sn85038485:00340582986:1920072701:0561", "722,562,1314,1058"),
    "pz_bh0727_pell.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:au:batch_au_dean_ver01:data:sn85038485:00340582986:1920072701:0561", "748,2171,600,306"),
    "pz_wt0801_cane.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_akita_ver02:data:sn84026749:0028076470A:1920080101:0853", "2237,1902,703,962"),
    "pz_wt0801_head.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_akita_ver02:data:sn84026749:0028076470A:1920080101:0853", "2237,380,703,1125"),
    "pz_sh0808_coffee.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:nn:batch_nn_quarterman_ver03:data:sn83030273:00212474563:1920080801:0230", "3780,2770,760,1035"),
    "pz_sh0808_office.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:nn:batch_nn_quarterman_ver03:data:sn83030273:00212474563:1920080801:0230", "3098,1328,1394,1424"),
    "pz_sh0808_alley.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:nn:batch_nn_quarterman_ver03:data:sn83030273:00212474563:1920080801:0230", "1625,3226,2037,1742"),
    "pz_sh0808_oval.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:nn:batch_nn_quarterman_ver03:data:sn83030273:00212474563:1920080801:0230", "1172,1668,2040,1580"),
    "pz_sh0808_family.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:nn:batch_nn_quarterman_ver03:data:sn83030273:00212474563:1920080801:0230", "160,1675,1050,1870"),
    "pz_ab0816_head.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:scu:batch_scu_kingjulius_ver01:data:sn84026853:00202193912:1920081601:0257", "1953,2600,850,1648"),
    "pz_ab0816_allen.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:scu:batch_scu_kingjulius_ver01:data:sn84026853:00202193912:1920081601:0257", "1953,5622,850,880"),
    "pz_bh0822_pride.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:au:batch_au_dean_ver01:data:sn85038485:00340582986:1920082201:1095", "125,1732,679,673"),
    "pz_tr0822_meli.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_eustachy_ver01:data:sn83030214:00206532543:1920082201:0526", "82,4366,836,1155"),
    "pz_tr0822_head.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_eustachy_ver01:data:sn83030214:00206532543:1920082201:0526", "100,140,818,1070"),
    "pz_og0904_burrell.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:uuml:batch_uuml_kloeden_ver01:data:sn85058393:print:1920090401:0865", "4647,4500,851,1702"),
    "pz_mw1202_xmas.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:whi:batch_whi_emmental_ver01:data:sn83045293:00517012774:1921120201:0367", "2766,2626,856,652"),
    "pz_pn1024_trial.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:fu:batch_fu_cedarkey_ver01:data:sn87062268:00271762082:1922102401:0230", "3464,3478,859,1727"),
    "pz_wt260115_fla.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:dlc:batch_dlc_oshima_ver02:data:sn84026749:00222254267:1926011501:0301", "1166,7695,842,869"),
    "pz_bs341026_piker.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:ndhi:batch_ndhi_horta_ver01:data:sn85042243:00383346071:1934102601:0446", "6424,1046,838,262"),
    "pz_bv341016_blame.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:txdn:batch_txdn_gomez_ver01:data:sn86063730:00340587820:1934101601:0400", "1424,5708,1178,188"),
    "pz_wb361210_div.jpg": _px("https://tile.loc.gov/image-services/iiif/service:ndnp:ct:batch_ct_foulois_ver01:data:sn82014085:00393346905:1936121001:0707", "3226,4100,594,285"),
})

FILMS = {
    # 〈Our Home Town: Levittown, Pa.〉 1954, 프렐링거 아카이브 (archive.org/details/OurHomeT1954_2, Public Domain)
    "levittown": "https://archive.org/download/OurHomeT1954_2/OurHomeT1954_2.mp4",
}
FILMS.update({
    # 코로넷 교육 영화 1950 (프렐링거 아카이브, licenseurl = Public Domain) — 다이아몬드 편 '사랑을 파는 광고' 장
    "ayr": "https://archive.org/download/AreYouRe1950/AreYouRe1950.mp4",      # 〈Are You Ready for Marriage?〉 1950
    "hdy": "https://archive.org/download/HowDoYou1950/HowDoYou1950.mp4",      # 〈How Do You Know It's Love?〉 1950
    # 테라·루나 편: 유니버설 뉴스릴 1933 (퍼블릭 도메인) · 미국 정부 기록영화 1936 · 코로넷 교육 영화 1948 (프렐링거, Public Domain)
    "money1933": "https://archive.org/download/1933-03-20_Money_Stream_Flow_From_Treasury/1933-03-20_Money_Stream_Flow_From_Treasury.mp4",
    "plow1936": "https://archive.org/download/plow_that_broke_the_plains/plow_that_broke_the_plains.mp4",
    "banks1948": "https://archive.org/download/BanksAndCred/BanksAndCred.mp4",
    # 아르헨티나 편: 미국 농무부 1926 · 드브라이 교육영화 1928(2024년 미국 PD) · 미 미주업무조정국 1942 · 미 전시정보국 1946 · 유니버설 뉴스릴 1946·1963
    "roads1926": "https://archive.org/download/33-281-r4/33-281-r4.mp4",
    "plain1928": "https://archive.org/download/0943_People_Who_Live_on_a_Great_Plain_A_Film_Lesson_in_World_Geograp_00_33_36_27/0943_People_Who_Live_on_a_Great_Plain_A_Film_Lesson_in_World_Geograp_00_33_36_27.mp4",
    "neighbors1942": "https://archive.org/download/0144_Our_Neighbors_Down_the_Road_By_the_Pan_American_Highway_Through_11_00_42_00/0144_Our_Neighbors_Down_the_Road_By_the_Pan_American_Highway_Through_11_00_42_00.mp4",
    "peron1946": "https://archive.org/download/ARC-31482/ARC-31482.mp4",
    "peron1946u": "https://archive.org/download/1946-06-17_Big_Fours_Peace_Meet_Open_Again/1946-06-17_Big_Fours_Peace_Meet_Open_Again.mpeg",
    "revolt1963": "https://archive.org/download/un-un-v36-r30/un-un-v36-r30.mp4",
    # 아이슬란드 편: 미 합동참모본부 전략사무국(OSS) 기록영화 〈ICELAND〉 1권 1942 (NARA ARC 40149, 미국 정부 저작물)
    "iceland1942": "https://archive.org/download/gov.archives.arc.40149.1/gov.archives.arc.40149.1.mpeg",
    # 폰지 시안: 에디슨 사 〈Emigrants Landing at Ellis Island〉 1903 (의회도서관 Paper Print, 저작권 만료) — 뉴욕 엘리스섬 '시대 화면'
    "edison1903": "https://tile.loc.gov/storage-services/service/mbrs/ntscrm/00049444/00049444.mp4",
    # 폰지 본편: 포드 사 교육 영화 〈Landmarks of the American Revolution, Part I: Boston and Vicinity〉 1920 (미 국립기록원 200-FC-420,
    # FedFlix 사본, 1920년 발행 → 저작권 만료). 사본 아래쪽에 시간 숫자가 박혀 있어 FILM_VF 로 잘라 냄
    "boston1920": "https://archive.org/download/fc-fc-420/fc-fc-420.mp4",
})
FILM_VF = {"boston1920": "crop=iw:ih*0.85:0:0,scale=iw*sar:ih,setsar=1"}   # 영화마다 먼저 거칠 필터 (시간 숫자 잘라 내기·화소 비율 바로잡기)
FOOTAGE = {   # 이름: (영화, 시작 초, 길이 초)
    "lev_suburban": ("levittown", 778.6, 5.5),      # 1950년대 식당 '더 서버번' 바깥
    "lev_family_eat": ("levittown", 786.2, 5.0),    # 식당 안 가족·아이들
    "lev_cooks": ("levittown", 792.2, 4.5),         # 종이 모자 쓴 요리사들 · 카운터
    "lev_realty": ("levittown", 814.2, 7.5),        # 부동산 사무소 'SOLD' 팻말
    "lev_signing": ("levittown", 829.6, 7.0),       # 책상에서 서류에 서명
    "lev_houses": ("levittown", 837.3, 4.0),        # 새 집 · 잔디
    "lev_church_sign": ("levittown", 1190.3, 3.0),  # 성당 안내판
    "lev_church_out": ("levittown", 1160.0, 6.0),   # 교회에서 나오는 가족들
    "lev_families": ("levittown", 1196.2, 8.0),     # 아이 손잡은 가족들
    # 다이아몬드 편 (1950 코로넷 교육 영화 2편, 퍼블릭 도메인)
    "dia_embrace": ("ayr", 38.0, 8.0),              # 문간에서 포옹하는 연인
    "dia_checklist": ("ayr", 345.0, 14.0),          # 칠판 'CUPID'S CHECKLIST'
    "dia_chart_happy": ("ayr", 540.0, 11.0),        # 그래프 'CHANCE FOR HAPPINESS × ENGAGEMENT-YEARS'
    "dia_chart_age": ("ayr", 580.0, 16.0),          # 같은 그래프 '결혼 나이'
    "dia_beach": ("ayr", 806.0, 8.0),               # 바닷가 두 사람
    "dia_roses": ("hdy", 36.0, 5.0),                # 장미 꽃다발
    "dia_garden": ("hdy", 42.0, 13.0),              # 밤 정원의 젊은 커플 (정장·코르사주)
    "dia_restaurant": ("hdy", 520.0, 8.0),          # 레스토랑 커플
    "dia_dinner": ("hdy", 538.0, 18.0),             # 더블 데이트 식탁
    "dia_snow": ("hdy", 393.0, 7.0),                # 눈밭 커플 사진
    # 테라·루나 편
    "money_presses": ("money1933", 14.0, 6.5),      # 끝없이 늘어선 지폐 인쇄기 (1933.3 재무부)
    "money_counting": ("money1933", 22.0, 5.0),     # 긴 탁자에서 돈 세는 직원들
    "money_trucks": ("money1933", 57.0, 7.0),       # 현금 실은 트럭·오토바이 호위
    "plow_ad_tripled": ("plow1936", 965.0, 6.0),    # 광고 'PRICES TRIPLED IN SIX MONTHS!!'
    "plow_ad_onecrop": ("plow1936", 958.0, 5.0),    # 'ONE CROP RE-PAYS PURCHASE PRICE!!'
    "plow_ticker": ("plow1936", 1012.0, 2.4),       # 유리 돔 시세기와 흘러나오는 테이프
    "plow_ticker2": ("plow1936", 1022.3, 1.9),      # 테이프가 휘날리는 시세기
    "plow_ticker_crash": ("plow1936", 1030.0, 4.0), # 시세기가 쓰러지고 테이프가 엉킴
    "plow_wreck": ("plow1936", 1046.0, 7.0),        # 버려진 트랙터·쟁기
    "bank_exterior": ("banks1948", 17.0, 5.0),      # 'FIRST NATIONAL BANK' 건물
    "bank_deposit": ("banks1948", 72.0, 8.0),       # 저축 창구에서 예금
    "fdic_plaque": ("banks1948", 88.0, 5.0),        # 'DEPOSITS INSURED BY THE FDIC — $10,000' 명판
    "passbook": ("banks1948", 118.0, 5.0),          # 예금통장
    # 아르헨티나 편 (구간마다 시작·중간·끝 프레임 확인, 1928 영화 108~208초는 인종 비하 자막이라 쓰지 않음)
    "ba1925_title_port": ("roads1926", 16.8, 3.0), "ba1925_port_ships": ("roads1926", 25.0, 7.0),
    "ba1925_port_cranes": ("roads1926", 47.0, 6.0), "ba1925_transporter_bridge": ("roads1926", 67.0, 7.0),
    "ba1925_dock_unloading": ("roads1926", 96.0, 7.0), "ba1925_casa_rosada": ("roads1926", 125.5, 6.5),
    "pampa1925_cattle_herd": ("roads1926", 345.0, 7.5), "gaucho1925_closeup": ("roads1926", 362.5, 7.0),
    "estancia1925_mansion": ("roads1926", 319.0, 6.5),
    "pampa1928_cattle_herd": ("plain1928", 208.6, 7.0), "pampa1928_gaucho_cattle_road": ("plain1928", 267.5, 8.0),
    "pampa1928_cattle_market": ("plain1928", 332.5, 9.0), "pampa1928_title_railroads": ("plain1928", 391.0, 7.0),
    "pampa1928_train_newtrack": ("plain1928", 420.2, 7.0), "pampa1928_rail_workers": ("plain1928", 444.2, 5.0),
    "pampa1928_sheep_flock": ("plain1928", 489.0, 9.0), "pampa1928_cattle_windmill": ("plain1928", 598.0, 8.0),
    "pampa1928_harvester": ("plain1928", 689.0, 8.0), "pampa1928_wheat_harvest": ("plain1928", 723.0, 9.0),
    "ba1928_title_grain": ("plain1928", 869.5, 6.0), "ba1928_building": ("plain1928", 785.5, 8.0),
    "ba1928_traffic_high": ("plain1928", 811.5, 8.0), "ba1928_crowd_street": ("plain1928", 824.5, 8.0),
    "ba1928_avenue_cars": ("plain1928", 880.0, 9.0), "ba1928_congress": ("plain1928", 899.5, 8.0),
    "pampa1942_plow_horses": ("neighbors1942", 2045.0, 8.0), "ba1942_traffic_cop": ("neighbors1942", 2121.5, 10.0),
    "peron1946_title": ("peron1946", 110.0, 3.8), "peron1946_crowd_flags": ("peron1946", 117.6, 2.0),
    "evita1946_closeup": ("peron1946", 133.1, 1.8), "peron1946_speech": ("peron1946", 137.1, 4.3),
    "peron1946_officials": ("peron1946", 143.0, 2.4), "peron1946_parade": ("peron1946", 148.7, 4.0),
    "peron1946_crowd_aerial": ("peron1946", 174.5, 5.8),
    "peron1946u_car_wave": ("peron1946u", 114.1, 5.6), "peron1946u_plaza_crowd": ("peron1946u", 132.1, 3.2),
    "revolt1963_title": ("revolt1963", 6.2, 4.5), "revolt1963_crowd": ("revolt1963", 19.0, 2.2),
    "revolt1963_soldiers_run": ("revolt1963", 21.4, 2.2), "revolt1963_army_trucks": ("revolt1963", 59.0, 4.2),
    "revolt1963_checkpoint": ("revolt1963", 66.5, 2.0), "revolt1963_soldiers_building": ("revolt1963", 79.2, 4.5),
    # 아이슬란드 편 (시작 초 = ensure_footage 의 -ss 기준 — MPEG 원본은 시작 시각이 1초라 화면 표시보다 1초 앞)
    "iceland1942_title": ("iceland1942", 20.0, 4.5), "iceland1942_route_map": ("iceland1942", 34.0, 9.0),
    "reykjavik1942_aerial_city": ("iceland1942", 80.0, 8.0), "reykjavik1942_aerial_bay": ("iceland1942", 88.0, 6.5),
    "reykjavik1942_aerial_ships": ("iceland1942", 98.5, 9.0), "reykjavik1942_harbour_pan": ("iceland1942", 133.0, 8.0),
    "reykjavik1942_harbour_cranes": ("iceland1942", 143.0, 8.5), "reykjavik1942_fishing_boats": ("iceland1942", 152.2, 1.4),
    "reykjavik1942_quay_people": ("iceland1942", 155.0, 8.0), "reykjavik1942_boats_dock": ("iceland1942", 167.8, 1.9),
    "reykjavik1942_cargo_dock": ("iceland1942", 170.2, 3.6), "iceland1942_relief_map": ("iceland1942", 176.0, 6.0),
    "storm1942_ships_gale": ("iceland1942", 476.5, 4.0), "storm1942_ship_rope": ("iceland1942", 484.5, 2.5),
    "storm1942_waves_town": ("iceland1942", 489.8, 2.6), "storm1942_boat_waves": ("iceland1942", 495.4, 2.2),
    "storm1942_sunset_wreck": ("iceland1942", 518.6, 2.2), "storm1942_wreck_wing": ("iceland1942", 521.4, 1.8),
    "storm1942_wreck_tails": ("iceland1942", 523.6, 1.3),
    # 에디슨 1903 (0~11초는 의회도서관 제목 카드) — 실사 다큐는 화면 가득 쓰므로 가로 1280 (네 번째 값)
    "edison1903_ship": ("edison1903", 13.0, 7.0, 1280), "edison1903_deck": ("edison1903", 24.0, 9.0, 1280),
    "edison1903_first": ("edison1903", 84.0, 9.0, 1280), "edison1903_bundles": ("edison1903", 96.0, 9.0, 1280),
    # 1920년 보스턴 (포드 사 영화, 장면이 바뀌는 시각에 맞춰 자름)
    "bos20_harbor": ("boston1920", 65.1, 4.7, 1280), "bos20_roofs": ("boston1920", 70.1, 13.2, 1280),
    "bos20_crowd": ("boston1920", 83.6, 2.25, 1280), "bos20_salary": ("boston1920", 108.3, 4.1, 1280),
    "bos20_kings": ("boston1920", 128.0, 7.5, 1280), "bos20_kings2": ("boston1920", 135.6, 6.2, 1280),
    "bos20_oldsouth": ("boston1920", 160.9, 5.1, 1280), "bos20_wharf": ("boston1920", 206.4, 6.6, 1280),
    "bos20_skyline": ("boston1920", 229.2, 5.2, 1280), "bos20_northend": ("boston1920", 310.6, 5.8, 1280),
    "bos20_north2": ("boston1920", 316.7, 2.6, 1280),
    "lex20_green": ("boston1920", 443.7, 3.3, 1280), "lex20_house": ("boston1920", 465.1, 3.8, 1280),
    "lex20_trees": ("boston1920", 469.1, 3.4, 1280), "lex20_tavern": ("boston1920", 477.9, 5.8, 1280),
    "lex20_munroe": ("boston1920", 493.0, 4.0, 1280), "lex20_harr": ("boston1920", 517.9, 3.8, 1280),
}


FILM_BLUR: dict = {}    # {영화: [자취, …]}, 자취 = [(원본 프레임 번호, 가운데 x, 가운데 y, 폭, 높이), …] 원본 화소, 사이 장은 곧게 이음.
                        # 끝에 1 을 더 적으면(…, 높이, 1) 흐리지 않고 그 상자 안의 색을 고르게 펴서 채움 = 글자 없는 빛 간판. 광고판처럼 글자가 상자를 가득 채워 흐려도 얼룩이 남을 때
                        # 전화번호·번호판·얼굴처럼 읽히면 안 되는 자리가 움직일 때. 그 영화에서 뽑는 모든 구간에 저절로 걸림
FOOTAGE_SLOW: dict = {}  # {구간: 배속 또는 (배속, "mci"|"blend")}. 뽑을 때 사이 장면을 채워 늘려 저장 → 저장 길이 = 길이 / 배속.
                         # 화면에서는 rate 1.0 으로 틂(배속을 또 주면 두 번 느려짐). "mci" = 움직임을 따라 채움, "blend" = 앞뒤 장을 섞음(일그러질 때)


def register(reg: dict) -> None:
    """편마다 자료 표를 공용 표에 더함 (eps/<키>.py 의 에피소드 dict 'assets'). 두 편을 동시에 만들어도 이 파일을 같이 고치지 않게.
    reg = {"films": {영화: 주소}, "film_vf": {영화: ffmpeg 필터}, "footage": {구간: (영화, 시작초, 길이, 가로)}, "images": {파일: 주소},
           "film_blur": {영화: [자취, …]}, "footage_slow": {구간: 배속}} — 뒤 둘은 위 표의 설명, 없어도 됨"""
    FILMS.update(reg.get("films") or {})
    FILM_VF.update(reg.get("film_vf") or {})
    FOOTAGE.update(reg.get("footage") or {})
    IMAGES.update(reg.get("images") or {})
    FILM_BLUR.update(reg.get("film_blur") or {})
    FOOTAGE_SLOW.update(reg.get("footage_slow") or {})


def _stream(url: str, dest: Path, tries: int = 6) -> None:
    """큰 파일 받기: 중간에 끊기면(연결 재설정) 받은 데까지 두고 그 뒤부터 이어 받음 (2026-12-19 금 편 옛 영화가 끊겨 새 기계에서 못 만듦)."""
    import time
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    for i in range(tries):
        have = tmp.stat().st_size if tmp.exists() else 0
        try:
            with requests.get(url, stream=True, timeout=600, headers={"Range": f"bytes={have}-"} if have else {}) as r:
                if r.status_code == 416:                                # 이미 다 받음
                    break
                r.raise_for_status()
                with open(tmp, "ab" if have and r.status_code == 206 else "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            break
        except (requests.ConnectionError, requests.exceptions.ChunkedEncodingError, requests.Timeout) as e:
            if i == tries - 1:
                raise
            print(f"   ↻ 받기가 끊김 ({tmp.stat().st_size if tmp.exists() else 0:,}바이트까지) → 이어 받기: {str(e)[:60]}")
            time.sleep(3 * (i + 1))
    tmp.replace(dest)


def blur_boxes(tracks, i: int) -> list:
    """원본 i 번째 장에서 가릴 상자 [(cx, cy, w, h), …] — 자취의 점 사이는 곧게 이음, 자취 밖이면 없음."""
    out = []
    for tr in tracks:
        if not tr[0][0] <= i <= tr[-1][0]:
            continue
        k = next(k for k in range(len(tr)) if tr[k][0] >= i)
        a, b = tr[max(0, k - 1)], tr[k]
        t = 1.0 if b[0] == a[0] else (i - a[0]) / (b[0] - a[0])
        out.append(tuple(a[j] + (b[j] - a[j]) * t for j in range(1, 5)) + tuple(b[5:]))
    return out

def _fill_box(im, cx: float, cy: float, w: float, h: float) -> None:
    """상자 안의 색을 가로 4 × 세로 2 칸으로 평균 낸 뒤 부드럽게 이어 채움 — 글자는 사라지고 간판의 빛깔은 남음. 글자(어두운 획)가 평균을 끌어내리지 않게 밝은 쪽만 봄."""
    from PIL import Image, ImageDraw, ImageFilter
    x0, y0, x1, y1 = (round(v) for v in (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2))
    x0, y0, x1, y1 = max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)
    if x1 - x0 < 4 or y1 - y0 < 4:
        return
    cut = im.crop((x0, y0, x1, y1))
    flat = cut.filter(ImageFilter.MedianFilter(5)).resize((4, 2), Image.BOX).resize(cut.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(max(1.0, 0.08 * (y1 - y0))))
    mask = Image.new("L", cut.size, 0)
    ImageDraw.Draw(mask).rectangle((1, 1, cut.width - 2, cut.height - 2), fill=255)
    im.paste(flat, (x0, y0), mask.filter(ImageFilter.GaussianBlur(0.7)))


def _blur_plane(im, boxes, k: float):
    """밝기·색 판(L) 하나에서 상자 자리를 흐림. k = 판 크기 비율(색 판은 0.5). 흐림 세기는 상자 짧은 변의 0.3 배 → 글자·얼굴이 남지 않음."""
    from PIL import Image, ImageDraw, ImageFilter
    for cx, cy, w, h, *fill in boxes:
        if fill and fill[0]:
            _fill_box(im, cx * k, cy * k, w * k, h * k)
            continue
        r = max(3.0, 0.3 * min(w, h)) * k
        soft = max(2.0, 0.08 * min(w, h)) * k                       # 상자 밖으로 번지는 부드러운 가장자리
        x0, y0, x1, y1 = (cx - w / 2) * k, (cy - h / 2) * k, (cx + w / 2) * k, (cy + h / 2) * k
        m = round(3 * r + 3 * soft)
        ax, ay, bx, by = max(0, round(x0) - m), max(0, round(y0) - m), min(im.width, round(x1) + m), min(im.height, round(y1) + m)
        if bx - ax < 2 or by - ay < 2:
            continue
        cut = im.crop((ax, ay, bx, by))
        mask = Image.new("L", cut.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle((x0 - ax - 2 * soft, y0 - ay - 2 * soft, x1 - ax + 2 * soft, y1 - ay + 2 * soft), 3 * soft, fill=255)
        im.paste(cut.filter(ImageFilter.GaussianBlur(r)), (ax, ay), mask.filter(ImageFilter.GaussianBlur(soft)))
    return im


def _film_frames(src: Path, dest: Path, start: float, dur: float, fps: int, w: int, vf, tracks, slow) -> None:
    """가릴 자리(tracks)나 느린 배속(slow)이 있는 구간 뽑기: 원본 장을 하나씩 읽어 흐린 뒤 사이 장면을 채우고 JPG 로.
    색이 다른 구간과 달라지지 않게 yuv 판 그대로 다룸. 느린 구간의 저장 길이는 dur / 배속."""
    import json
    import math
    import subprocess
    import tempfile

    from PIL import Image
    st = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,avg_frame_rate",
                                    "-of", "json", str(src)], capture_output=True, text=True, check=True).stdout)["streams"][0]
    W, H, (a, b) = st["width"], st["height"], st["avg_frame_rate"].split("/")
    rate0 = int(a) / int(b)
    speed, mode = slow if isinstance(slow, (tuple, list)) else (slow or 1.0, "mci")
    if not 0.2 <= speed <= 1 or mode not in ("mci", "blend"):
        raise ValueError(f"느린 구간 배속은 0.2~1, 채우는 법은 mci·blend: {dest.name} {slow}")
    first = math.ceil(start * rate0 - 1e-3)                         # ffmpeg 이 -ss 뒤 처음 내는 원본 장 번호
    fill = ["tpad=stop_mode=clone:stop=4", f"setpts=PTS/{speed}", f"minterpolate=fps={fps}:mi_mode={mode}:scd=none" +
            (":mc_mode=aobmc:me_mode=bidir:vsbmc=1" if mode == "mci" else "")] if speed < 1 else [f"fps={fps}"]
    more = 4 / rate0 if speed < 1 else 0                            # 채우기는 뒷장이 있어야 하므로 원본을 조금 더 읽고(영화 끝이면 끝 장을 덧대고) 뒤를 자름
    read = ["ffmpeg", "-loglevel", "error", "-ss", str(start), "-t", f"{dur + more:.4f}", "-i", str(src),
            "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"]
    write = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "yuv420p", "-s", f"{W}x{H}", "-r", st["avg_frame_rate"], "-i", "-",
             "-vf", ",".join(filter(None, [*fill, vf, f"scale={w}:-2"])), *(["-frames:v", str(round(dur / speed * fps))] if speed < 1 else []),
             "-q:v", "3" if fps != 15 else "4", str(dest / "%04d.jpg")]
    sizes = [(W, H, 1.0), ((W + 1) // 2, (H + 1) // 2, 0.5), ((W + 1) // 2, (H + 1) // 2, 0.5)]
    size = sum(x * y for x, y, _k in sizes)
    with tempfile.TemporaryFile() as err:
        rd = subprocess.Popen(read, stdout=subprocess.PIPE, stderr=err)
        wr = subprocess.Popen(write, stdin=subprocess.PIPE, stderr=err)
        n = 0
        try:
            while len(buf := rd.stdout.read(size)) == size:
                boxes = blur_boxes(tracks, first + n)
                if boxes:
                    parts, at = [], 0
                    for x, y, k in sizes:
                        parts.append(_blur_plane(Image.frombytes("L", (x, y), buf[at:at + x * y]), boxes, k).tobytes())
                        at += x * y
                    buf = b"".join(parts)
                wr.stdin.write(buf)
                n += 1
        except BrokenPipeError:                                     # 필요한 장을 다 만들어 쓰는 쪽이 먼저 끝남
            pass
        rd.stdout.close()
        rd.wait()
        try:
            wr.stdin.close()
        except BrokenPipeError:
            pass
        if wr.wait() or not n:
            err.seek(0)
            raise RuntimeError(f"영상 구간을 못 뽑음: {dest.name} — {err.read().decode(errors='replace')[-400:]}")


def ensure_footage(names, fps: int = 15, width: int = 640) -> dict:
    """옛 기록 영화에서 필요한 구간만 프레임(JPG)으로 뽑아 web/assets/film/<이름>/ 에 둠 (영화는 처음 한 번만 받음).
    반환: {이름: {n, fps, dir}} → 장면 데이터 d.footage."""
    import os
    import shutil
    import subprocess
    out = {}
    for name in names:
        film, start, dur, *wd = FOOTAGE[name]
        w = wd[0] if wd else width
        if fps != 15:                                              # 2026-11-11 기준: 새 편은 초당 30장·가로 1280 이상 (15장은 뚝뚝 끊겨 보임)
            w = max(w, width)
        dest = ASSET_DIR / "film" / (name if fps == 15 else f"{name}@{fps}")
        frames = sorted(dest.glob("*.jpg")) if dest.exists() else []
        if not frames:
            src = ASSET_DIR / "film" / f"_{film}.mp4"
            if not src.exists():
                print(f"   기록 영화 내려받는 중: {film}")
                _stream(FILMS[film], src)
            tmp = dest.with_name(f"{dest.name}.part{os.getpid()}")   # 다 뽑은 뒤에 이름을 바꿈 → 다른 일이 덜 뽑힌 폴더를 보고 끝난 줄 알지 않게
            shutil.rmtree(tmp, ignore_errors=True)
            tmp.mkdir(parents=True)
            try:
                if film in FILM_BLUR or name in FOOTAGE_SLOW:        # 가릴 자리·느린 구간만 다른 길로 (나머지는 예전 명령 그대로)
                    _film_frames(src, tmp, start, dur, fps, w, FILM_VF.get(film), FILM_BLUR.get(film) or [], FOOTAGE_SLOW.get(name))
                else:
                    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start), "-t", str(dur), "-i", str(src),
                                    "-vf", ",".join(filter(None, [f"fps={fps}", FILM_VF.get(film), f"scale={w}:-2"])), "-q:v", "3" if fps != 15 else "4", str(tmp / "%04d.jpg")], check=True)
                if not sorted(dest.glob("*.jpg")):                   # 그 사이 다른 일이 먼저 끝냈으면 그것을 씀
                    shutil.rmtree(dest, ignore_errors=True)
                    tmp.replace(dest)
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            frames = sorted(dest.glob("*.jpg"))
        out[name] = {"n": len(frames), "fps": fps, "dir": f"assets/film/{dest.name}"}
    return out


def ensure_fonts() -> None:
    for name, url in FONTS.items():
        dest = ASSET_DIR / "fonts" / name
        if not dest.exists():
            print(f"   폰트 내려받는 중: {name}")
            _download(url, dest)
    for name, (pkg, ver, member) in NPM_FONTS.items():
        dest = ASSET_DIR / "fonts" / name
        if dest.exists():
            continue
        print(f"   폰트 내려받는 중: {name}")
        import io
        import tarfile
        r = requests.get(f"https://registry.npmjs.org/{pkg}/-/{pkg}-{ver}.tgz", timeout=300)
        r.raise_for_status()
        with tarfile.open(fileobj=io.BytesIO(r.content)) as tf:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(tf.extractfile(member).read())


def _master_jpg(spec: dict) -> bytes:
    """{"tif": 원본 TIFF 주소, "w": 줄일 가로, "crop": (x0, y0, x1, y1) 비율} → JPG 바이트."""
    import io

    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    r = requests.get(spec["tif"], timeout=900, headers={"User-Agent": "CRTshorts/1.0 (educational video tool)"})
    r.raise_for_status()
    im = Image.open(io.BytesIO(r.content))
    if im.mode in ("I;16", "I;16B", "I"):
        im = im.point(lambda v: v / 256).convert("L")
    if im.mode not in ("L", "RGB"):
        im = im.convert("RGB")
    w = spec.get("w", 2400)
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    if spec.get("crop"):
        a, b, c, d = spec["crop"]
        im = im.crop((round(a * im.width), round(b * im.height), round(c * im.width), round(d * im.height)))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    return buf.getvalue()


def _pdf_jpg(spec: dict) -> bytes:
    """{"pdf": 정부 문서 PDF 주소, "page": 쪽(1부터), "dpi": 150, "crop": (x0, y0, x1, y1) 비율, "w": 줄일 가로} → JPG 바이트.
    PDF 는 web/assets/pdf/ 에 한 번만 받아 두고 pdftoppm 으로 그 쪽만 그림 (실사 다큐: 청문회 기록·의회 기록 지면)."""
    import hashlib
    import io
    import subprocess
    import tempfile

    from PIL import Image
    cache = ASSET_DIR / "pdf" / (hashlib.sha1(spec["pdf"].encode()).hexdigest()[:12] + ".pdf")
    if not cache.exists():
        cache.parent.mkdir(parents=True, exist_ok=True)
        r = requests.get(spec["pdf"], timeout=900, headers={"User-Agent": "CRTshorts/1.0 (educational video tool)"})
        r.raise_for_status()
        cache.write_bytes(r.content)
    with tempfile.TemporaryDirectory() as td:
        pg = int(spec["page"])
        subprocess.run(["pdftoppm", "-r", str(spec.get("dpi", 150)), "-f", str(pg), "-l", str(pg), "-png", str(cache), f"{td}/p"], check=True)
        im = Image.open(next(Path(td).glob("p*.png"))).convert("L" if spec.get("gray", True) else "RGB")
    if spec.get("crop"):
        a, b, c, d = spec["crop"]
        im = im.crop((round(a * im.width), round(b * im.height), round(c * im.width), round(d * im.height)))
    w = spec.get("w")
    if w and im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=90)
    return buf.getvalue()


def _film_jpg(spec: dict) -> bytes:
    """{"film": 영화 이름(FILMS) 또는 mp4 주소·경로, "at": 초, "w": 줄일 가로(없으면 원래 크기)} → 그 순간 한 장 JPG 바이트.
    옛 기록 영화의 한 장면을 썸네일·정지 사진으로 쓸 때 (2026-12-22 시총 1위 썸네일 D = 1921 월가 깃발). 영화 이름이면 FILM_VF 복원 필터도 같이,
    ensure_footage 가 받아 둔 _<영화>.mp4 가 있으면 그것을, 없으면 주소에서 그 순간만 읽음(영화 전체를 받지 않음)."""
    import subprocess
    import tempfile
    film = spec["film"]
    src = ASSET_DIR / "film" / f"_{film}.mp4"
    src = str(src) if src.exists() else FILMS.get(film, film)
    vf = ",".join(filter(None, [FILM_VF.get(film), f"scale={spec['w']}:-2" if spec.get("w") else None]))
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / "f.jpg"
        subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-ss", str(spec["at"]), "-i", src, "-frames:v", "1",
                        *(["-vf", vf] if vf else []), "-q:v", "1", str(out)], check=True, timeout=600)
        return out.read_bytes()


GUESSED: dict = {}                                                # 그림이 없어 크기를 어림한 파일 → 어림값 (paper.make 가 보고 멈춤)
_RATIO: dict = {}


def img_ratio(name: str, guess: float = 4 / 3) -> float:
    """그림 가로/세로. 파일이 없으면 guess 를 돌려주되 GUESSED 에 적어 둠 (예전엔 조용히 4:3 → 그림 없는 기계에서 다른 영상, 2026-12-19).
    어림값은 기억하지 않음 → 그림을 받은 뒤 다시 부르면 진짜 값."""
    if name not in _RATIO:
        p = ASSET_DIR / "img" / name
        try:
            from PIL import Image
            with Image.open(p) as im:
                _RATIO[name] = im.width / im.height
        except (FileNotFoundError, OSError):
            GUESSED[name] = guess
            return guess
    GUESSED.pop(name, None)
    return _RATIO[name]


def ensure_images(names, strict: bool = True) -> list[str]:
    """퍼블릭 도메인 그림을 web/assets/img 에. 위키미디어는 봇 요청을 잘 막으니(429) User-Agent 를 밝히고 쉬었다 다시.
    strict=False 면 못 받은 그림은 건너뛰고 그 이름 목록을 돌려줌 (미리보기는 빈 사진 틀로 그림)."""
    import time
    missing = []
    for name in names:
        dest = ASSET_DIR / "img" / name
        if dest.exists() or name not in IMAGES:
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(IMAGES[name], dict):                    # 의회도서관 원본 TIFF · 정부 문서 PDF 한 쪽 · 옛 영화 한 장면 → JPG
            spec = IMAGES[name]
            dest.write_bytes(_pdf_jpg(spec) if "pdf" in spec else _film_jpg(spec) if "film" in spec else _master_jpg(spec))
            continue
        urls = IMAGES[name] if isinstance(IMAGES[name], list) else [IMAGES[name]]
        for url in urls:                                     # 줄인 그림이 없으면(원본이 더 작음) 원본으로
            for wait in ((0, 5, 15, 40, 90) if strict else (0,)):
                time.sleep(wait)
                r = requests.get(url, timeout=120, headers={"User-Agent": "CRTshorts/1.0 (educational video tool)"})
                if r.status_code != 429:
                    break
            if r.ok:
                break
        if not r.ok and not strict:
            print(f"⚠  그림을 아직 못 받음 ({r.status_code}): {name} — 미리보기는 빈 틀로 그립니다")
            missing.append(name)
            continue
        r.raise_for_status()
        dest.write_bytes(r.content)
    return missing


def _simplify(pts: list, tol: float) -> list:
    """더글러스-포이커 (경위도 도 단위)."""
    if len(pts) < 4:
        return pts
    import math
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = math.hypot(dx, dy) or 1e-12
    idx, dmax = 0, -1.0
    for i in range(1, len(pts) - 1):
        d = abs(dy * (pts[i][0] - a[0]) - dx * (pts[i][1] - a[1])) / L if L > 1e-11 else math.hypot(pts[i][0] - a[0], pts[i][1] - a[1])
        if d > dmax:
            idx, dmax = i, d
    if dmax <= tol:
        return [a, b]
    return _simplify(pts[: idx + 1], tol)[:-1] + _simplify(pts[idx:], tol)


def ensure_geo(name: str = "europe") -> Path:
    """지도(나라 경계)를 한 번 만들어 둠.
    europe: {"land": [고리…], "nl": [고리…]} (경도·위도, 소수 셋째 자리) — 튤립 편
    world:  {"c": [{"iso": "JPN", "r": [고리…]}…]} (소수 둘째 자리, 0.04도로 줄임) — 세계 지도 조각(map)"""
    import json
    dest = ASSET_DIR / "geo" / f"{name}.json"
    if dest.exists():
        return dest
    print("   지도 내려받는 중: Natural Earth 1:50m")
    r = requests.get(NE50, timeout=300)
    r.raise_for_status()
    if name == "world":
        cs = []
        for f in r.json()["features"]:
            geom = f["geometry"]
            polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
            rings = []
            for poly in polys:
                simp = [[round(x, 2), round(y, 2)] for x, y in _simplify(poly[0], 0.04)]
                if len(simp) >= 4:
                    rings.append(simp)
            if rings:
                cs.append({"iso": f["properties"].get("ADM0_A3"), "r": rings})
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps({"c": cs}, separators=(",", ":")), encoding="utf-8")
        return dest
    land, nl = [], []
    for f in r.json()["features"]:
        geom = f["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for poly in polys:
            ring = poly[0]
            xs, ys = [p[0] for p in ring], [p[1] for p in ring]
            if max(xs) < -30 or min(xs) > 50 or max(ys) < 28 or min(ys) > 75:
                continue
            simp = [[round(x, 3), round(y, 3)] for x, y in _simplify(ring, 0.03)]
            if len(simp) >= 4:
                (nl if f["properties"].get("ADM0_A3") == "NLD" else land).append(simp)
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(json.dumps({"land": land, "nl": nl}, separators=(",", ":")), encoding="utf-8")
    return dest


def ensure_flags(codes, shapes=("4x3", "1x1")) -> None:
    for code in sorted({c.lower() for c in codes if c}):
        for shape in shapes:
            dest = ASSET_DIR / "flags" / shape / f"{code}.svg"
            if not dest.exists():
                try:
                    _download(FLAG_URL.format(shape=shape, code=code), dest)
                except Exception as e:  # noqa: BLE001
                    print(f"⚠  국기 내려받기 실패({code}): {type(e).__name__}")
