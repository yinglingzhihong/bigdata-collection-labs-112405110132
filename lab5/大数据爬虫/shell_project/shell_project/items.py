import scrapy


class ShellsItem(scrapy.Item):
    # 楼盘名称
    house = scrapy.Field()
    # 楼盘地址
    address = scrapy.Field()
    # 房价
    price = scrapy.Field()