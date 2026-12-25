import scrapy
from tangshi_project.items import TangshiItem


class TangshiSpider(scrapy.Spider):
    name = 'tangshi'
    allowed_domains = ['guwendao.net']
    start_urls = ['https://www.guwendao.net/gushi/tangshi.aspx']

    custom_settings = {
        'DEFAULT_REQUEST_HEADERS': {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Referer': 'https://www.guwendao.net/',
        },
        # 最多抓 30 条自动停止，避免一直爬
        'CLOSESPIDER_ITEMCOUNT': 30,
    }

    def parse(self, response):
        # 定位所有诗词详情页链接
        links = response.xpath('//a[contains(@href,"shiwenv_")]/@href').getall()
        for href in links:
            yield response.follow(href, callback=self.parse_detail)

    def parse_detail(self, response):
        item = TangshiItem()

        # 诗题
        title_list = response.xpath('//h1//text()').getall()
        item['title'] = ''.join(title_list).strip()

        # 作者/朝代，清理多余空白和换行
        author = response.xpath('//p[contains(@class,"source")]//text()').getall()
        item['author'] = ' '.join(''.join(author).split())

        # 详情页链接
        item['link'] = response.url

        yield item