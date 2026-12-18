from selenium import webdriver
from selenium.webdriver.edge.service import Service
from selenium.webdriver.common.by import By
import time

service = Service(r"E:\edgedriver_win64\msedgedriver.exe")
driver = webdriver.Edge(service=service)
driver.maximize_window()
driver.implicitly_wait(10)

url = "https://www.shanghairanking.cn/rankings/bcur/2025"
driver.get(url)
time.sleep(3)

data_all = []

tr_list = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")
for tr in tr_list:
    tds = tr.find_elements(By.TAG_NAME, "td")
    rank = tds[0].text
    school_name = tds[1].text
    province = tds[2].text
    score = tds[4].text
    row_data = {"排名": rank, "学校": school_name, "省份": province, "总分": score}
    data_all.append(row_data)
    print(row_data)

with open("rank.txt", "w", encoding="utf-8") as f:
    for item in data_all:
        line_str = f"{item['排名']}\t{item['学校']}\t{item['省份']}\t{item['总分']}\n"
        f.write(line_str)

time.sleep(6)
driver.quit()
