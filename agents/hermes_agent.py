from scrapy.crawler import CrawlerProcess
from scrapy.utils.project import get_project_settings

from scraper.spiders.website_spider import WebsiteSpider


class HermesAgent:

    def __init__(self):

        self.settings = get_project_settings()

    def run(
        self,
        keyword: str,
        city: str,
        limit: int,
    ):

        process = CrawlerProcess(self.settings)

        process.crawl(
            WebsiteSpider,
            keyword=keyword,
            city=city,
            limit=limit,
        )

        process.start()