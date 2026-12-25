import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto('https://www.baidu.com', timeout=60000, wait_until='domcontentloaded')

        await page.screenshot(path='baidu_full.png', full_page=True)
        print('整页截图完成')

        locator = page.locator('#kw')
        if await locator.count() > 0:
            await locator.first.screenshot(path='input.png')
            print('元素截图完成')
        else:
            print('未找到输入框，跳过元素截图')

        print('标题:', await page.title())
        print('URL:', page.url)
        print('HTML长度:', len(await page.content()))

        await browser.close()

asyncio.run(main())