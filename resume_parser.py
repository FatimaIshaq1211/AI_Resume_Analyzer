import pdfplumber
import re

# Common skills list - resume aur JD dono mein dhundhega
SKILLS_LIST = [
    # Programming Languages
    "python", "java", "javascript", "c++", "c#", "php", "ruby", "swift", "kotlin", "r",
    "typescript", "go", "rust", "scala", "matlab",
    # Web
    "html", "css", "react", "angular", "vue", "node.js", "nodejs", "django", "flask",
    "fastapi", "bootstrap", "jquery", "rest api", "graphql",
    # Data & AI
    "machine learning", "deep learning", "nlp", "data science", "tensorflow", "pytorch",
    "keras", "scikit-learn", "pandas", "numpy", "matplotlib", "seaborn", "opencv",
    "computer vision", "natural language processing",
    # Database
    "sql", "mysql", "postgresql", "mongodb", "sqlite", "redis", "oracle", "firebase",
    # Cloud & DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "git", "github", "linux", "jenkins",
    "ci/cd", "terraform",
    # Tools
    "excel", "power bi", "tableau", "jira", "figma", "postman", "vs code",
    # Soft Skills
    "communication", "teamwork", "leadership", "problem solving", "time management",
    "project management", "agile", "scrum"
]


def extract_text_from_pdf(pdf_path):
    """PDF file se poora text nikalta hai"""
    text = ""
    try:
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        return None, f"PDF read karne mein error: {str(e)}"
    
    if not text.strip():
        return None, "PDF mein koi text nahi mila. Scanned image PDF ho sakti hai."
    
    return text.strip(), None


def extract_skills(text):
    """Text se skills dhundh ke list return karta hai"""
    text_lower = text.lower()
    found_skills = []
    
    for skill in SKILLS_LIST:
        # Exact word match karo (partial match avoid karne ke liye)
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text_lower):
            found_skills.append(skill.title())  # Title case mein return karo
    
    return list(set(found_skills))  # Duplicates remove karo


def extract_name(text):
    """Resume se naam dhundne ki koshish"""
    lines = text.strip().split('\n')
    for line in lines[:5]:  # Pehli 5 lines mein naam hota hai generally
        line = line.strip()
        if line and len(line) > 2 and len(line) < 50:
            # Check karo ke line mein sirf alphabets aur spaces hon
            if re.match(r'^[A-Za-z\s]+$', line):
                return line
    return "Resume Owner"


def extract_email(text):
    """Email nikalna"""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(pattern, text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    """Phone number nikalna"""
    pattern = r'(\+?\d[\d\s\-().]{8,}\d)'
    match = re.search(pattern, text)
    return match.group(0).strip() if match else "Not Found"


def parse_resume(pdf_path):
    """
    Main function - PDF se sab kuch nikalta hai
    Returns: dictionary with all extracted info
    """
    text, error = extract_text_from_pdf(pdf_path)
    
    if error:
        return {"error": error}
    
    result = {
        "raw_text": text,
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "word_count": len(text.split()),
        "char_count": len(text)
    }
    
    return result
