import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto('https://www.baidu.com', timeout=60000, wait_until='domcontentloaded')

        title = await page.locator('title').inner_text()
        print('页面标题:', title)

        href = await page.locator('a').first.get_attribute('href')
        print('第一个链接 href:', href)

        texts = await page.locator('a').all_text_contents()
        print('前5个链接文本:', texts[:5])

        hrefs = await page.locator('a').evaluate_all('els => els.map(e => e.href)')
        print('前5个链接地址:', hrefs[:5])

        await browser.close()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
try:
    loop.run_until_complete(main())
finally:
    loop.close()