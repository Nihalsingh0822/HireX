from pathlib import Path
import sys
import time

CURRENT_DIR = Path(__file__).resolve().parent
ROOT_DIR = CURRENT_DIR.parent

if str(CURRENT_DIR) not in sys.path:
    sys.path.append(str(CURRENT_DIR))

if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from db_utils import fetch_pending_jobs, get_connection
from job_processor import process_job


def run_worker():

    conn = get_connection()

    while True:

        jobs = fetch_pending_jobs(conn)

        if not jobs:
            print("No pending jobs...")
            time.sleep(5)
            continue

        for job in jobs:
            job_id, raw_text = job
            process_job(conn, job_id, raw_text)

    conn.close()


if __name__ == "__main__":
    run_worker()
