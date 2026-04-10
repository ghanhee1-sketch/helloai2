import requests
from bs4 import BeautifulSoup
import re

def get_ootd_recommendation(temp, status, dust):
    """온도와 날씨 상태에 따른 구체적인 OOTD 조합 추천"""
    # 1. 온도별 기본 코디 조합
    if temp >= 28:
        ootd = "린넨 셔츠 + 반바지 + 가죽 샌들"
    elif 23 <= temp < 28:
        ootd = "반팔 티셔츠 + 버뮤다 팬츠 + 슬립온"
    elif 20 <= temp < 23:
        ootd = "얇은 가디건 + 데님 팬츠 + 스니커즈"
    elif 17 <= temp < 20:
        ootd = "맨투맨(MTM) + 조거 팬츠 + 러닝슈즈"
    elif 12 <= temp < 17:
        ootd = "셔츠 + 니트 조끼 + 슬랙스 + 로퍼"
    elif 9 <= temp < 12:
        ootd = "트렌치 코트 + 셔츠 + 치노 팬츠 + 단화"
    elif 5 <= temp < 9:
        ootd = "울 코트 + 목폴라 니트 + 기모 슬랙스 + 첼시 부츠"
    else:
        ootd = "롱패딩 + 후드티 + 와이드 데님 + 어그 부츠"

    # 2. 날씨/환경에 따른 포인트 아이템 추가
    acc = []
    if "비" in status or "소나기" in status:
        acc.append("장우산 ☂️")
    if "나쁨" in dust:
        acc.append("KF94 마스크 😷")
    if temp >= 30:
        acc.append("선글라스 🕶️")
    
    acc_text = f" (Point: {', '.join(acc)})" if acc else ""
    return ootd + acc_text

def get_realtime_weather():
    location = input("어느 지역의 날씨가 궁금하신가요? : ").strip()
    if not location: return

    url = f"https://search.naver.com/search.naver?query={location}+날씨"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"}

    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")

        temp_tag = soup.select_one(".temperature_text strong")
        summary_tag = soup.select_one(".before_slash")
        dust_tags = soup.select(".today_chart_list .txt") 

        if temp_tag and summary_tag:
            # 데이터 정제
            raw_temp = temp_tag.get_text(strip=True)
            current_temp = float(re.sub(r'[^0-9.-]', '', raw_temp))
            weather_status = summary_tag.get_text(strip=True)
            dust_status = dust_tags[0].get_text(strip=True) if dust_tags else "정보 없음"

            # OOTD 추천 가져오기
            ootd_result = get_ootd_recommendation(current_temp, weather_status, dust_status)

            # 출력 화면
            print(f"\n📍 [{location}] 실시간 날씨 보고서")
            print("-" * 40)
            print(f"🌡️  현재 온도 : {current_temp}°C")
            print(f"☁️  날씨 상태 : {weather_status}")
            print(f"😷 미세먼지   : {dust_status}")
            print("-" * 40)
            print(f"✨ 오늘의 #OOTD 추천:")
            print(f"   👉 {ootd_result}")
            print("-" * 40)
        else:
            print(f"❌ '{location}'의 날씨 정보를 찾을 수 없습니다.")

    except Exception as e:
        print(f"⚠️ 오류 발생: {e}")

if __name__ == "__main__":
    get_realtime_weather()
    