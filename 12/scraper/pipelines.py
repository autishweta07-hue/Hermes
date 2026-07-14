import pandas as pd


class CleanPipeline:

    def __init__(self):
        self.items = []

    def process_item(self, item, spider):
        self.items.append(dict(item))
        return item

    def close_spider(self, spider):

        df = pd.DataFrame(self.items)

        if df.empty:
            return

        df = df.fillna("")

        df = df.drop_duplicates(
            subset=["website", "email", "phone"],
            keep="first"
        )

        df.to_csv(
            "exports/leads.csv",
            index=False
        )