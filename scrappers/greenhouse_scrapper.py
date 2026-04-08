import requests
from .base_scrapper import BaseScraper


class GreenhouseScraper(BaseScraper):

    def scrape(self):
        response = requests.get(self.url)
        data = response.json()

        jobs = []

        for job in data.get("jobs", []):
            jobs.append({
                "company": self.company_name,
                "title": job.get("title"),
                "location": job.get("location", {}).get("name"),
                "description": job.get("content"),
                "apply_link": job.get("absolute_url")
            })

        return jobs