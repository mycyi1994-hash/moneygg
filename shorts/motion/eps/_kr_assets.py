"""실사 다큐 2편 '성냥왕 크뤼게르' 자료 표 (옛 영상 · 사진 · 신문 · 정부 문서). eps/kreuger.py 가 assets 로 씀.

9점 행동강령: 옛 영상 = 미국 정부·국립문서보관소(유니버설 뉴스릴·포드 필름), 퍼블릭 도메인 표시 프렐링거(GM 1927·레비),
1931년 전 미국 공개 「Manhatta」(1921) + 1931년 전 스웨덴 기록 영화 중 방송사(SVT)·영화사(SF) 권리 표시가 없는 것만
(스타디움 기구 대회·기구에서 본 스톡홀름 1913 · 스톡홀름 자유항 1927 · 그립스홀름호 1925 · 인쇄 공정 1921 · 'Has Anybody Here Seen Sweden' 1926).
소리는 쓰지 않음(프레임만 뽑음). 조사: scratchpad/kreuger/footage.json (장면·시각을 접촉 시트로 확인).
"""

from __future__ import annotations

_IA = "https://archive.org/download/"
_AK = _IA + "arkivkopia.se-filmark-FASE10-{0}/FASE10-{0}_.mp4"
PILLAR = "crop=ih*4/3:ih"                    # 1920×1080 안의 4:3 화면 (양옆 검은 띠 잘라 냄)
FORD_TC = "crop=iw:ih*0.84:0:0"              # 포드 필름 아래쪽 시간 숫자(화면 높이 86~92%) 잘라 냄 → 화면이 16:10 가까이 됨
NTSC43 = "scale=640:480,setsar=1"            # 720×480 (화소 비율 표시 없음) → 4:3

FILMS = {
    "kr_un32": _IA + "un-un-v4-r23-s1_8/un-un-v4-r23-s1_8.mp4",                 # 유니버설 뉴스릴 1932-03-14 (린드버그 전단 · 시카고)
    "kr_un30": "https://catalog.archives.gov/medialz/mopix/un/UN/un-un-v2-r29-s2.mp4",  # 유니버설 뉴스릴 1930-04-09 (뉴욕 빵 배급 줄)
    "kr_un29": _IA + "un-un-v1-r104-s1-7/un-un-v1-r104-s1-7.mp4",               # 유니버설 뉴스릴 1929-12-28 (공중에서 본 백악관)
    "kr_nyc21": _IA + "fc-fc-942/200-fc-942.mp4",                               # 포드 「New York City」 1921
    "kr_msg21": _IA + "fc-fc-354/fc-fc-354.mp4",                                # 포드 「The Message」 1921 (시세기·해저 전신)
    "kr_gm27a": _IA + "GeneralM1927/GeneralM1927.mp4",                          # GM 「General Motors Around the World」 1부 1927 (프렐링거 PD)
    "kr_gm27b": _IA + "GeneralM1927_2/07762B.mp4",                              # 같은 영화 2부
    "kr_levy": _IA + "levy_bergen_norway_etc/levy_bergen_norway_etc.mp4",       # 레비 아마추어 여행 영화 (프렐링거 PD, 스톡홀름)
    "kr_manh": _IA + "Manhatta_1921/Manhatta_1921.mpg",                         # 「Manhatta」 1921 (스트랜드·실러)
    "kr_swpr26": _IA + "fc-fc-871/fc-fc-871.mp4",                               # 포드 「Swedish Crown Prince Visits Ford Plants」 1926
    "kr_ball13": _AK.format("00366"),                                           # 스톡홀름 스타디움 기구 대회 1913
    "kr_air13": _AK.format("00365"),                                            # 기구에서 본 스톡홀름 1913
    "kr_port27": _AK.format("00344"),                                           # 스톡홀름 자유항 1927 (항로 지도 애니메이션)
    "kr_grip25": _AK.format("00330"),                                           # 그립스홀름호 1925 (대서양 여객선)
    "kr_print21": _AK.format("00666"),                                          # 인쇄 공정 1921
    "kr_swe26": _AK.format("01720"),                                            # 'Has Anybody Here Seen Sweden' 1926 (미국인 대상 관광 영화)
}
FILM_VF = {"kr_un32": PILLAR, "kr_un29": PILLAR, "kr_nyc21": FORD_TC, "kr_msg21": NTSC43, "kr_swpr26": NTSC43 + "," + FORD_TC,
           "kr_un30": "scale=iw*sar:ih,setsar=1"}
