def calculate_final_score(similarity_score, matched_skills, missing_skills):

    total_required_skills = len(matched_skills) + len(missing_skills)

    if total_required_skills == 0:
        skill_score = 0
    else:
        skill_score = (
            len(matched_skills) / total_required_skills
        ) * 100

    final_score = (
        similarity_score * 0.40
        + skill_score * 0.60
    )

    return round(final_score, 2), round(skill_score, 2)