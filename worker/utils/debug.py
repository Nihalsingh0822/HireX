def print_job_debug(job_id, raw_text, html_cleaned, regex_cleaned, ai_data):
    print("\n============================")
    print("JOB ID:", job_id)
    print("\nRAW TEXT:\n", raw_text[:300])
    print("\nHTML CLEANED:\n", html_cleaned[:300])
    print("\nREGEX CLEANED:\n", regex_cleaned[:300])
    print("\nAI DATA:\n", ai_data)
    print("============================\n")
