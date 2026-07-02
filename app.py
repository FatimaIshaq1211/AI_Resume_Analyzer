from flask import Flask, render_template, request, redirect, url_for, flash
import os
from werkzeug.utils import secure_filename
from resume_parser import parse_resume
from matcher import match_skills, get_score_label
from ai_suggestions import get_ai_suggestions
from dotenv import load_dotenv

# .env file se API key load karo
load_dotenv()

app = Flask(__name__)
app.secret_key = "axorvian_resume_analyzer_2026"

# Upload folder setting
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {"pdf"}

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Uploads folder banao agar exist nahi karta
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


def allowed_file(filename):
    """Check karo ke file PDF hai ya nahi"""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/", methods=["GET"])
def index():
    """Home page - upload form"""
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    """Resume analyze karo aur result dikhao"""
    
    # --- Validation ---
    if "resume" not in request.files:
        flash("Resume file select karo!", "error")
        return redirect(url_for("index"))
    
    file = request.files["resume"]
    jd_text = request.form.get("job_description", "").strip()
    
    if file.filename == "":
        flash("Koi file select nahi ki!", "error")
        return redirect(url_for("index"))
    
    if not allowed_file(file.filename):
        flash("Sirf PDF files allowed hain!", "error")
        return redirect(url_for("index"))
    
    if not jd_text:
        flash("Job Description likhna zaroori hai!", "error")
        return redirect(url_for("index"))
    
    if len(jd_text) < 50:
        flash("Job Description bahut chhoti hai. Thodi detail likho.", "error")
        return redirect(url_for("index"))
    
    # --- File Save karo ---
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)
    
    # --- Resume Parse karo ---
    resume_data = parse_resume(filepath)
    
    if "error" in resume_data:
        flash(resume_data["error"], "error")
        os.remove(filepath)  # Failed file delete karo
        return redirect(url_for("index"))
    
    # --- Skills Match karo ---
    match_data = match_skills(resume_data["skills"], jd_text)
    
    # --- Score Label ---
    score_label, score_color = get_score_label(match_data["match_score"])
    
    # --- AI Suggestions ---
    suggestions = get_ai_suggestions(
        resume_text=resume_data["raw_text"],
        jd_text=jd_text,
        matched_skills=match_data["matched_skills"],
        missing_skills=match_data["missing_skills"],
        score=match_data["match_score"]
    )
    
    # --- File cleanup (optional) ---
    os.remove(filepath)
    
    # --- Result page pe bhejo ---
    return render_template(
        "result.html",
        name=resume_data["name"],
        email=resume_data["email"],
        phone=resume_data["phone"],
        resume_skills=resume_data["skills"],
        match_score=match_data["match_score"],
        score_label=score_label,
        score_color=score_color,
        matched_skills=match_data["matched_skills"],
        missing_skills=match_data["missing_skills"],
        jd_skills=match_data["jd_skills"],
        suggestions=suggestions,
        total_jd_skills=match_data["total_jd_skills"],
        total_matched=match_data["total_matched"]
    )


if __name__ == "__main__":
    app.run(debug=True)
