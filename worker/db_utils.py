import json

import psycopg2


def get_connection():
    return psycopg2.connect(
        dbname="jobdb",
        user="postgres",
        password="Hania@2208",
        host="localhost",
        port="5432"
    )


def fetch_pending_jobs(conn, limit=20):
    with conn.cursor() as cur:
        cur.execute("""
            SELECT id, description_raw
            FROM rawjob
            WHERE processing_status = 'pending'
            ORDER BY id ASC
            LIMIT %s
        """, (limit,))
        return cur.fetchall()


def mark_processing(conn, job_id):
    with conn.cursor() as cur:
        cur.execute("""
            UPDATE rawjob
            SET processing_status = 'processing'
            WHERE id = %s
        """, (job_id,))
    conn.commit()


def update_processed_job(conn, job_id, clean_text, ai_data):
    skills = ai_data.get("skills", [])
    if isinstance(skills, list):
        skills = json.dumps(skills)

    with conn.cursor() as cur:
        cur.execute("""
            UPDATE rawjob
            SET description_clean = %s,
                skills = %s,
                experience = %s,
                employment_type = %s,
                salary = %s,
                processing_status = 'processed'
            WHERE id = %s
        """, (
            clean_text,
            skills,
            ai_data.get("experience", ""),
            ai_data.get("employment_type", ""),
            ai_data.get("salary", ""),
            job_id,
        ))
    conn.commit()
