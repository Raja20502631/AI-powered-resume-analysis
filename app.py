from flask import Flask, render_template, request, redirect, url_for, flash, send_file, session
import os
import PyPDF2
import docx
import re
from collections import Counter
import spacy
import threading
from fpdf import FPDF
import tempfile
import uuid
import time

# Add this to the existing imports at the top
from functools import wraps
from flask import after_this_request, request

# Import the company recommendations module
from data.companies import get_companies_for_score

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

# Create upload folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

# Initialize spaCy with error handling
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model...")
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

def extract_text(file_path):
    try:
        if file_path.endswith(".pdf"):
            with open(file_path, "rb") as file:
                reader = PyPDF2.PdfReader(file)
                text = ""
                for page in reader.pages:
                    try:
                        text += page.extract_text() + "\n"
                    except Exception as e:
                        text += f"[Error extracting page: {str(e)}]\n"
                if not text.strip():
                    flash("Warning: The PDF may be scanned or image-based. Text extraction may not be accurate.", "warning")
        elif file_path.endswith(".docx"):
            doc = docx.Document(file_path)
            text = "\n".join(para.text for para in doc.paragraphs)
        elif file_path.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8", errors="replace") as file:
                text = file.read()
        else:
            raise ValueError("Unsupported file format")
        return text
    except Exception as e:
        raise Exception(f"Error extracting text: {str(e)}")

def analyze_resume(text, job_desc, additional_keywords):
    # Default keywords if none provided
    default_keywords = ["Python", "Java", "SQL", "Machine Learning", "Data Analysis", "Teamwork", "Communication"]
    
    # Parse additional keywords
    if additional_keywords:
        user_keywords = [k.strip() for k in additional_keywords.split(",") if k.strip()]
    else:
        user_keywords = default_keywords
    
    # Extract keywords from job description if provided
    if job_desc:
        job_doc = nlp(job_desc)
        # Extract potential keywords from job description (nouns and proper nouns)
        job_keywords = [token.text for token in job_doc if token.pos_ in ["NOUN", "PROPN"]]
        # Add skills and technologies mentioned in job description
        for ent in job_doc.ents:
            if ent.label_ in ["ORG", "PRODUCT", "WORK_OF_ART"]:
                job_keywords.append(ent.text)
        # Combine keywords
        all_keywords = list(set(user_keywords + job_keywords))
    else:
        all_keywords = user_keywords
    
    # Create case-insensitive pattern for keyword matching
    text_lower = text.lower()
    keywords_pattern = r'\b(' + '|'.join(re.escape(kw.lower()) for kw in all_keywords) + r')\b'
    
    # Find keyword matches
    matches = re.findall(keywords_pattern, text_lower)
    keyword_count = Counter(matches)
    total_keywords = sum(keyword_count.values())
    
    # Calculate keyword score (max 40 points)
    keyword_score = min((total_keywords / max(len(all_keywords), 1)) * 40, 40)
    
    # Check for contact information (10 points)
    email_pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    phone_pattern = r'(\+\d{1,3}[\s-]?)?\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}'
    linkedin_pattern = r'linkedin\.com/in/[a-zA-Z0-9_-]+'
    
    has_email = bool(re.search(email_pattern, text))
    has_phone = bool(re.search(phone_pattern, text))
    has_linkedin = bool(re.search(linkedin_pattern, text))
    
    contact_info_score = min((has_email + has_phone + has_linkedin) * 3.33, 10)
    
    # Check for section headers (max 30 points)
    sections = ["experience", "education", "skills", "projects", "summary", "objective"]
    found_sections = [section for section in sections if re.search(rf"\b{section}\b", text_lower, re.IGNORECASE)]
    section_score = min(len(found_sections) * 5, 30)
    
    # Check resume length (10 points)
    word_count = len(text.split())
    if 300 <= word_count <= 600:
        length_score = 10
    elif 200 <= word_count < 300 or 600 < word_count <= 700:
        length_score = 5
    else:
        length_score = 0
    
    # Advanced NLP analysis (10 points)
    doc = nlp(text)
    entities = [ent.text for ent in doc.ents if ent.label_ in ["ORG", "DATE", "GPE", "PERSON"]]
    unique_entities = set(entities)
    nlp_score = min(len(unique_entities) * 0.5, 10)
    
    # Total score
    total_score = keyword_score + contact_info_score + section_score + length_score + nlp_score
    
    # Recommendations
    recommendations = []
    
    # Keyword recommendations
    if keyword_score < 30:
        missing_keywords = [kw for kw in all_keywords if kw.lower() not in text_lower]
        if missing_keywords:
            keywords_rec = f"Add these missing keywords: {', '.join(missing_keywords[:10])}"
            if len(missing_keywords) > 10:
                keywords_rec += f" and {len(missing_keywords) - 10} more"
            recommendations.append(keywords_rec)
    else:
        recommendations.append("Keyword usage is good!")
    
    # Contact info recommendations
    contact_recs = []
    if contact_info_score < 10:
        if not has_email:
            contact_recs.append("Add your email address")
        if not has_phone:
            contact_recs.append("Add your phone number")
        if not has_linkedin:
            contact_recs.append("Add your LinkedIn profile")
        if contact_recs:
            recommendations.append("Improve contact information: " + ", ".join(contact_recs))
    
    # Section recommendations
    if section_score < 30:
        missing_sections = [section for section in sections if section not in found_sections]
        if missing_sections:
            recommendations.append(f"Add these missing sections: {', '.join(missing_sections)}")
    
    # Length recommendations
    if length_score < 10:
        if word_count < 300:
            recommendations.append(f"Your resume is too short ({word_count} words). Aim for 300-600 words.")
        elif word_count > 600:
            recommendations.append(f"Your resume is too long ({word_count} words). Try to trim it to 300-600 words.")
    
    # Entity recommendations
    if nlp_score < 10:
        recommendations.append("Include more specific details like organization names, dates, and locations.")
    
    # Summary
    if total_score < 50:
        summary = "Significant improvements are needed."
    elif total_score < 75:
        summary = "Some improvements would help your resume stand out."
    else:
        summary = "Your resume is well-optimized for ATS systems!"
    
    # Create found_keywords dictionary for display
    found_keywords_dict = dict(keyword_count)
    
    # Get company recommendations based on score
    company_recommendations = get_companies_for_score(
        score=total_score, 
        found_keywords=found_keywords_dict
    )
    
    # Return results
    result = {
        "score": round(total_score, 1),
        "recommendations": recommendations,
        "summary": summary,
        "keyword_score": round(keyword_score, 1),
        "contact_score": round(contact_info_score, 1),
        "section_score": round(section_score, 1),
        "length_score": round(length_score, 1),
        "nlp_score": round(nlp_score, 1),
        "found_keywords": found_keywords_dict,
        "word_count": word_count,
        "found_sections": found_sections,
        "company_recommendations": company_recommendations
    }
    
    return result

