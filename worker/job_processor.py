from ai.prompt import extract_ai
from html_cleaner import clean_html
from regex_cleaner import regex_clean

from db_utils import mark_processing, update_processed_job
from utils.debug import print_job_debug


def process_job(conn, job_id, raw_text):
    mark_processing(conn, job_id)

    html_cleaned = clean_html(raw_text)
    regex_cleaned = regex_clean(html_cleaned)
    ai_data = extract_ai(regex_cleaned)

    print_job_debug(job_id, raw_text, html_cleaned, regex_cleaned, ai_data)
    update_processed_job(conn, job_id, regex_cleaned, ai_data)
