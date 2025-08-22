import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from customtkinter import CTk, CTkButton, CTkLabel, CTkTextbox, CTkEntry, CTkFrame, CTkScrollableFrame, set_appearance_mode, set_default_color_theme
import PyPDF2
import docx
import re
from collections import Counter
import spacy
import os
import threading
from fpdf import FPDF

# Set appearance mode and color theme
set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"

# Initialize spaCy with error handling
try:
    nlp = spacy.load("en_core_web_sm")
except OSError:
    print("Downloading spaCy model...")
    os.system("python -m spacy download en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")

# CustomTkinter App
class ATSAnalyzerApp(CTk):
    def __init__(self):
        super().__init__()
        self.title("ATS Resume Analyzer")
        self.geometry("800x650")
        self.minsize(700, 600)
        
        # Main frame
        self.main_frame = CTkFrame(self)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Header
        self.header_label = CTkLabel(self.main_frame, text="ATS Resume Analyzer", font=("Arial", 20, "bold"))
        self.header_label.pack(pady=10)
        
        # Input frame (left side)
        self.input_frame = CTkFrame(self.main_frame)
        self.input_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Resume upload section
        self.resume_frame = CTkFrame(self.input_frame)
        self.resume_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.resume_label = CTkLabel(self.resume_frame, text="Resume:")
        self.resume_label.pack(side=tk.LEFT, padx=5)
        
        self.resume_path = CTkEntry(self.resume_frame, width=300)
        self.resume_path.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
        
        self.upload_button = CTkButton(self.resume_frame, text="Upload Resume", command=self.upload_resume)
        self.upload_button.pack(side=tk.RIGHT, padx=5)
        
        # Job Description section
        self.job_desc_frame = CTkFrame(self.input_frame)
        self.job_desc_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.job_desc_label = CTkLabel(self.job_desc_frame, text="Job Description:")
        self.job_desc_label.pack(anchor=tk.W, padx=5, pady=2)
        
        self.job_desc_text = CTkTextbox(self.job_desc_frame, height=150)
        self.job_desc_text.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Keywords section
        self.keywords_frame = CTkFrame(self.input_frame)
        self.keywords_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.keywords_label = CTkLabel(self.keywords_frame, text="Additional Keywords (comma separated):")
        self.keywords_label.pack(anchor=tk.W, padx=5, pady=2)
        
        self.keywords_entry = CTkEntry(self.keywords_frame)
        self.keywords_entry.pack(fill=tk.X, padx=5, pady=5)
        self.keywords_entry.insert(0, "Python, Java, SQL, Machine Learning, Data Analysis, Teamwork, Communication")
        
        # Analyze button
        self.analyze_button = CTkButton(self.input_frame, text="Analyze Resume", command=self.start_analysis)
        self.analyze_button.pack(pady=10)
        
        # Results frame
        self.results_frame = CTkFrame(self.main_frame)
        self.results_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Result Display
        self.result_label = CTkLabel(self.results_frame, text="ATS Score: N/A")
        self.result_label.pack(pady=10)
        
        self.recommendation_label = CTkLabel(self.results_frame, text="Recommendations:")
        self.recommendation_label.pack(anchor=tk.W, padx=10, pady=2)
        
        self.recommendation_textbox = CTkTextbox(self.results_frame, width=600, height=200)
        self.recommendation_textbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Export Button
        self.export_button = CTkButton(self.results_frame, text="Export Results", command=self.export_results, state=tk.DISABLED)
        self.export_button.pack(pady=10)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = CTkLabel(self, textvariable=self.status_var, height=25)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Store results for export
        self.results = {"score": 0, "recommendations": ""}
        self.resume_text = ""

    def upload_resume(self):
        file_path = filedialog.askopenfilename(filetypes=[("Resume Files", "*.pdf *.docx *.txt")])
        if file_path:
            self.resume_path.delete(0, tk.END)
            self.resume_path.insert(0, file_path)
            self.status_var.set(f"Selected: {os.path.basename(file_path)}")

    def start_analysis(self):
        # Get file path
        file_path = self.resume_path.get().strip()
        if not file_path:
            messagebox.showerror("Error", "Please upload a resume file first.")
            return
        
        if not os.path.exists(file_path):
            messagebox.showerror("Error", "File does not exist.")
            return
        
        # Disable buttons during processing
        self.analyze_button.configure(state=tk.DISABLED)
        self.upload_button.configure(state=tk.DISABLED)
        self.status_var.set("Analyzing resume...")
        
        # Start processing thread
        threading.Thread(target=self._process_resume, args=(file_path,), daemon=True).start()

    def _process_resume(self, file_path):
        try:
            # Extract text from resume
            self.resume_text = self.extract_text(file_path)
            
            # Get job description and additional keywords
            job_desc = self.job_desc_text.get("1.0", tk.END).strip()
            additional_keywords = self.keywords_entry.get().strip()
            
            # Analyze resume
            score, recommendations = self.analyze_resume(self.resume_text, job_desc, additional_keywords)
            
            # Update UI with results
            self.update_results(score, recommendations)
        except Exception as e:
            self.status_var.set(f"Error: {str(e)}")
            messagebox.showerror("Error", f"Failed to process the resume: {str(e)}")
        finally:
            # Re-enable buttons
            self.analyze_button.configure(state=tk.NORMAL)
            self.upload_button.configure(state=tk.NORMAL)

    def update_results(self):
        self.after(0, lambda: self.result_label.configure(text=f"ATS Score: {self.results['score']}/100"))
        self.after(0, lambda: self.recommendation_textbox.delete("1.0", tk.END))
        self.after(0, lambda: self.recommendation_textbox.insert(tk.END, self.results["recommendations"]))
        self.after(0, lambda: self.export_button.configure(state=tk.NORMAL))
        self.after(0, lambda: self.status_var.set("Analysis complete!"))

    def extract_text(self, file_path):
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
                        messagebox.showwarning("Warning", "The PDF may be scanned or image-based. Text extraction may not be accurate.")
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

    def analyze_resume(self, text, job_desc, additional_keywords):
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
        if 300 <= word_count <= 600:  # Changed from 700 to 600
            length_score = 10
        elif 200 <= word_count < 300 or 600 < word_count <= 700:  # Changed upper bounds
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
        recommendations = "Recommendations:\n\n"
        
        # Keyword recommendations
        if keyword_score < 30:
            missing_keywords = [kw for kw in all_keywords if kw.lower() not in text_lower]
            if missing_keywords:
                recommendations += f"1. Add these missing keywords: {', '.join(missing_keywords[:10])}"
                if len(missing_keywords) > 10:
                    recommendations += f" and {len(missing_keywords) - 10} more"
                recommendations += "\n\n"
        else:
            recommendations += "1. Keyword usage is good!\n\n"
        
        # Contact info recommendations
        if contact_info_score < 10:
            recommendations += "2. Improve contact information:\n"
            if not has_email:
                recommendations += "   - Add your email address\n"
            if not has_phone:
                recommendations += "   - Add your phone number\n"
            if not has_linkedin:
                recommendations += "   - Add your LinkedIn profile\n"
            recommendations += "\n"
        
        # Section recommendations
        if section_score < 30:
            missing_sections = [section for section in sections if section not in found_sections]
            if missing_sections:
                recommendations += f"3. Add these missing sections: {', '.join(missing_sections)}\n\n"
        
        # Length recommendations
        if length_score < 10:
            if word_count < 300:
                recommendations += f"4. Your resume is too short ({word_count} words). Aim for 300-600 words.\n\n"  # Changed from 700 to 600
            elif word_count > 600:  # Changed from 700 to 600
                recommendations += f"4. Your resume is too long ({word_count} words). Try to trim it to 300-600 words.\n\n"  # Changed from 700 to 600
        
        # Entity recommendations
        if nlp_score < 10:
            recommendations += "5. Include more specific details like organization names, dates, and locations.\n\n"
        
        # Final recommendations
        recommendations += f"Summary: Your resume scores {round(total_score, 1)}/100. "
        if total_score < 50:
            recommendations += "Significant improvements are needed."
        elif total_score < 75:
            recommendations += "Some improvements would help your resume stand out."
        else:
            recommendations += "Your resume is well-optimized for ATS systems!"
        
        # Store results
        self.results = {"score": round(total_score, 1), "recommendations": recommendations}
        return round(total_score, 1), recommendations

    def update_results(self, score, recommendations):
        self.after(0, lambda: self.result_label.configure(text=f"ATS Score: {score}/100"))
        self.after(0, lambda: self.recommendation_textbox.delete("1.0", tk.END))
        self.after(0, lambda: self.recommendation_textbox.insert(tk.END, recommendations))
        self.after(0, lambda: self.export_button.configure(state=tk.NORMAL))
        self.after(0, lambda: self.status_var.set("Analysis complete!"))

    def export_results(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF Files", "*.pdf"), ("Text Files", "*.txt")])
        if not file_path:
            return
            
        try:
            if file_path.endswith(".pdf"):
                self.export_to_pdf(file_path)
            elif file_path.endswith(".txt"):
                self.export_to_txt(file_path)
            messagebox.showinfo("Export Successful", f"Results exported to {file_path}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to export: {str(e)}")

    def export_to_pdf(self, file_path):
        pdf = FPDF()
        pdf.add_page()
        
        # Add header
        pdf.set_font("Arial", "B", 16)
        pdf.cell(200, 10, txt="ATS Resume Analysis Report", ln=True, align="C")
        pdf.ln(10)
        
        # Add score
        pdf.set_font("Arial", "B", 12)
        pdf.cell(200, 10, txt=f"ATS Score: {self.results['score']}/100", ln=True, align="L")
        pdf.ln(5)
        
        # Add recommendations
        pdf.set_font("Arial", "", 12)
        pdf.multi_cell(0, 10, txt=self.results["recommendations"])
        
        # Save PDF
        pdf.output(file_path)

    def export_to_txt(self, file_path):
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(f"ATS Resume Analysis Report\n\n")
            file.write(f"ATS Score: {self.results['score']}/100\n\n")
            file.write(self.results["recommendations"])


# Run the app
if __name__ == "__main__":
    try:
        app = ATSAnalyzerApp()
        app.mainloop()
    except Exception as e:
        messagebox.showerror("Application Error", f"An error occurred: {str(e)}")