FILM_NAME = {   # 화면 설명(cap)용 이름
    "kr_un32": "유니버설 뉴스릴 (1932.3.14)", "kr_un30": "유니버설 뉴스릴 (1930.4)", "kr_un29": "유니버설 뉴스릴 (1929.12)",
    "kr_nyc21": "포드 사 기록 영화 〈New York City〉 (1921)", "kr_msg21": "포드 사 기록 영화 〈The Message〉 (1921)",
    "kr_gm27a": "GM 〈General Motors Around the World〉 (1927)", "kr_gm27b": "GM 〈General Motors Around the World〉 (1927)",
    "kr_levy": "레비 여행 기록 영화 (1920년대)", "kr_manh": "〈Manhatta〉 (1921)", "kr_swpr26": "포드 사 기록 영화 (1926)",
    "kr_ball13": "스톡홀름 스타디움 기구 대회 (1913)", "kr_air13": "기구에서 본 스톡홀름 (1913)", "kr_port27": "〈Stockholms Frihamn〉 (1927)",
    "kr_grip25": "그립스홀름호 소개 영화 (1925)", "kr_print21": "인쇄 공정 기록 영화 (1921)", "kr_swe26": "〈Has Anybody Here Seen Sweden〉 (1926)",
}

W = 1280
FOOTAGE = {
    # 백악관 · 1932년 3월의 미국 · 1930년 빵 배급 줄
    "kr_wh_air": ("kr_un29", 65.9, 4.1, W),   # 64.0~65.6초 뉴스릴 제목 카드는 뺌 (완성본 검수: 글자 카드 13구간 시작점 옮김)
    "kr_lind_post": ("kr_un32", 13.0, 8.0, W), "kr_lind_crowd": ("kr_un32", 37.0, 7.0, W), "kr_chi_rally": ("kr_un32", 72.0, 8.0, W),
    "kr_bread1": ("kr_un30", 10.5, 7.0, W), "kr_bread2": ("kr_un30", 18.0, 6.0, W), "kr_bread3": ("kr_un30", 35.0, 6.5, W),
    # 뉴욕 1921 (포드)
    "kr_ny_liberty": ("kr_nyc21", 36.0, 6.5, W), "kr_ny_brooklyn": ("kr_nyc21", 57.0, 8.0, W), "kr_ny_wburg": ("kr_nyc21", 88.5, 8.0, W),
    "kr_ny_woolw": ("kr_nyc21", 100.6, 4.0, W), "kr_ny_findist": ("kr_nyc21", 106.8, 2.6, W), "kr_ny_wall": ("kr_nyc21", 113.5, 8.0, W),
    "kr_ny_blimp": ("kr_nyc21", 145.0, 4.0, W), "kr_ny_flatiron": ("kr_nyc21", 206.2, 5.8, W), "kr_ny_fifth": ("kr_nyc21", 216.0, 8.0, W),
    # 시세기 · 해저 전신 (포드 「The Message」)
    "kr_tick_op": ("kr_msg21", 220.0, 6.5, W), "kr_tick_tape": ("kr_msg21", 235.6, 3.4, W), "kr_tick_women": ("kr_msg21", 255.0, 5.0, W),
    "kr_cable_rec": ("kr_msg21", 270.5, 8.0, W), "kr_cable_close": ("kr_msg21", 295.5, 5.0, W),
    # GM 1927: 유럽 지도 애니메이션 · 파리 · 스톡홀름 · 워싱턴 · 뉴욕 항구 · 조직도
    "kr_gm_paris": ("kr_gm27a", 96.0, 6.0, W), "kr_gm_sthlm": ("kr_gm27a", 413.0, 2.6, W), "kr_gm_opera": ("kr_gm27a", 415.8, 2.4, W),
    "kr_gm_wash": ("kr_gm27a", 424.0, 6.0, W),
    "kr_gm_harbor": ("kr_gm27b", 380.0, 9.0, W),
    # 스톡홀름 (레비 · 프렐링거)
    "kr_lv_market": ("kr_levy", 180.0, 8.0, W), "kr_lv_palace": ("kr_levy", 210.0, 6.0, W), "kr_lv_riddar": ("kr_levy", 222.0, 9.0, W),
    "kr_lv_cityhall": ("kr_levy", 264.0, 10.0, W), "kr_lv_tower": ("kr_levy", 294.0, 8.0, W), "kr_lv_skansen": ("kr_levy", 325.0, 9.0, W),
    # 「Manhatta」 1921 (월트 휘트먼 자막 구간은 피함)
    "kr_mh_skyline": ("kr_manh", 41.0, 7.0, W), "kr_mh_bridge": ("kr_manh", 55.0, 5.0, W), "kr_mh_ferry": ("kr_manh", 72.0, 8.0, W), "kr_mh_crowd": ("kr_manh", 96.0, 9.0, W),
    "kr_mh_trinity": ("kr_manh", 125.0, 8.0, W), "kr_mh_bank": ("kr_manh", 140.0, 5.0, W), "kr_mh_steel": ("kr_manh", 192.0, 10.0, W),
    "kr_mh_steel2": ("kr_manh", 205.0, 9.0, W), "kr_mh_steam": ("kr_manh", 276.0, 9.0, W),
    # 스웨덴 왕세자의 포드 공장 방문 1926 ('VÄLKOMNA')
    "kr_sw_plaque": ("kr_swpr26", 7.2, 3.8, W), "kr_sw_motor": ("kr_swpr26", 11.0, 8.0, W),
    # 스톡홀름 스타디움 1913 · 기구에서 본 스톡홀름 1913
    "kr_st_crowd": ("kr_ball13", 28.0, 8.0, W), "kr_st_lift": ("kr_ball13", 51.0, 6.0, W), "kr_st_track": ("kr_ball13", 64.0, 9.0, W),
    "kr_air_city": ("kr_air13", 22.0, 9.0, W), "kr_air_city2": ("kr_air13", 33.0, 9.0, W), "kr_air_rise": ("kr_air13", 64.0, 8.0, W),
    "kr_air_shrink": ("kr_air13", 77.0, 10.0, W), "kr_air_arch": ("kr_air13", 121.0, 9.0, W),
    # 스톡홀름 자유항 1927 · 그립스홀름호 1925 · 인쇄 공정 1921 · 관광 영화 1926
    "kr_fp_map": ("kr_port27", 37.0, 10.0, W), "kr_fp_map2": ("kr_port27", 50.0, 10.0, W), "kr_fp_harbor": ("kr_port27", 90.0, 9.0, W),
    "kr_fp_cranes": ("kr_port27", 185.0, 9.0, W), "kr_fp_cars": ("kr_port27", 516.0, 9.0, W),
    "kr_gr_ext": ("kr_grip25", 60.0, 9.0, W), "kr_gr_quay": ("kr_grip25", 121.7, 7.0, W), "kr_gr_salon": ("kr_grip25", 211.4, 6.5, W),
    "kr_gr_library": ("kr_grip25", 266.0, 9.0, W), "kr_gr_smoke": ("kr_grip25", 321.0, 9.0, W), "kr_gr_dining": ("kr_grip25", 443.8, 7.0, W),
    "kr_pr_draw": ("kr_print21", 97.0, 9.0, W), "kr_pr_airbrush": ("kr_print21", 149.6, 8.0, W), "kr_pr_engrave": ("kr_print21", 1118.0, 6.0, W),
    "kr_pr_press": ("kr_print21", 1265.2, 5.5, W), "kr_pr_plates": ("kr_print21", 1370.0, 9.0, W), "kr_pr_stereo": ("kr_print21", 1526.0, 9.0, W),
    "kr_pr_phone": ("kr_print21", 1706.0, 9.0, W),
    "kr_se_tram": ("kr_swe26", 144.0, 6.0, W),
}

