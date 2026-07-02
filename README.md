# AI Resume Analyzer — Axorvian Internship Task 3

## Folder Structure
```
AI-Resume-Analyzer/
├── app.py               ← Main Flask app
├── resume_parser.py     ← PDF text + skills extractor
├── matcher.py           ← Skills matching & score
├── ai_suggestions.py    ← Gemini AI suggestions
├── requirements.txt     ← Python libraries
├── .env                 ← API Key (apna key daalo)
├── templates/
│   ├── index.html       ← Home page (upload form)
│   └── result.html      ← Results page
└── uploads/             ← Temporary PDF storage
```

## Installation Steps

```bash
# 1. Libraries install karo
pip install -r requirements.txt

# 2. spaCy model download karo
python -m spacy download en_core_web_sm

# 3. .env file mein apna Gemini API key daalo
# GEMINI_API_KEY=your_key_here

# 4. App run karo
python app.py

# 5. Browser mein kholo
# http://localhost:5000
```

## Gemini API Key
- https://aistudio.google.com pe jao
- "Get API Key" click karo
- .env file mein paste karo

## Technologies Used
- Python + Flask
- pdfplumber (PDF reading)
- spaCy (NLP / skills extraction)
- Google Gemini API (AI suggestions)
- HTML + CSS (Frontend)
