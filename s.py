



#required imports

import scrapy
from scrapy.crawler import CrawlerProcess

# make Our Spider

class LordLaptop(scrapy.Spider):

    name = "lordlaptop"

    def start_requests(self):
        string = 'https://lordlaptop.com/collections/laptops?page='
        urls = []
        for i in range(1,16):
            urls.append((string+str(i)))
        for url in urls:
            yield scrapy.Request(url = url , callback = self.parse1)

    def parse1(self , response):
        links = response.xpath('//div.product__title/a/@href').extract()
        for link in links:
            yield scrapy.follow(url = link , callback = self.parse2)

    def parse2(self , response):
        price = response.css('span.product-price__price > span::text').extract()
        laptop = response.css('h1.product-single__title::text' ).extract()

        prices[laptop] = price

prices = dict()



process = CrawlerProcess()
process.crawl(LordLaptop)
process.start()

print(len(prices))