# ---------------------------------------------------------------- 사진 · 신문 · 정부 문서 (그림 파일 이름 → 받는 곳)
# 신문: 미국 의회도서관 Chronicling America IIIF 원본 화소 잘라내기 (영역 = 쪽 비율 %). 1931년 이후 지면은 글자만 (사진·그림·광고 뺀 영역).
# 조사: scratchpad/kreuger/newspapers.json (지면 그림으로 제목을 읽음) → 영역은 격자 보기로 다시 맞춤.
_CA = "https://tile.loc.gov/image-services/iiif/service:ndnp:"


def _ca(svc: str, reg: str) -> list[str]:
    return [f"{_CA}{svc}/pct:{reg}/full/0/default.jpg"]


N01 = "txdn:batch_txdn_gomez_ver01:data:sn86063730:00332894146:1929101801:0369"      # Brownsville Herald 1929-10-18 p3 (Central Press)
N02 = "ct:batch_ct_inxs_ver01:data:sn82014519:00414183505:1929102201:0985"           # New Britain Herald 1929-10-22 p11 (AP)
N03 = "ndhi:batch_ndhi_ferengi_ver01:data:sn85042243:00383345947:1930052701:0276"    # Bismarck Tribune 1930-05-27 p1 (AP)
N04 = "dlc:batch_dlc_noone_ver01:data:sn83045462:00280600684:1930053001:0178"        # Evening Star 1930-05-30 p13
N05 = "txdn:batch_txdn_evans_ver01:data:sn86063730:00332893737:1930060101:0023"      # Brownsville Herald 1930-06-01 p20 (사진)
N07 = "dlc:batch_dlc_1arp_ver01:data:sn83045462:00280600878:1932010701:0389"         # Evening Star 1932-01-07 p3
N08 = "dlc:batch_dlc_beals_ver01:data:sn82016181:00529046194:1932010701:0121"        # Washington Daily News 1932-01-07 p3
N09 = "curiv:batch_curiv_paperflower_ver01:data:sn92070146:00414188722:1932031201:0265"   # Imperial Valley Press 1932-03-12 p1 (UP)
N10 = "dlc:batch_dlc_1arp_ver01:data:sn83045462:00280600982:1932031301:0133"         # Sunday Star 1932-03-13 p1 (AP)
N11 = "dlc:batch_dlc_1arp_ver01:data:sn83045462:00280600982:1932031301:0134"         # Sunday Star 1932-03-13 p2 (AP)
N12 = "dlc:batch_dlc_1arp_ver01:data:sn83045462:00280600982:1932031401:0239"         # Evening Star 1932-03-14 p1 (AP)
N14 = "ct:batch_ct_colt_ver01:data:sn82014085:00414183499:1932031401:0204"           # Waterbury Democrat 1932-03-14 p9 (UP)
N16 = "dlc:batch_dlc_1arp_ver01:data:sn83045462:00280600994:1932040601:0654"         # Evening Star 1932-04-06 p4 (AP)
N17 = "txdn:batch_txdn_ferguson_ver01:data:sn86063730:00332893452:1932041001:0148"   # Brownsville Herald 1932-04-10 p1 (AP)
N18 = "curiv:batch_curiv_paperflower_ver01:data:sn92070146:00414188722:1932041601:0501"   # Imperial Valley Press 1932-04-16 p1 (UP)
N19 = "txdn:batch_txdn_ferguson_ver01:data:sn86063730:00332893452:1932041801:0315"   # Brownsville Herald 1932-04-18 p8 (AP)
N20 = "vnstcsc:batch_vnstcsc_enighed_ver01:data:sn84037526:00414180036:1932050701:0409"  # St. Croix Avis 1932-05-07 p1
N21 = "in:batch_in_huxley_ver01:data:sn82015313:00383349424:1932051101:0195"         # Indianapolis Times 1932-05-11 p5 (UP)
N22 = "dlc:batch_dlc_chinatown_ver01:data:sn84026749:00205696519:1932101401:1005"    # Washington Times 1932-10-14 p3 (INS)
N23 = "mnhi:batch_mnhi_lysander_ver01:data:sn83016586:00542869549:1932122301:0421"   # Mahnomen Pioneer 1932-12-23 p4
N24 = "curiv:batch_curiv_quailbush_ver02:data:sn92070146:00414188746:1933011001:0089"    # Imperial Valley Press 1933-01-10 p1 (UP)
N25 = "dlc:batch_dlc_1bernal_ver01:data:sn83045462:0028060091A:1933011101:0423"      # Evening Star 1933-01-11 p1 (AP)
N26 = "mb:batch_mb_allspice_ver01:data:sn83020847:00517170926:1933011201:0015"       # Springfield Weekly Republican 1933-01-12 p1
N27 = "ncu:batch_ncu_isner_ver01:data:sn91068401:00332892885:1933052701:0329"        # Henderson Daily Dispatch 1933-05-27 p3

