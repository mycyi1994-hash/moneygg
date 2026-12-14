"""국가 코드(ISO3) → 한글 이름 · 국기 코드(ISO2) · 막대 색."""

from __future__ import annotations

import hashlib

# ISO3: (한글 이름, 국기 코드, 색)
COUNTRIES = {
    "USA": ("미국", "us", "#3d7bff"), "CHN": ("중국", "cn", "#ff3b3b"),
    "JPN": ("일본", "jp", "#ff6b9a"), "DEU": ("독일", "de", "#f5b400"),
    "GBR": ("영국", "gb", "#7c6cff"), "FRA": ("프랑스", "fr", "#3fa9ff"),
    "IND": ("인도", "in", "#ff9233"), "ITA": ("이탈리아", "it", "#2ec27e"),
    "BRA": ("브라질", "br", "#19b35a"), "CAN": ("캐나다", "ca", "#ff5468"),
    "RUS": ("러시아", "ru", "#5b8cff"), "KOR": ("한국", "kr", "#00d2ff"),
    "ESP": ("스페인", "es", "#ffc533"), "AUS": ("호주", "au", "#2bd4bd"),
    "MEX": ("멕시코", "mx", "#13a36b"), "NLD": ("네덜란드", "nl", "#ff7a1a"),
    "SAU": ("사우디", "sa", "#18a957"), "CHE": ("스위스", "ch", "#ff4040"),
    "SWE": ("스웨덴", "se", "#4f8dff"), "IRN": ("이란", "ir", "#36c46f"),
    "ARG": ("아르헨티나", "ar", "#7cc8ff"), "BEL": ("벨기에", "be", "#f7c331"),
    "POL": ("폴란드", "pl", "#ff4d6d"), "TUR": ("튀르키예", "tr", "#ef4444"),
    "IDN": ("인도네시아", "id", "#ff6f6f"), "ARE": ("아랍에미리트", "ae", "#20b26b"),
    "AZE": ("아제르바이잔", "az", "#30a8e0"), "BHR": ("바레인", "bh", "#e5484d"),
    "CHL": ("칠레", "cl", "#4a7dff"), "COL": ("콜롬비아", "co", "#ffcf33"),
    "CRI": ("코스타리카", "cr", "#5a6dff"), "CZE": ("체코", "cz", "#4d7dff"),
    "DNK": ("덴마크", "dk", "#f03e4f"), "EGY": ("이집트", "eg", "#e5a00d"),
    "EUZ": ("유로존", "eu", "#3b6cff"), "GTM": ("과테말라", "gt", "#4fb3ff"),
    "HKG": ("홍콩", "hk", "#ff4f64"), "HND": ("온두라스", "hn", "#43a3ff"),
    "HUN": ("헝가리", "hu", "#3cb371"), "ISR": ("이스라엘", "il", "#4c8dff"),
    "JOR": ("요르단", "jo", "#2fa85a"), "KWT": ("쿠웨이트", "kw", "#22a45d"),
    "LBN": ("레바논", "lb", "#2fbf71"), "LKA": ("스리랑카", "lk", "#f2a516"),
    "MDA": ("몰도바", "md", "#3a7bff"), "MYS": ("말레이시아", "my", "#ffcc33"),
    "NIC": ("니카라과", "ni", "#3d8bff"), "NOR": ("노르웨이", "no", "#ff5a5a"),
    "NZL": ("뉴질랜드", "nz", "#6a5cff"), "OMN": ("오만", "om", "#e8414f"),
    "PAK": ("파키스탄", "pk", "#1e9e52"), "PER": ("페루", "pe", "#ff5c5c"),
    "PHL": ("필리핀", "ph", "#3f7bff"), "QAT": ("카타르", "qa", "#b0365a"),
    "ROU": ("루마니아", "ro", "#ffd23f"), "SGP": ("싱가포르", "sg", "#ff4757"),
    "THA": ("태국", "th", "#5b6cff"), "TWN": ("대만", "tw", "#ff4f4f"),
    "UKR": ("우크라이나", "ua", "#3da0ff"), "URY": ("우루과이", "uy", "#5fb0ff"),
    "VEN": ("베네수엘라", "ve", "#ffcc29"), "VNM": ("베트남", "vn", "#ff4040"),
    "ZAF": ("남아공", "za", "#1fad66"), "NGA": ("나이지리아", "ng", "#1fae5b"),
    "AUT": ("오스트리아", "at", "#ff5050"), "IRL": ("아일랜드", "ie", "#22b573"),
    "GHA": ("가나", "gh", "#2fbf71"), "PRT": ("포르투갈", "pt", "#e5484d"),
    "GRC": ("그리스", "gr", "#4f8dff"),
    "CYP": ("키프로스", "cy", "#f2a516"), "PRI": ("푸에르토리코", "pr", "#ff4d6d"),
    "SVN": ("슬로베니아", "si", "#4f8dff"), "MLT": ("몰타", "mt", "#ff4d6d"), "ISL": ("아이슬란드", "is", "#4f8dff"),
    "LUX": ("룩셈부르크", "lu", "#3fa9ff"), "FIN": ("핀란드", "fi", "#4f8dff"),
}

_PALETTE = ["#3d7bff", "#ff4d6d", "#2ec27e", "#ffb02e", "#7c6cff", "#2bd4bd", "#ff7a1a", "#4fb3ff"]


def info(iso3: str, fallback_name: str = "") -> dict:
    """{id, name, flag, color}"""
    if iso3 in COUNTRIES:
        name, flag, color = COUNTRIES[iso3]
    else:
        name, flag = fallback_name or iso3, iso3[:2].lower()
        try:
            import pycountry
            c = pycountry.countries.get(alpha_3=iso3)
            if c:
                flag = c.alpha_2.lower()
        except ImportError:
            pass
        color = _PALETTE[int(hashlib.md5(iso3.encode()).hexdigest(), 16) % len(_PALETTE)]
    return {"id": iso3, "name": name, "flag": flag, "color": color}


def is_country(iso3: str) -> bool:
    """세계은행 지역/소득 묶음(WLD, EAS …) 이 아닌 실제 국가인지."""
    try:
        import pycountry
        return pycountry.countries.get(alpha_3=iso3) is not None
    except ImportError:
        return iso3 in COUNTRIES
