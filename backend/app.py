from flask import Flask, jsonify
from backend.database import db
from backend.models import rawjob
from services.scrapper_services import run_all_scrapers
from worker.html_cleaner import clean_html

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "postgresql://postgres:Hania%402208@localhost:5432/jobdb"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route('/', methods=['GET'])
def scrape_and_store():

    jobs = run_all_scrapers()
    inserted_count = 0

    for job in jobs:

        new_job_url = job.get("apply_link")
        existing = rawjob.query.filter_by(apply_url=new_job_url).first()

        if existing:
            print("Duplicate skipped")
        else:

            new_job = rawjob(
                company=job["company"],
                title=job["title"],
                location=job.get("location",) or "Not specified",
                description_raw=job.get("description") or "No description provided",
                apply_url=new_job_url,
                processing_status="pending"
            )

            db.session.add(new_job)
            inserted_count += 1

    db.session.commit()

    jobs_to_clean = rawjob.query.filter(rawjob.description_clean == None).all()

    for job in jobs_to_clean:
        job.description_clean = clean_html(job.description_raw)

    db.session.commit()

    return jsonify({
        "total_scraped": len(jobs),
        "inserted_new": inserted_count
    })


if __name__ == '__main__':
    app.run(debug=True)
