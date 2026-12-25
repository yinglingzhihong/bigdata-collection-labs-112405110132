import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

async def main():
    html_path = Path('form_demo.html').resolve()
    file_url = html_path.as_uri()
    print('打开页面:', file_url)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(file_url, timeout=60000, wait_until='domcontentloaded')

        await page.fill('#username', '张三')

        await page.select_option('#city', 'sh')

        await page.check('#agree')

        await page.hover('#hoverBtn')

        await page.click('#submitBtn')

        result = await page.locator('#result').inner_text()
        print('表单提交结果:', result)

        await browser.close()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
try:
    loop.run_until_complete(main())
finally:
    loop.close()