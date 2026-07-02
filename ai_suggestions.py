import google.generativeai as genai
import os


def get_ai_suggestions(resume_text, jd_text, matched_skills, missing_skills, score):
    """
    Gemini API se resume improvement suggestions leta hai
    """
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        return get_basic_suggestions(missing_skills, score)
    
    try:
        genai.configure(api_key=api_key)
        
        # Try multiple model names
        models_to_try = [
            "gemini-1.5-flash",
            "gemini-pro", 
            "gemini-1.5-pro"
        ]
        
        response_text = None
        last_error = None
        
        for model_name in models_to_try:
            try:
                model = genai.GenerativeModel(model_name)
                
                prompt = f"""
You are an expert resume reviewer and career coach.

JOB DESCRIPTION:
{jd_text[:1500]}

RESUME TEXT:
{resume_text[:1500]}

MATCH SCORE: {score}%
MATCHED SKILLS: {', '.join(matched_skills) if matched_skills else 'None'}
MISSING SKILLS: {', '.join(missing_skills) if missing_skills else 'None'}

Please provide:
1. 3 specific strengths of this resume
2. 3 specific areas to improve
3. 3 actionable steps to increase the match score
4. A brief overall assessment (2-3 sentences)

Keep response concise and practical. Use simple English.
Format with clear headings.
"""
                
                response = model.generate_content(prompt)
                if response and response.text:
                    response_text = response.text
                    break
                    
            except Exception as e:
                last_error = e
                continue
        
        if response_text:
            return response_text
        else:
            # All models failed
            return get_basic_suggestions(missing_skills, score)
        
    except Exception as e:
        # Final fallback - no error shown to user
        return get_basic_suggestions(missing_skills, score)


def get_basic_suggestions(missing_skills, score):
    """
    Bina API ke basic suggestions — fallback option
    """
    suggestions = []
    
    if score < 40:
        suggestions.append("❗ Resume significantly update karna hoga. Bahut zyada skills missing hain.")
    elif score < 60:
        suggestions.append("⚠️ Resume mein kuch important skills add karo.")
    else:
        suggestions.append("✅ Resume decent hai! Thodi aur improvement se perfect ho jayega.")
    
    if missing_skills:
        top_missing = missing_skills[:5]
        suggestions.append(f"📌 Yeh skills seekho aur resume mein add karo: {', '.join(top_missing)}")
    
    suggestions.append("📝 Resume mein quantifiable achievements add karo (e.g., '30% performance improve ki')")
    suggestions.append("🎯 Resume ko job description ke keywords se match karo.")
    suggestions.append("📄 Resume 1-2 pages mein rakho, clear formatting ke sath.")
    
    return "\n\n".join(suggestions)
