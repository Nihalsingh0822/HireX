import requests
from bs4 import BeautifulSoup
from scrappers.base_scrapper import BaseScraper
from urllib.parse import urljoin


class StaticScraper(BaseScraper):
    def __init__(self, company_name, url, config):
        super().__init__(company_name, url)
        self.config = config

    def scrape(self):
        response = requests.get(self.url , timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        jobs = []

        job_elements = soup.select(self.config["job_list_selector"])

        for job in job_elements:
            title = job.get_text(strip=True)

            link_tag = job.select_one(self.config["job_link_selector"])
            apply_link = urljoin(self.url, link_tag["href"]) if link_tag else None

            jobs.append({
                "company": self.company_name,
                "title": title,
                "location": None,
                "description": None,
                "apply_link": apply_link
            })

        return jobs