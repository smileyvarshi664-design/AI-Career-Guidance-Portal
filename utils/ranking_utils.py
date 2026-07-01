from utils.resume_parser import (
    extract_text,
    extract_name,
    extract_skills,
    extract_section
)

from utils.ats import calculate_ats


def rank_resume(file_path):

    text = extract_text(file_path)

    name = extract_name(text)

    skills = extract_skills(text)

    education = extract_section(
        text,
        ["Education", "Academic"]
    )

    projects = extract_section(
        text,
        ["Projects", "Project"]
    )

    certifications = extract_section(
        text,
        ["Certification", "Certifications"]
    )

    ats_score, missing = calculate_ats(skills)

    strength = 0

    if education != "Not Found":
        strength += 20

    if projects != "Not Found":
        strength += 20

    if certifications != "Not Found":
        strength += 20

    if len(skills) >= 5:
        strength += 20

    if ats_score >= 80:
        strength += 20

    total = (ats_score + strength) / 2

    return {
        "Name": name,
        "ATS": ats_score,
        "Strength": strength,
        "Total": round(total, 2)
    }