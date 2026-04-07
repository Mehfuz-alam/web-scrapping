import scrapy


class BooksSpider(scrapy.Spider):
    name = "books"
    allowed_domains = ["books.toscrape.com"]
    start_urls = ["https://books.toscrape.com/"]

    def parse(self, response):
        for elements in response.xpath("//article[@class='product_pod']"):
            title= elements.xpath("./h3/a/text()").get()
            price= elements.xpath(".//div[@class='product_price']/p[1]/text()").get()
            stock= elements.xpath(".//p[@class='instock availability']/text()[2]").get().strip()
            yield {
                "title": title,
                "price": price,
                "stock": stock
            }
            
            
        next_page= response.xpath("//li[@class='next']/a/@href").get()
        if next_page:
            next_page= response.urljoin(next_page)
            yield scrapy.Request(next_page, callback=self.parse)
            
            

    
