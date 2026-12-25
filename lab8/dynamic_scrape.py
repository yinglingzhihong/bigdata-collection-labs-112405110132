import asyncio
import csv
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto('https://movie.douban.com/top250', timeout=60000, wait_until='domcontentloaded')

        await page.wait_for_selector('div.item', timeout=30000)

        all_movies = []
        seen = set()

        for page_num in range(1, 4):
            await page.wait_for_selector('div.item', timeout=30000)

            items = await page.locator('div.item').all()
            for item in items:
                title = (await item.locator('.title').first.inner_text()).strip()
                rating = (await item.locator('.rating_num').inner_text()).strip()
                link = await item.locator('a').first.get_attribute('href')

                if link and link not in seen:
                    seen.add(link)
                    all_movies.append([title, rating, link])

            with open('movies.csv', 'w', newline='', encoding='utf-8-sig') as f:
                writer = csv.writer(f)
                writer.writerow(['电影名称', '评分', '链接'])
                writer.writerows(all_movies)

            print(f'第 {page_num} 页采集完成，累计 {len(all_movies)} 条')

            next_btn = page.locator('span.next a')
            if await next_btn.count() == 0:
                break
            await next_btn.click()
            await page.wait_for_timeout(1000)

        for _ in range(3):
            await page.mouse.wheel(0, 3000)
            await page.wait_for_timeout(800)

        print('最终采集条数:', len(all_movies))
        await browser.close()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
try:
    loop.run_until_complete(main())
finally:
    loop.close()