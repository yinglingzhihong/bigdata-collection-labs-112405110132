import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto('https://www.baidu.com', timeout=60000, wait_until='domcontentloaded')

        css_loc = page.locator('#kw')
        print('CSS #kw 数量:', await css_loc.count())

        xpath_loc = page.locator('xpath=//input[@id="kw"]')
        print('XPath 数量:', await xpath_loc.count())

        role_loc = page.get_by_role('textbox')
        print('语义化 textbox 数量:', await role_loc.count())

        links = page.locator('a')
        print('a 标签总数:', await links.count())

        await browser.close()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
try:
    loop.run_until_complete(main())
finally:
    loop.close()