import requests
from bs4 import BeautifulSoup
import csv

def crawl_news():
    url = "https://www.chinanews.com.cn/scroll-news/news1.html"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        resp = requests.get(url, headers=headers, timeout=10)
        resp.encoding = "utf-8"
        soup = BeautifulSoup(resp.text, "lxml")
        li_list = soup.select(".content_list li")
        result = []
        for li in li_list:
            title_tag = li.select_one(".dd_bt a")
            if not title_tag:
                continue
            title = title_tag.get_text(strip=True)
            link = title_tag["href"]
            if link.startswith("/"):
                link = "https://www.chinanews.com.cn" + link
            source_tag = li.select_one(".dd_lai")
            source = source_tag.get_text(strip=True) if source_tag else ""
            time_tag = li.select_one(".dd_time")
            news_time = time_tag.get_text(strip=True) if time_tag else ""
            result.append([title, link, source, news_time])

        with open("百度新闻.csv", "w", encoding="utf-8-sig", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["新闻标题", "链接", "来源", "时间"])
            writer.writerows(result)
        print("【案例2完成】新闻数据已保存到 百度新闻.csv")
    except Exception as e:
        print(f"【案例2访问异常】{e}")

if __name__ == "__main__":
    crawl_news()
