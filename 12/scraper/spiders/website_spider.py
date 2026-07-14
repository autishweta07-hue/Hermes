import scrapy

from scraper.items import LeadItem


class WebsiteSpider(scrapy.Spider):

    name = "website"

    def __init__(
        self,
        keyword=None,
        city=None,
        limit=100,
        *args,
        **kwargs
    ):

        super().__init__(*args, **kwargs)

        self.keyword = keyword
        self.city = city
        self.limit = int(limit)

    def start_requests(self):

        # Replace this list with URLs obtained from
        # your company's approved lead source or
        # another permitted directory/API.

        urls = [
            "https://example.com"
        ]

        for url in urls:

            yield scrapy.Request(
                url=url,
                callback=self.parse
            )

    def parse(self, response):

        item = LeadItem()

        item["company_name"] = response.css("title::text").get(default="")

        item["lead_name"] = ""

        item["phone"] = ""

        item["email"] = ""

        item["linkedin"] = ""

        item["website"] = response.url

        yield item