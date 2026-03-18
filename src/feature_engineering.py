import re

SKILL_KEYWORDS = [
    "power bi", "sql", "python", "spark", "aws",
    "azure", "tableau", "excel", "dax",
    "ssis", "ssrs", "etl", "data modeling",
    "airflow", "pandas"
]

def extract_skills(text):
    text_lower = text.lower()
    found_skills = []

    for skill in SKILL_KEYWORDS:
        if skill in text_lower:
            found_skills.append(skill)

    return list(set(found_skills))


def extract_experience(text):
    text_lower = text.lower()

    # Match patterns like: 5 years, 7+ years, 3 years of experience
    matches = re.findall(r'(\d+)\+?\s+years?', text_lower)

    if matches:
        # Convert to integers and take maximum value
        years = [int(m) for m in matches]
        return max(years)

    return 0
