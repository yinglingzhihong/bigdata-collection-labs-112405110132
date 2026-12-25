import csv


class ShellPipeline:
    """将采集的房源数据保存到 CSV 文件"""

    def open_spider(self, spider):
        self.file = open('shell_data.csv', 'w', newline='', encoding='utf-8-sig')
        self.writer = csv.writer(self.file)
        self.writer.writerow(['楼盘名称', '楼盘地址', '房价'])

    def process_item(self, item, spider):
        self.writer.writerow([item['house'], item['address'], item['price']])
        return item

    def close_spider(self, spider):
        self.file.close()