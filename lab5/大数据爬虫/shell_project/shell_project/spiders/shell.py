import scrapy
from shell_project.items import ShellsItem


class ShellSpider(scrapy.Spider):
    # 爬虫名，必须和运行命令 scrapy crawl shell 一致
    name = 'shell'
    allowed_domains = ['ke.com']
    start_urls = ['https://xa.ke.com/loupan/']

    def parse(self, response):
        # XPath：定位房源列表中的每个 li 节点
        li_list = response.xpath('//ul[@class="resblock-list-wrapper"]/li')

        for li in li_list:
            item = ShellsItem()

            # 提取楼盘名称（兼容 resblock-name 下的 a 或直接文本）
            house = li.xpath('.//div[contains(@class,"resblock-name")]//a/text()').get()
            if not house:
                house = li.xpath('.//div[contains(@class,"resblock-name")]//text()').get()
            item['house'] = house.strip() if house else ''

            # 提取楼盘地址（兼容 resblock-location 下所有 span/a 文本）
            address_list = li.xpath(
                './/div[contains(@class,"resblock-location")]//span/text()'
                ' | .//div[contains(@class,"resblock-location")]//a/text()'
            ).getall()
            item['address'] = ''.join(address_list).strip()

            # 提取房价
            price = li.xpath('.//div[contains(@class,"resblock-price")]//span[@class="number"]/text()').get()
            if not price:
                price = li.xpath('.//div[contains(@class,"resblock-price")]//text()').get()
            item['price'] = price.strip() if price else ''

            yield item