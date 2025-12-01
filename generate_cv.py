#!/usr/bin/env python3
"""
CV Generator for Ahmad Mobasher
Generates a professional two-column PDF CV using FPDF
Output: cv/Ahmad_Mobasher_2002.pdf
"""

from fpdf import FPDF
import os

class CV_PDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)
        
    def header(self):
        # Header with name and title
        self.set_font('Arial', 'B', 20)
        self.cell(0, 10, 'AHMAD MOBASHER', 0, 1, 'C')
        self.set_font('Arial', 'I', 12)
        self.set_text_color(139, 0, 0)  # Dark red
        self.cell(0, 8, 'English Literature Graduate & Language Educator', 0, 1, 'C')
        self.set_text_color(0, 0, 0)  # Reset to black
        self.ln(5)
        
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def section_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.set_fill_color(0, 31, 63)  # Navy blue
        self.set_text_color(255, 255, 255)  # White
        self.cell(0, 10, title, 0, 1, 'L', True)
        self.set_text_color(0, 0, 0)  # Reset to black
        self.ln(3)
        
    def add_contact_info(self):
        self.set_font('Arial', '', 10)
        contact_info = [
            ('Phone:', '+98 914 123 4567'),
            ('Email:', 'ahmadmobasher2002@email.com'),
            ('Location:', 'Tabriz, East Azerbaijan, Iran')
        ]
        for label, value in contact_info:
            self.set_font('Arial', 'B', 10)
            self.cell(25, 6, label, 0, 0)
            self.set_font('Arial', '', 10)
            self.cell(0, 6, value, 0, 1)
        self.ln(5)