def export_to_pdf(results, resume_text):
    # Create a temporary file
    temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.pdf')
    temp_file.close()
    
    pdf = FPDF()
    pdf.add_page()
    
    # Add header
    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, txt="ATS Resume Analysis Report", ln=True, align="C")
    pdf.ln(10)
    
    # Add score
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 10, txt=f"ATS Score: {results['score']}/100", ln=True, align="L")
    pdf.ln(5)
    
    # Add recommendations
    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 10, txt="Recommendations:\n\n" + "\n".join([f"- {rec}" for rec in results['recommendations']]))
    
    pdf.ln(5)
    pdf.multi_cell(0, 10, txt=f"Summary: {results['summary']}")
    
    # Add score breakdown
    pdf.ln(5)
    pdf.set_font("Arial", "B", 12)
    pdf.cell(200, 10, txt="Score Breakdown:", ln=True, align="L")
    pdf.set_font("Arial", "", 12)
    pdf.multi_cell(0, 10, txt=f"Keyword Score: {results['keyword_score']}/40\nContact Info Score: {results['contact_score']}/10\nSections Score: {results['section_score']}/30\nLength Score: {results['length_score']}/10\nDetail Score: {results['nlp_score']}/10")
    
    # Save PDF
    pdf.output(temp_file.name)
    
    return temp_file.name

