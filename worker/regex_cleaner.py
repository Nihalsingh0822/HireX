import re

def regex_clean(text):
    if not text:
        return ""

    # Remove excessive whitespace
    text = re.sub(r'\n\s*\n+', '\n\n', text)

    # Remove common junk sections
    junk_patterns = [
        r"About\s+Us.*?(?=\n[A-Z])",
        r"About\s+the\s+Company.*?(?=\n[A-Z])",
        r"Equal\s+Opportunity.*?(?=\n[A-Z])",
        r"Benefits.*?(?=\n[A-Z])"
    ]

    for pattern in junk_patterns:
        text = re.sub(pattern, "", text, flags=re.DOTALL | re.IGNORECASE)

    # Remove first 500 characters (usually intro fluff)
    if len(text) > 1200:
        text = text[500:]

    return text.strip()