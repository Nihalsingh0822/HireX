import requests
from .base_scrapper import BaseScraper


class LeverScraper(BaseScraper):

    def scrape(self):
        response = requests.get(self.url)
        data = response.json()

        jobs = []

        for job in data:
            jobs.append({
                "company": self.company_name,
                "title": job.get("text"),
                "location": job.get("categories", {}).get("location"),
                "description": job.get("descriptionPlain"),
                "apply_link": job.get("hostedUrl")
            })

        return jobs