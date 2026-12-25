import csv


class TangshiPipeline:
    """将采集的唐诗数据保存到 CSV 文件"""

    def open_spider(self, spider):
        self.file = open('tangshi_data.csv', 'w', newline='', encoding='utf-8-sig')
        self.writer = csv.writer(self.file)
        self.writer.writerow(['诗名', '作者/朝代', '详情页链接'])

    def process_item(self, item, spider):
        self.writer.writerow([item['title'], item['author'], item['link']])
        return item

    def close_spider(self, spider):
        self.file.close()