@app.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    try:
        # Check if resume file was uploaded
        if 'resume' not in request.files:
            flash('No resume file uploaded', 'error')
            return redirect(url_for('index'))
            
        resume_file = request.files['resume']
        
        # If user submits empty form
        if resume_file.filename == '':
            flash('No resume file selected', 'error')
            return redirect(url_for('index'))
            
        # Save the uploaded resume with a unique filename
        file_ext = os.path.splitext(resume_file.filename)[1]
        if file_ext.lower() not in ['.pdf', '.docx', '.txt']:
            flash('Only PDF, DOCX, and TXT files are allowed', 'error')
            return redirect(url_for('index'))
            
        unique_filename = str(uuid.uuid4()) + file_ext
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        resume_file.save(file_path)
        
        # Get job description and keywords
        job_desc = request.form.get('job_description', '').strip()
        additional_keywords = request.form.get('keywords', '').strip()
        
        # Extract text from resume
        resume_text = extract_text(file_path)
        
        # Analyze resume
        results = analyze_resume(resume_text, job_desc, additional_keywords)
        
        # Store in session for export functionality
        session['results'] = results
        session['resume_text'] = resume_text
        session['filename'] = resume_file.filename
        
        # Remove the temporary file after processing
        try:
            os.remove(file_path)
        except:
            pass
            
        return render_template('results.html', 
                               results=results, 
                               resume_filename=resume_file.filename)
                               
    except Exception as e:
        flash(f'Error analyzing resume: {str(e)}', 'error')
        return redirect(url_for('index'))

@app.route('/export/<format>', methods=['GET'])
def export(format):
    try:
        if 'results' not in session:
            flash('No analysis results to export', 'error')
            return redirect(url_for('index'))
            
        results = session.get('results')
        resume_text = session.get('resume_text', '')
        original_filename = session.get('filename', 'resume')
        base_filename = os.path.splitext(original_filename)[0]
        
        if format == 'pdf':
            # Create PDF
            pdf_path = export_to_pdf(results, resume_text)
            
            # Send file to user
            return_data = send_file(pdf_path, 
                               as_attachment=True,
                               download_name=f"{base_filename}_ats_analysis.pdf",
                               mimetype='application/pdf')
                               
            # Schedule file deletion (can't delete immediately because it's being sent)
            @after_this_request
            def remove_file(response):
                try:
                    time.sleep(1)  # Short delay to ensure file is sent
                    os.remove(pdf_path)
                except Exception as e:
                    app.logger.error(f"Error removing temporary file: {e}")
                return response
                
            return return_data
                
        elif format == 'txt':
            # Create a temporary text file
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.txt')
            temp_file.close()
            
            with open(temp_file.name, 'w', encoding='utf-8') as f:
                f.write(f"ATS Resume Analysis Report\n\n")
                f.write(f"Resume: {original_filename}\n")
                f.write(f"ATS Score: {results['score']}/100\n\n")
                f.write("Recommendations:\n")
                for rec in results['recommendations']:
                    f.write(f"- {rec}\n")
                f.write(f"\nSummary: {results['summary']}\n\n")
                f.write("Score Breakdown:\n")
                f.write(f"Keyword Score: {results['keyword_score']}/40\n")
                f.write(f"Contact Info Score: {results['contact_score']}/10\n")
                f.write(f"Sections Score: {results['section_score']}/30\n")
                f.write(f"Length Score: {results['length_score']}/10\n")
                f.write(f"Detail Score: {results['nlp_score']}/10\n")
            
            return_data = send_file(temp_file.name,
                              as_attachment=True,
                              download_name=f"{base_filename}_ats_analysis.txt",
                              mimetype='text/plain')
            
            @after_this_request
            def remove_file(response):
                try:
                    time.sleep(1)
                    os.remove(temp_file.name)
                except:
                    pass
                return response
                
            return return_data
        else:
            flash('Invalid export format', 'error')
            return redirect(url_for('results'))
            
    except Exception as e:
        flash(f'Error exporting results: {str(e)}', 'error')
        return redirect(url_for('index'))

# Add these route handlers before the error handler
@app.route('/features', methods=['GET'])
def features():
    return render_template('features.html')

@app.route('/pricing', methods=['GET'])
def pricing():
    return render_template('pricing.html')

@app.route('/about', methods=['GET'])
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET'])
def contact():
    return render_template('contact.html')

# Decorator for cleanup after request
from functools import wraps
from flask import after_this_request

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
