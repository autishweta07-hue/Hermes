import scrapy


class LeadItem(scrapy.Item):
    company_name = scrapy.Field()
    lead_name = scrapy.Field()
    phone = scrapy.Field()
    email = scrapy.Field()
    linkedin = scrapy.Field()
    website = scrapy.Field()