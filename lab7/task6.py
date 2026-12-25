import asyncio
import csv
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context()
        page = await context.new_page()

        await page.goto(
            'https://www.shanghairanking.cn/rankings/bcur/2026',
            timeout=60000,
            wait_until='domcontentloaded'
        )

        await page.wait_for_selector('table tbody tr', timeout=60000)

        rows = await page.locator('table tbody tr').all()
        data = []

        for row in rows:
            cells = await row.locator('td').all()
            if len(cells) >= 5:
                rank = (await cells[0].inner_text()).strip()
                name = (await cells[1].inner_text()).strip()
                city = (await cells[2].inner_text()).strip()
                score = (await cells[4].inner_text()).strip()
                data.append([rank, name, city, score])

        with open('shanghairanking_2026.csv', 'w', newline='', encoding='utf-8-sig') as f:
            writer = csv.writer(f)
            writer.writerow(['排名', '学校名称', '城市', '总分'])
            writer.writerows(data)

        print('采集条数:', len(data))
        await browser.close()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
try:
    loop.run_until_complete(main())
finally:
    loop.close()