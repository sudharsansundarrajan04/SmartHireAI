
def calculate_match(candidate_skills, required_skills):

    candidate = {
        skill.lower() for skill in candidate_skills
    }

    required = {
        skill.lower() for skill in required_skills
    }

    matched = candidate.intersection(required)
    missing = required.difference(candidate)

    if not required:
        score = 0
    else:
        score = (len(matched) / len(required)) * 100

    return {
        "matching_score": round(score, 2),
        "matched_skills": sorted(matched),
        "missing_skills": sorted(missing)
    }


# Sample candidate skills
candidate_skills = [
    "Python",
    "Java",
    "MySQL",
    "OCR",
    "Machine Learning"
]

# Python Developer job requirements
required_skills = [
    "Python",
    "Flask",
    "SQL",
    "REST API",
    "Git"
]

result = calculate_match(
    candidate_skills,
    required_skills
)

print(result)
