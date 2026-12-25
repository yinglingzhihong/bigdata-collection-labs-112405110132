import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)

        context1 = await browser.new_context()
        page1 = await context1.new_page()
        await page1.goto('https://www.baidu.com', timeout=60000, wait_until='domcontentloaded')
        await context1.add_cookies([{
            'name': 'test_cookie',
            'value': 'context1_value',
            'url': 'https://www.baidu.com'
        }])
        cookies1 = await context1.cookies()
        print('上下文1 Cookie:', cookies1)

        context2 = await browser.new_context()
        page2 = await context2.new_page()
        await page2.goto('https://www.baidu.com', timeout=60000, wait_until='domcontentloaded')
        cookies2 = await context2.cookies()
        print('上下文2 Cookie:', cookies2)

        has_test_cookie_in_ctx1 = any(c['name'] == 'test_cookie' for c in cookies1)
        has_test_cookie_in_ctx2 = any(c['name'] == 'test_cookie' for c in cookies2)
        if has_test_cookie_in_ctx1 and not has_test_cookie_in_ctx2:
            print('结论：上下文隔离生效，上下文2无法读取上下文1的 Cookie')
        else:
            print('结论：请检查隔离结果')

        await browser.close()

loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)
try:
    loop.run_until_complete(main())
finally:
    loop.close()