from resume_parser import extract_skills


def match_skills(resume_skills, jd_text):
    """
    Resume skills aur JD ko compare karta hai
    Returns: matched, missing skills aur score
    """
    # JD se bhi skills nikalo
    jd_skills = extract_skills(jd_text)
    
    # Resume skills ko lowercase mein convert karo comparison ke liye
    resume_skills_lower = [s.lower() for s in resume_skills]
    
    matched = []
    missing = []
    
    for skill in jd_skills:
        if skill.lower() in resume_skills_lower:
            matched.append(skill)
        else:
            missing.append(skill)
    
    # Score calculate karo
    if len(jd_skills) == 0:
        score = 0
    else:
        score = round((len(matched) / len(jd_skills)) * 100, 1)
    
    return {
        "jd_skills": jd_skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "match_score": score,
        "total_jd_skills": len(jd_skills),
        "total_matched": len(matched)
    }


def get_score_label(score):
    """Score ke hisaab se label aur color return karta hai"""
    if score >= 80:
        return "Excellent Match! 🌟", "#22c55e"  # Green
    elif score >= 60:
        return "Good Match 👍", "#f59e0b"         # Yellow
    elif score >= 40:
        return "Average Match ⚠️", "#f97316"      # Orange
    else:
        return "Low Match ❌", "#ef4444"           # Red