HEAR = "https://fraser.stlouisfed.org/files/docs/publications/sensep/sensep_1_pt04.pdf"     # 상원 청문회 4부 (1933.1.11~12), PDF 쪽 = 인쇄 쪽 - 1140
CREC = "https://www.govinfo.gov/content/pkg/GPO-CRECB-1933-pt3-v77/pdf/GPO-CRECB-1933-pt3-v77-9.pdf"   # 의회 기록 하원 1933.5.5, PDF 쪽 = 기록 쪽 - 2909
STAT = "https://tile.loc.gov/image-services/iiif/service:ll:llsalvol:llsal_048:"           # 미국 법령집 48권 (1933년 증권법)
NARA = "https://catalog.archives.gov/medialz/presidential-libraries/hoover/hh-hoovh/7687188/"   # 후버 대통령 일정표 (국립문서보관소, Unrestricted)
MASTER = "https://tile.loc.gov/storage-services/master/pnp/"
SERV = "https://tile.loc.gov/storage-services/service/pnp/"
WM = "https://upload.wikimedia.org/wikipedia/commons/"

# 청문회 쪽 자르기: (인쇄 쪽, 위, 아래) → 가로는 0.08~0.92 (본문 칸)
HPAGE = {1255: (0.18, 0.40), 1174: (0.26, 0.56), 1176: (0.24, 0.54), 1190: (0.06, 0.32), 1208: (0.48, 0.74), 1223: (0.58, 0.86), 1233: (0.05, 0.30),
         1234: (0.10, 0.36), 1257: (0.30, 0.74), 1263: (0.52, 0.74), 1267: (0.78, 0.96), 1268: (0.36, 0.60), 1270: (0.46, 0.70),
         1271: (0.28, 0.70), 1272: (0.18, 0.42), 1320: (0.24, 0.48), 1321: (0.56, 0.80), 1355: (0.08, 0.30), 1357: (0.06, 0.30),
         1371: (0.56, 0.84)}
