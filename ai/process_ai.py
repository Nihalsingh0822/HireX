from pathlib import Path
import sys

# Allow running `python ai/process_ai.py` from project root.
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.app import app
from backend.database import db
from backend.models import rawjob
from ai.prompt import extract_ai


def _normalize_requirements(value):
    if isinstance(value, list):
        return value
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []


def process_jobs(limit=10):
    with app.app_context():
        jobs = (
            rawjob.query
            .filter(rawjob.summary.is_(None), rawjob.description_clean.isnot(None))
            .order_by(rawjob.id.asc())
            .limit(limit)
            .all()
        )

        if not jobs:
            return 0

        for job in jobs:
            try:
                data = extract_ai(job.description_clean or "")

                job.summary = data.get("summary", "") or ""
                job.requirements = _normalize_requirements(data.get("requirements"))
                job.experience = data.get("experience", "") or ""
                job.employment_type = data.get("employment_type", "") or ""
                job.salary = data.get("salary", "") or ""
                job.processing_status = "processed"

                db.session.commit()
                print(f"Processed: {job.id} - {job.title}")

            except Exception as exc:
                db.session.rollback()
                job.processing_status = "failed"
                db.session.commit()
                print(f"Error processing job {job.id}: {exc}")

        return len(jobs)


def process_all_jobs(batch_size=25):
    total_processed = 0

    while True:
        batch_count = process_jobs(limit=batch_size)
        if batch_count == 0:
            break
        total_processed += batch_count
        print(f"Batch complete: {batch_count} rows")

    print(f"Done. Total rows handled: {total_processed}")


if __name__ == "__main__":
    process_all_jobs(batch_size=25)
