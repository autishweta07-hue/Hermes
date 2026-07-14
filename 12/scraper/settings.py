BOT_NAME = "scraper"

SPIDER_MODULES = ["scraper.spiders"]
NEWSPIDER_MODULE = "scraper.spiders"

ROBOTSTXT_OBEY = False

DOWNLOAD_DELAY = 1

CONCURRENT_REQUESTS = 8

RETRY_ENABLED = True
RETRY_TIMES = 3

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 "
    "(KHTML, like Gecko) "
    "Chrome/138.0.0.0 Safari/537.36"
)

FEED_EXPORT_ENCODING = "utf-8"

ITEM_PIPELINES = {
    "scraper.pipelines.CleanPipeline": 300,
}

LOG_LEVEL = "INFO"