CPAGE = {2935: (0.500, 0.917, 0.19, 0.37), 2943: (0.508, 0.925, 0.10, 0.28)}   # 의회 기록 오른쪽 칸 (x0, x1, y0, y1)

IMAGES = {
    # 신문 1929~1930 (사진까지 사용 가능)
    "kr_n01_head.jpg": _ca(N01, "4.0,4.94,57.0,4.25"),       # Match King Rising to Power as Financial Genius Lends Millions to Governments for Monopolies
    "kr_n01_photos.jpg": _ca(N01, "14.71,9.0,21.92,27.26"),  # 크뤼게르 초상 · 스톡홀름 사무실 · 사무실 입구 (Central Press 사진)
    "kr_n01_portrait.jpg": _ca(N01, "15.01,9.19,8.41,10.63"),
    "kr_n01_piles.jpg": _ca(N01, "2.2,14.45,12.1,1.9"),      # "This man, who a little more than 20 years ago was driving piles …"
    "kr_n01_match.jpg": _ca(N01, "49.24,17.4,12.01,2.65"),  # "… there never seems to be any for him."
    "kr_n01_born.jpg": _ca(N01, "37.23,17.5,12.01,4.25"),    # 1880년 3월 2일 칼마르 출생
    "kr_n01_1908.jpg": _ca(N01, "37.23,22.33,12.01,7.54"),   # 1908년 크뤼게르 앤드 톨 · 1913년 일곱 회사
    "kr_n01_list.jpg": _ca(N01, "37.04,12.35,12.8,1.95"),   # monopolies in Poland, Greece, Peru, … Rumania
    "kr_n01_largest.jpg": _ca(N01, "37.04,15.96,12.8,1.7"),  # … the largest transaction of its kind … between a state and a private industrial group!
    "kr_n09_silence.jpg": _ca(N09, "26.1,53.1,11.5,2.0"),    # "Silence, silence, silence," was said to have been his motto
    "kr_n09_mystery.jpg": _ca(N09, "26.1,43.36,11.5,4.06"),  # … usually avoided publicity … something of a mystery man
    "kr_n02_head.jpg": _ca(N02, "2.85,5.88,24.75,3.0"),     # Swedish Banker Loans $125,000,000 To Germany In Vast Financial Deal
    "kr_n03.jpg": _ca(N03, "50.63,74.92,11.31,5.46"),        # And the Shoemaker's Child Needs Shoes
    "kr_n04_head.jpg": _ca(N04, "38.09,3.06,11.46,9.17"),    # SWEDISH FINANCE IS ON SOLID BASIS
    "kr_n04_names.jpg": _ca(N04, "38.09,12.22,11.46,9.61"),  # 본드 클럽 청중 (미첼 · 리처드 휘트니 …)
    "kr_n05.jpg": _ca(N05, "62.12,10.59,22.43,27.12"),       # Renew International Friendship (내시와 크뤼게르 사진)
    # 신문 1932~1933 (글자만)
    "kr_n07.jpg": _ca(N07, "50.30,71.95,11.69,13.6"),        # KREUGER, MATCH KING, CONFERS WITH HOOVER
    "kr_n08.jpg": _ca(N08, "61.32,7.225,17.38,10.28"),       # President's Callers (11:00 a.m. Ivar Kreuger)
    "kr_n09.jpg": _ca(N09, "25.83,12.17,11.67,7.63"),        # SWEDISH MATCH MAGNATE TAKES LIFE WITH GUN (제목·부제만)
    "kr_n10.jpg": _ca(N10, "61.35,61.58,11.81,8.48"),        # KREUGER, MATCH KING, TAKES LIFE / Swedish Government Asks for Month Moratorium
    "kr_n11.jpg": _ca(N11, "61.90,12.4,12.76,13.06"),        # Warned to Take Rest … three letters
    "kr_n12.jpg": _ca(N12, "61.49,47.0,12.2,25.9"),         # STOCKS SELL OFF ON KREUGER DEATH
    "kr_n14_head.jpg": _ca(N14, "3.22,24.6,11.9,3.0"),       # Match King Has Caused Trouble
    "kr_n14_lunch.jpg": _ca(N14, "3.22,51.8,11.9,4.6"),      # 리토린: 금요일 점심 · 모든 일을 멈춰야 · 10시 비서
    "kr_n14_punct.jpg": _ca(N14, "14.98,24.6,11.48,2.0"),    # … meeting at 11 … ordinarily he is most punctual
    "kr_n16.jpg": _ca(N16, "3.10,5.44,11.65,24.53"),
    "kr_n16_top.jpg": _ca(N16, "3.10,5.44,11.65,11.0"),      # 제목 + 첫 문단 (AP)         # KREUGER ACCOUNTS FOUND FALSIFIED
    "kr_n17.jpg": _ca(N17, "2.59,78.11,11.4,8.59"),          # Mismanagement Of Match Co. Charged ($250,000,000)
    "kr_n18.jpg": _ca(N18, "62.91,29.5,11.72,26.5"),         # SCANDAL ROCKS FOUNDATIONS OF KREUGER COMPANY
    "kr_n19.jpg": _ca(N19, "73.3,6.38,11.98,27.9"),          # KREUGER PROBE INTERNATIONAL (42 treasury bonds … private safe)
    "kr_n20.jpg": _ca(N20, "2.71,38.58,29.87,33.06"),        # KREUGER'S FORGERIES SET AT $100,000,000
    "kr_n21_lead.jpg": _ca(N21, "4.5,4.95,11.6,17.98"),      # BARES BANKERS' CONFIDENCE IN IVAR KREUGER ($150,000,000 · 'countries X, Y and Z')
    "kr_n21_maid.jpg": _ca(N21, "4.5,27.58,11.6,6.6"),      # 가정부: 떠나기 전 2주 몹시 초조
    "kr_n21_money.jpg": _ca(N21, "4.5,39.67,11.6,11.78"),    # Girl Is Questioned … 'raising money'
    "kr_n22.jpg": _ca(N22, "3.58,82.995,11.61,7.36"),        # Stockhold [sic] Jails Kreuger's Brother
    "kr_n23.jpg": _ca(N23, "49.3,50.3,14.2,6.3"),          # Kreuger's Brother Given Prison Term
    "kr_n24.jpg": _ca(N24, "50.3,44.36,12.0,9.9"),        # KREUGER-TOLL LOSS SEVERE ($115,776,000)
    "kr_n25.jpg": _ca(N25, "61.95,33.58,11.94,17.38"),       # KREUGER CASE HIT IN MARKET PROBE ('sucker')
    "kr_n26.jpg": _ca(N26, "73.72,40.04,12.11,10.51"),       # KREUGER WAS ILL OR 'UNBALANCED' WITNESS THINKS
    "kr_n27.jpg": _ca(N27, "1.95,3.83,25.71,7.9"),          # Securities Bill Contains Drastic Measures … (만평 뺌)
    # 정부 문서
    **{f"kr_h{p}.jpg": {"pdf": HEAR, "page": p - 1140, "dpi": 220, "crop": (0.08, a, 0.92, b)} for p, (a, b) in HPAGE.items()},
    **{f"kr_c{p}.jpg": {"pdf": CREC, "page": p - 2909, "dpi": 220, "crop": (x0, a, x1, b)} for p, (x0, x1, a, b) in CPAGE.items()},
    "kr_stat74.jpg": [STAT + "01000074/pct:2,0,96,32/full/0/default.jpg"],     # 1933년 5월 27일 증권법 첫 쪽
    "kr_stat90.jpg": [STAT + "01160090/pct:2,50,95,20/full/0/default.jpg"],    # 부칙 A (25) 독립 회계사 인증
    "kr_cal1932.jpg": {"tif": NARA + "31-hhpz-ppf-b152-f07/31-hhpz-ppf-b152-f07-005.jpg", "w": 1800, "crop": (0.02, 0.05, 0.92, 0.70)},
    "kr_cal1930.jpg": {"tif": NARA + "31-hhpz-ppf-b150-f15/31-hhpz-ppf-b150-f15-010.jpg", "w": 1800, "crop": (0.05, 0.05, 0.98, 0.62)},
    # 사진 (의회도서관 '이용 제한 없음' · 저작권 갱신 없음)
    "kr_lh.jpg": {"tif": MASTER + "cph/3c20000/3c23000/3c23500/3c23580u.tif", "w": 2400, "crop": (0.04, 0.02, 0.96, 0.88)},   # Lee-Higginson Bldg., 37 Broad St.
    "kr_wallbroad.jpg": {"tif": MASTER + "cph/3c20000/3c24000/3c24900/3c24940u.tif", "w": 2400, "crop": (0.02, 0.03, 0.98, 0.88)},
    "kr_crash29.jpg": {"tif": MASTER + "cph/3c20000/3c23000/3c23400/3c23429u.tif", "w": 2400, "crop": (0.04, 0.04, 0.96, 0.96)},
    "kr_hoover.jpg": {"tif": MASTER + "hec/36900/36967u.tif", "w": 2000, "crop": (0.03, 0.03, 0.97, 0.97)},
    "kr_norbeck.jpg": {"tif": MASTER + "npcc/22000/22079u.tif", "w": 2000, "crop": (0.03, 0.03, 0.97, 0.97)},
    "kr_keller.jpg": {"tif": MASTER + "hec/38300/38345u.tif", "w": 2000, "crop": (0.03, 0.03, 0.97, 0.97)},
    "kr_paris03.jpg": {"tif": MASTER + "cph/3c20000/3c23000/3c23700/3c23720u.tif", "w": 2400, "crop": (0.065, 0.19, 0.495, 0.76)},
    "kr_sthlm_kt.jpg": {"tif": MASTER + "ppmsc/06200/06230u.tif", "w": 2400, "crop": (0.0, 0.0, 1.0, 0.94)},
    "kr_sthlm97.jpg": {"tif": MASTER + "ppmsc/06200/06231u.tif", "w": 2400, "crop": (0.0, 0.0, 1.0, 0.93)},
    "kr_nablus_box.jpg": {"tif": MASTER + "matpc/20300/20361u.tif", "w": 2400, "crop": (0.07, 0.06, 0.95, 0.94)},
    "kr_nablus_dip.jpg": {"tif": MASTER + "matpc/20300/20358u.tif", "w": 2400, "crop": (0.07, 0.06, 0.95, 0.94)},
    "kr_nablus_lathe.jpg": {"tif": MASTER + "matpc/20300/20356u.tif", "w": 2400, "crop": (0.07, 0.06, 0.95, 0.94)},
    "kr_tm_monsteras.jpg": [SERV + "trmk/1t70000/1t79000/1t79700/1t79764v.jpg"],   # 미국 상표 등록 (1910, F. E. Kreuger)
    "kr_tm_jungle.jpg": [SERV + "trmk/1t80000/1t80000/1t80300/1t80364v.jpg"],
    "kr_tm_planet.jpg": [SERV + "trmk/1t60000/1t62000/1t62100/1t62155v.jpg"],
    "kr_tm_lapgirl.jpg": [SERV + "trmk/1t70000/1t79000/1t79700/1t79765v.jpg"],
    # 위키미디어 공용 (퍼블릭 도메인 · CC0)
    "kr_time29.jpg": [WM + "1/19/Ivar_Kreuger-TIME-1929.jpg"],                        # TIME 1929.10.28 표지 (PD-US-expired)
    "kr_share12.jpg": [WM + "thumb/d/dc/Kalmar-och-Moensteras-Taendsticksfabriker-1912.jpg/1600px-Kalmar-och-Moensteras-Taendsticksfabriker-1912.jpg",
                       WM + "d/dc/Kalmar-och-Moensteras-Taendsticksfabriker-1912.jpg"],   # 1912년 주식 증서 (사진 CC0)
    "kr_simpl29.jpg": [WM + "8/87/Th_Th_Heine_Simplicissimus_November_1929_Kreuger.jpg"],   # 짐플리치시무스 1929.11.4 (Th. Th. 하이네, 1948 사망)
}

