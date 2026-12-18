import requests
from bs4 import BeautifulSoup
import pymysql

def get_house():
    url = "http://www.bspider.top/anjuke"
    headers = {
        "User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    resp = requests.get(url, headers=headers, timeout=10)
    resp.encoding = "utf-8"
    soup = BeautifulSoup(resp.text, "html.parser")
    house_list = soup.find_all("div", class_="property")
    data = []
    for item in house_list:
        try:
            title_tag = item.select_one(".property-content-title-name")
            title = title_tag.get_text(strip=True)
            link_tag = item.select_one("a.property-ex")
            url = link_tag["href"]
            type_tag = item.select_one(".property-content-info-attribute")
            house_type = type_tag.get_text(strip=True)
            total_price_tag = item.select_one(".property-price-total-num")
            total_price = total_price_tag.get_text(strip=True) + "万"
            avg_price_tag = item.select_one(".property-price-average")
            avg_price_str = avg_price_tag.get_text(strip=True).replace("元/㎡","")
            try:
                score = float(avg_price_str)
            except:
                score = 0.0
            info_parts = item.select(".property-content-info-text")
            detail = " | ".join(p.get_text(strip=True) for p in info_parts)
            comm_name = item.select_one(".property-content-info-comm-name")
            if comm_name:
                detail = comm_name.get_text(strip=True) + " | " + detail

            data.append({
                "title": title,
                "author": house_type,
                "info_text": detail,
                "score": score,
                "price": total_price,
                "url": url
            })
        except Exception as e:
            print(f"单条解析失败：{e}")
    return data

def save_db(house_data):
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
    for h in house_data:
        cur.execute(sql, (h["title"], h["author"], h["info_text"], h["score"], h["price"], h["url"]))
        print(f"✅插入：{h['title']}")
    conn.commit()
    cur.close()
    conn.close()
    print("全部入库完成")

if __name__ == "__main__":
    houses = get_house()
    if len(houses) == 0:
        print("⚠️内容获取失败")
    else:
        save_db(houses)
