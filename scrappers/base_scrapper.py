class BaseScraper:
    def __init__(self, company_name, url):
        self.company_name = company_name
        self.url = url

    def scrape(self):
        raise NotImplementedError("Scrape method must be implemented")