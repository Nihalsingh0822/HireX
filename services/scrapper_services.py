from backend.config import companies


def run_all_scrapers():
    all_jobs = []

    for company in companies:
        scraper_class = company["scraper"]

        if "config" in company:
            scraper = scraper_class(
                company["name"],
                company["url"],
                company["config"]
            )
        else:
            scraper = scraper_class(
                company["name"],
                company["url"]
            )

        jobs = scraper.scrape()
        all_jobs.extend(jobs)

    return all_jobs