# 그림 비율 (세로/가로) — 받은 파일에서 잼 (조각 크기 계산용)
AR = {
    "c2935": 0.5928, "c2943": 0.5915, "cal1930": 0.9444, "cal1932": 1.1358, "crash29": 0.8179, "h1174": 0.5361,
    "h1176": 0.5361, "h1190": 0.4648, "h1208": 0.4648, "h1223": 0.5009, "h1233": 0.4468, "h1234": 0.4648,
    "h1255": 0.3935, "h1257": 0.7861, "h1263": 0.3926, "h1267": 0.3222, "h1268": 0.4287, "h1270": 0.4287,
    "h1271": 0.7509, "h1272": 0.4296, "h1320": 0.4287, "h1321": 0.4287, "h1355": 0.3935, "h1357": 0.4287,
    "h1371": 0.5, "hoover": 1.2915, "keller": 1.2915, "lh": 1.1522, "n01_1908": 0.8434, "n01_born": 0.4757,
    "n01_head": 0.1003, "n01_largest": 0.1791, "n01_list": 0.2047, "n01_match": 0.2966, "n01_photos": 1.6704, "n01_piles": 0.212,
    "n01_portrait": 1.6954, "n02_head": 0.1627, "n03": 0.6179, "n04_head": 1.0211, "n04_names": 1.0697, "n05": 1.6068,
    "n07": 1.558, "n08": 0.8913, "n09": 0.8376, "n09_mystery": 0.4523, "n09_silence": 0.2239, "n10": 0.9641,
    "n11": 1.3692, "n12": 2.854, "n14_head": 0.3419, "n14_lunch": 0.5249, "n14_punct": 0.2363, "n16": 2.8141,
    "n16_top": 1.2622, "n17": 1.0193, "n18": 2.8877, "n19": 3.152, "n20": 1.3723, "n21_lead": 2.1554,
    "n21_maid": 0.7911, "n21_money": 1.4127, "n22": 0.8, "n23": 0.6448, "n24": 1.0371, "n25": 1.9478,
    "n26": 1.1302, "n27": 0.4025, "nablus_box": 0.6927, "nablus_dip": 0.6998, "nablus_lathe": 0.714, "norbeck": 1.3755,
    "paris03": 1.0717, "share12": 1.414, "simpl29": 1.102, "stat74": 0.4983, "stat90": 0.3105, "sthlm97": 0.6829,
    "sthlm_kt": 0.6937, "time29": 1.318, "tm_jungle": 1.4884, "tm_lapgirl": 1.4841, "tm_monsteras": 1.4905, "tm_planet": 1.4884,
    "wallbroad": 0.7127,
}