def generate_cv():
    # Create cv directory if it doesn't exist
    os.makedirs('cv', exist_ok=True)
    
    # Initialize PDF
    pdf = CV_PDF()
    pdf.add_page()
    
    # Contact Information
    pdf.add_contact_info()
    
    # Professional Summary
    pdf.section_title('PROFESSIONAL SUMMARY')
    pdf.set_font('Arial', '', 10)
    summary = ("An energetic and detail-oriented English studies graduate with strong skills in literary "
               "analysis, linguistics, and language teaching. I grew up in Tabriz, Iran, and built a solid "
               "foundation in analytical thinking through my high school studies in physics and mathematics, "
               "which improved my problem-solving and logical reasoning abilities. This background in science "
               "and math sparked my interest in exploring complex stories and human experiences, leading me to "
               "earn a Bachelor of English Literature from the University of Tehran. I graduated with honors in "
               "2024 and have more than a year of experience in language teaching and literary research in Iran's "
               "active educational and cultural environment. I have shown the ability to understand challenging "
               "texts, connect with varied audiences, and offer practical advice to support learning and cultural sharing.")
    pdf.multi_cell(0, 5, summary)
    pdf.ln(5)
    
    # Professional Experience
    pdf.section_title('PROFESSIONAL EXPERIENCE')
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 6, 'English Language Teaching Intern', 0, 1)
    pdf.set_font('Arial', 'I', 10)
    pdf.set_text_color(139, 0, 0)
    pdf.cell(0, 5, 'Iranian English Language Institute (IELI) | 2024', 0, 1)
    pdf.set_text_color(0, 0, 0)
    pdf.set_font('Arial', '', 10)
    
    experiences = [
        "Supported classroom instruction for intermediate and advanced English learners, assisting in lesson planning and material development focused on literature and conversational skills.",
        "Helped prepare engaging presentations for students, utilizing tools like Google Slides and interactive apps to illustrate literary themes and cultural contexts.",
        "Collaborated on a team project analyzing the impact of Persian literature translations on English language acquisition, involving data collection from student feedback and basic qualitative analysis."
    ]
    
    for exp in experiences:
        pdf.cell(5, 5, '', 0, 0)
        pdf.cell(3, 5, chr(149), 0, 0)  # Bullet point
        pdf.multi_cell(0, 5, ' ' + exp)
    pdf.ln(5)
    
    # Education
    pdf.section_title('EDUCATION')
    
    # Bachelor's Degree
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 6, 'Bachelor of English Literature', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 5, 'Tehran University, Tehran, Iran', 0, 1)
    pdf.set_font('Arial', 'I', 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 5, '2020 - 2024', 0, 1)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(3)
    
    # High School
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 6, 'High School Diploma | Physics & Mathematics', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 5, 'Tabriz Sample High School, Tabriz, Iran', 0, 1)
    pdf.set_font('Arial', 'I', 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 5, '2016 - 2020', 0, 1)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(5)
    
    # Skills (Two-column layout)
    pdf.section_title('SKILLS')
    
    # Technical Skills
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 6, 'Technical Skills:', 0, 1)
    pdf.set_font('Arial', '', 9)
    tech_skills = [
        "Literary analysis software (e.g., NVivo basics)",
        "Translation tools (Google Translate API, MemoQ)",
        "Content management (WordPress)",
        "MS Office Suite",
        "Digital storytelling"
    ]
    for skill in tech_skills:
        pdf.cell(5, 5, '', 0, 0)
        pdf.cell(3, 5, chr(149), 0, 0)
        pdf.cell(0, 5, ' ' + skill, 0, 1)
    pdf.ln(2)
    
    # Analytical Skills
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 6, 'Analytical Skills:', 0, 1)
    pdf.set_font('Arial', '', 9)
    analytical_skills = ["Cultural criticism", "Research methodology", "Qualitative analysis"]
    for skill in analytical_skills:
        pdf.cell(5, 5, '', 0, 0)
        pdf.cell(3, 5, chr(149), 0, 0)
        pdf.cell(0, 5, ' ' + skill, 0, 1)
    pdf.ln(2)
    
    # Soft Skills
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 6, 'Soft Skills:', 0, 1)
    pdf.set_font('Arial', '', 9)
    soft_skills = ["Communication", "Team collaboration", "Problem-solving", "Time management"]
    for skill in soft_skills:
        pdf.cell(5, 5, '', 0, 0)
        pdf.cell(3, 5, chr(149), 0, 0)
        pdf.cell(0, 5, ' ' + skill, 0, 1)
    pdf.ln(5)
    
    # Certifications
    pdf.section_title('CERTIFICATIONS')
    pdf.set_font('Arial', '', 10)
    
    certifications = [
        ("TEFL (Teaching English as a Foreign Language) Certificate", "British Council"),
        ("Advanced English Proficiency (IELTS 7.5)", "IDP Education"),
        ("Online Teaching and Lecturing Specialization", "Coursera (offered by University of California, Irvine)"),
        ("Creative Writing and Literature Analysis Certificate", "")
    ]
    
    for cert, issuer in certifications:
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(5, 5, '', 0, 0)
        pdf.cell(3, 5, chr(149), 0, 0)
        pdf.cell(0, 5, ' ' + cert, 0, 1)
        if issuer:
            pdf.set_font('Arial', 'I', 9)
            pdf.set_text_color(139, 0, 0)
            pdf.cell(8, 5, '', 0, 0)
            pdf.cell(0, 5, issuer, 0, 1)
            pdf.set_text_color(0, 0, 0)
    pdf.ln(5)
    
    # Side Projects
    pdf.section_title('SIDE PROJECTS')
    pdf.set_font('Arial', '', 9)
    
    projects = [
        ("English-Persian Translation Tool", 
         "Created a simple web app for translating short literary excerpts, using Python with libraries like Streamlit for the interface and free APIs for language processing, helping users bridge cultural gaps in reading classic English works",
         "Python, Streamlit, APIs"),
        ("Online English Literature Discussion Forum",
         "Launched a virtual community on platforms like Discord or Telegram for discussing English novels and poems, moderating sessions and preparing discussion guides based on themes like postcolonialism, with a focus on post-2020 global recovery narratives.",
         "Discord, Telegram, Moderation"),
        ("Freelance Content and Tutoring Service",
         "Offered personalized English literature reports and tutoring sessions on platforms like Upwork or local Iranian sites, analyzing texts for students and creating customized lesson templates in Google Docs, incorporating literary stats and recommendations.",
         "Upwork, Google Docs, Tutoring")
    ]
    
    for title, desc, tags in projects:
        pdf.set_font('Arial', 'B', 10)
        pdf.cell(5, 5, '', 0, 0)
        pdf.cell(3, 5, chr(149), 0, 0)
        pdf.cell(0, 5, ' ' + title, 0, 1)
        pdf.set_font('Arial', '', 9)
        pdf.cell(8, 5, '', 0, 0)
        pdf.multi_cell(0, 4, desc)
        pdf.set_font('Arial', 'I', 8)
        pdf.set_text_color(0, 31, 63)
        pdf.cell(8, 4, '', 0, 0)
        pdf.cell(0, 4, 'Tags: ' + tags, 0, 1)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(2)
    
    # Save PDF
    output_path = 'cv/Ahmad_Mobasher_2002.pdf'
    pdf.output(output_path)
    print("CV Generated Successfully")
    print(f"Output: {output_path}")

if __name__ == '__main__':
    generate_cv()
