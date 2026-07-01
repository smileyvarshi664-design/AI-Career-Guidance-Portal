def calculate_ats(skills):

    required_skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Git",
        "Docker",
        "HTML",
        "CSS",
        "JavaScript",
        "Power BI",
        "TensorFlow"
    ]

    found = 0
    missing = []

    for skill in required_skills:

        if skill in skills:
            found += 1
        else:
            missing.append(skill)

    score = int((found / len(required_skills)) * 100)

    return score, missing