import requests
from bs4 import BeautifulSoup
import csv
def crawl_university_rank():
    url = "http://www.bspider.top/gaosan/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = resp.apparent_encoding
        soup = BeautifulSoup(resp.text, "lxml")
        tr_list = soup.select("table tbody tr")
        result = []
        for tr in tr_list:
            td_list = tr.select("td")
            rank = td_list[0].get_text(strip=True)
            school = td_list[1].get_text(strip=True)
            score = td_list[2].get_text(strip=True)
            star = td_list[3].get_text(strip=True)
            level = td_list[4].get_text(strip=True)
            row_data = [rank, school, score, star, level]
            result.append(row_data)
        with open("大学排名.csv", "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["排名", "学校名称", "总分", "星级", "办学层次"])
            writer.writerows(result)
        print("【案例1完成】大学排名数据已保存到 大学排名.csv")
    except Exception as e:
        print(f"【案例1访问异常】{e}")

if __name__ == "__main__":
    crawl_university_rank()