# 흐린 배경(plate)용 구간 더 (9점 행동강령: 한 구간은 2비트까지 → 문서 장면 뒤판마다 다른 구간)
FOOTAGE.update({
    "kr_wh_fire": ("kr_un29", 22.0, 6.0, W), "kr_chi2": ("kr_un32", 92.0, 6.0, W), "kr_chi3": ("kr_un32", 112.0, 6.0, W),
    "kr_bread4": ("kr_un30", 26.0, 5.0, W),
    "kr_ny_brook2": ("kr_nyc21", 66.0, 6.0, W), "kr_ny_post": ("kr_nyc21", 196.0, 6.0, W), "kr_gm_harbor2": ("kr_gm27b", 400.0, 6.0, W), "kr_lv_skansen2": ("kr_levy", 336.0, 6.0, W),
    "kr_mh_ferry2": ("kr_manh", 82.0, 6.0, W), "kr_mh_crowd2": ("kr_manh", 106.0, 6.0, W), "kr_mh_steel3": ("kr_manh", 214.0, 5.0, W),
    "kr_mh_steam2": ("kr_manh", 286.0, 6.0, W),
    "kr_sw_motor2": ("kr_swpr26", 20.0, 6.0, W),
    "kr_st_inflate": ("kr_ball13", 8.0, 6.0, W), "kr_st_crowd2": ("kr_ball13", 40.0, 6.0, W),
    "kr_air_city3": ("kr_air13", 6.0, 6.0, W), "kr_air_city4": ("kr_air13", 13.0, 6.0, W), "kr_air_arch2": ("kr_air13", 132.0, 6.0, W),
    "kr_fp_map3": ("kr_port27", 62.0, 8.0, W), "kr_fp_harbor2": ("kr_port27", 112.0, 6.0, W), "kr_fp_harbor3": ("kr_port27", 132.0, 6.0, W),
    "kr_fp_harbor4": ("kr_port27", 152.0, 6.0, W), "kr_fp_ships": ("kr_port27", 200.0, 6.0, W), "kr_fp_crane2": ("kr_port27", 226.0, 6.0, W),
    "kr_fp_crane3": ("kr_port27", 242.0, 6.0, W), "kr_fp_coffee": ("kr_port27", 282.0, 6.0, W), "kr_fp_coffee2": ("kr_port27", 302.0, 6.0, W),
    "kr_gr_ext2": ("kr_grip25", 80.0, 6.0, W), "kr_gr_ext3": ("kr_grip25", 96.0, 6.0, W), "kr_gr_quay2": ("kr_grip25", 146.0, 6.0, W),
    "kr_gr_salon2": ("kr_grip25", 222.0, 6.0, W), "kr_gr_library2": ("kr_grip25", 282.0, 6.0, W), "kr_gr_smoke2": ("kr_grip25", 332.0, 6.0, W),
    "kr_gr_dining2": ("kr_grip25", 453.0, 6.0, W),
    "kr_pr_draw2": ("kr_print21", 112.0, 6.0, W), "kr_pr_draw3": ("kr_print21", 124.0, 6.0, W),
    "kr_pr_airbrush3": ("kr_print21", 190.0, 6.0, W), "kr_pr_press2": ("kr_print21", 1278.0, 6.0, W), "kr_pr_plates2": ("kr_print21", 1394.0, 6.0, W), "kr_pr_stereo3": ("kr_print21", 1560.0, 6.0, W), "kr_pr_phone2": ("kr_print21", 1722.0, 6.0, W),
})
