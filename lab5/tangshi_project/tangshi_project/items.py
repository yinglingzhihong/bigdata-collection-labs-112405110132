import scrapy


class TangshiItem(scrapy.Item):
    # 诗名
    title = scrapy.Field()
    # 作者/朝代
    author = scrapy.Field()
    # 详情页链接
    link = scrapy.Field()