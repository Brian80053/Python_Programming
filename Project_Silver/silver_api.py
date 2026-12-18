import os
import pprint
import requests
from dotenv import load_dotenv
from datetime import date

load_dotenv()
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

def get_news_info(search,start=str(date.today()),end=str(date.today()),lan="en",count=0):
    try:
        url = "https://newsapi.org/v2/everything"
        params = {
                    "apiKey": NEWS_API_KEY,
                    "q": search,
                    "from": start,
                    "to": end,
                    "sortBy": "popularity",
                    "language": lan
                }
        response = requests.get(url,params=params,timeout=10)
        if response.status_code != 200:
            print(f"요청 실패 (상태 코드:{response.status_code})")
        data = response.json()
        if data["totalResults"]==0:
            raise Exception("뉴스를 찾지 못했습니다.")
        lists = []
        print(count)
        for i in range(0,min(count,data["totalResults"])):
            lists.append(data["articles"][i])
        return lists
    except requests.exceptions.Timeout as e:
        print(f"서버 응답시간 초과: {e}")
    except requests.exceptions.RequestException as e:
        print(f"요청 중 오류 발생: {e}")
    except Exception as e:
        print(f"오류 발생: {e}")

def get_rest_api_data():
    try:
        url = "https://rest-api-test-self.vercel.app/api/3"
        response = requests.get(url,timeout=10)
        if response.status_code != 200:
            print(f"요청 실패 (상태 코드:{response.status_code})")
        data = response.json()
        rows = []
        for row in data:
            rows.append((row["id"],row["email"],row["address"]["zipcode"],row["address"]["geo"]["lat"],row["address"]["geo"]["lng"]))
        print(rows)
        return rows

    except requests.exceptions.Timeout as e:
        print(f"서버 응답시간 초과: {e}")
    except requests.exceptions.RequestException as e:
        print(f"요청 중 오류 발생: {e}")
    except Exception as e:
        print(f"오류 발생: {e}")
