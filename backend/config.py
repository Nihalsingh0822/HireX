from scrappers.static_scrapper import StaticScraper
from scrappers.greenhouse_scrapper import GreenhouseScraper
from scrappers.lever_scrapper import LeverScraper

companies = [
    {
        "scraper": StaticScraper,
        "name": "RS Software",
        "url": "https://www.rssoftware.com/home/jointeam",
        "config": {
            "job_list_selector": "h2.awsm-job-post-title",
            "job_link_selector": "a"
        }
    },
    {
        "scraper": GreenhouseScraper,
        "name": "GROWW",
        "url": "https://boards-api.greenhouse.io/v1/boards/groww/jobs?content=true"
    },
    {
        "scraper": LeverScraper,
        "name": "SAMBATV",
        "url": "https://api.lever.co/v0/postings/sambatv?mode=json"
    },
    {
    "scraper": GreenhouseScraper,
    "name": "Altium",
    "url": "https://boards-api.greenhouse.io/v1/boards/altium/jobs?content=true"
},
   {
    "scraper": GreenhouseScraper,
    "name": "bombas",
    "url": "https://boards-api.greenhouse.io/v1/boards/bombas/jobs?content=true"
},
   {
        "scraper": LeverScraper,
        "name": "entrata",
        "url": "https://api.lever.co/v0/postings/entrata?mode=json"
}


]