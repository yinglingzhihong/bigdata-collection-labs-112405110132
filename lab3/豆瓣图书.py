import requests
from bs4 import BeautifulSoup
import pymysql

def get_book():
    url = "http://www.bspider.top/doubanbook"
    headers = {
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    resp = requests.get(url, headers=headers, timeout=10)
    resp.encoding = "utf-8"
    soup = BeautifulSoup(resp.text, "html.parser")
    book_list = []
    uls = soup.find_all("ul", class_=["cover-col-4 clearfix", "cover-col-4 pl20 clearfix"])
    for ul in uls:
        for li in ul.find_all("li"):
            try:
                a_tag = li.select_one("div.detail-frame h2 a")
                title = a_tag.get_text(strip=True)
                link = a_tag["href"]
                score_span = li.select_one("span.font-small.color-lightgray")
                score_text = score_span.get_text(strip=True) if score_span else "0"
                try:
                    score = float(score_text)
                except:
                    score = 0.0
                pub_p = li.select_one("p.color-gray")
                pub_info = pub_p.get_text(strip=True) if pub_p else ""
                if "/" in pub_info:
                    parts = pub_info.split("/")
                    author = parts[0].strip()
                    info_text = "/".join(parts[1:]).strip()
                else:
                    author = pub_info
                    info_text = ""
                book_list.append({
                    "title": title,
                    "author": author,
                    "info_text": info_text,
                    "score": score,
                    "price": "",
                    "url": link
                })
            except Exception as e:
                print("单条解析异常：", e)
    return book_list


def save_db(book_list):
    conn = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password="zcwwcy609318",
        database="spider",
        charset="utf8mb4"
    )
    cur = conn.cursor()
    sql = """
    INSERT INTO info(title, author, info_text, score, price, url)
    VALUES(%s, %s, %s, %s, %s, %s)
    """
    for b in book_list:
        cur.execute(sql, (b["title"], b["author"], b["info_text"], b["score"], b["price"], b["url"]))
        print(f"✅插入图书：{b['title']}")
    conn.commit()
    cur.close()
    conn.close()
    print("图书全部入库完成！")


if __name__ == "__main__":
    books = get_book()
    print("一共抓取：", len(books), "本")
    if len(books) > 0:
        save_db(books)
    else:
        print("⚠️没有获取到任何图书数据")
