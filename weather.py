import time
import requests

날씨설명 = {
    0: "☀️ 맑음", 1: "🌤 대체로 맑음", 2: "⛅ 구름 조금", 3: "☁️ 흐림",
    45: "🌫 안개", 48: "🌫 짙은 안개",
    51: "🌦 약한 이슬비", 53: "🌦 이슬비", 55: "🌧 굵은 이슬비",
    61: "🌧 약한 비", 63: "🌧 비", 65: "🌧 강한 비",
    71: "🌨 약한 눈", 73: "❄️ 눈", 75: "❄️ 강한 눈",
    80: "🌦 소나기", 81: "🌧 강한 소나기", 82: "⛈ 매우 강한 소나기",
    95: "⛈ 천둥번개",
}

대상도시들 = [
    {"이름": "기장", "위도": 35.24, "경도": 129.21},
    {"이름": "부산", "위도": 35.18, "경도": 129.08},
    {"이름": "서울", "위도": 37.57, "경도": 126.98},
    {"이름": "제주", "위도": 33.50, "경도": 126.53},
    {"이름": "독도", "위도": 37.20, "경도": 131.90},
    {"이름": "진주", "위도": 35.18, "경도": 128.11},
]


def 날씨가져오기(위도, 경도):
    """성공하면 dict, 실패하면 None 을 돌려준다"""
    주소 = "https://api.open-meteo.com/v1/forecast"
    질문 = {
        "latitude": 위도,
        "longitude": 경도,
        "current": "temperature_2m,weather_code,wind_speed_10m,relative_humidity_2m",
        "timezone": "Asia/Seoul",
    }

    try:
        답 = requests.get(주소, params=질문, timeout=10)
        if 답.status_code != 200:
            print(f"[날씨 API 오류] status={답.status_code}, body={답.text[:200]}")
            return None

        데이터 = 답.json()
        지금 = 데이터.get("current")
        if not 지금:
            print(f"[날씨 데이터 없음] json={데이터}")
            return None

        return {
            "시각": 지금["time"],
            "기온": 지금["temperature_2m"],
            "습도": 지금["relative_humidity_2m"],
            "바람": 지금["wind_speed_10m"],
            "날씨": 날씨설명.get(지금["weather_code"], "🤷 모르는 날씨"),
        }
    except Exception as e:
        print(f"[날씨 예외 발생] {type(e).__name__}: {e}")
        return None


def _도시블록_만들기(도시이름, 날씨):
    lines = [
        "=" * 34,
        f"  📍 {도시이름}",
        "=" * 34,
    ]

    if 날씨 is None:
        lines.append("  날씨를 가져오지 못했어 😢(내일 다시 시도)")
        return "\n".join(lines)

    기온 = 날씨["기온"]
    lines.extend([
        f"  {날씨['날씨']}",
        f"  🌡  기온  {기온}도",
        f"  💧 습도  {날씨['습도']}%",
        f"  💨 바람  {날씨['바람']}km/h",
        f"  🕐 기준  {날씨['시각']}",
    ])

    if 기온 >= 30:
        lines.append("  → 찜통데이 당첨")
    elif 기온 >= 15:
        lines.append("  → 온화한 날씨")
    elif 기온 >= 7:
        lines.append("  → 겉옷 하나 챙겨")
    else:
        lines.append("  → 겨울왕국")

    if 날씨["바람"] >= 20.0:
        lines.append("  바람 강함")

    if 날씨["습도"] >= 80.0:
        lines.append("  오늘 날씨는: 수족관🌊")

    return "\n".join(lines)


def get_weather_report():
    blocks = []
    모은것 = []

    for idx, 도시 in enumerate(대상도시들):
        날씨 = 날씨가져오기(도시["위도"], 도시["경도"])
        blocks.append(_도시블록_만들기(도시["이름"], 날씨))

        if 날씨 is not None:
            모은것.append({
                "이름": 도시["이름"],
                "기온": 날씨["기온"],
                "설명": 날씨["날씨"],
            })

        if idx < len(대상도시들) - 1:
            time.sleep(0.3)

    모은것.sort(key=lambda x: x["기온"], reverse=True)

    summary_lines = ["", "🌡 오늘 기온 순위", ""]
    for 등수, 항목 in enumerate(모은것, 1):
        summary_lines.append(f"  {등수}위  {항목['이름']:4} {항목['기온']:>5}도  {항목['설명']}")

    if 모은것:
        summary_lines.append("")
        summary_lines.append(f"🔥 제일 더운 곳: {모은것[0]['이름']} {모은것[0]['기온']:>5}도")
        summary_lines.append(f"🧊 제일 추운 곳: {모은것[-1]['이름']} {모은것[-1]['기온']:>5}도")

    report = "\n\n".join(blocks) + "\n" + "\n".join(summary_lines)
    return {
        "message": report,
        "ranking": 모은것,
    }