import streamlit as st
import re

st.set_page_config(page_title="Cover Letter Generator", layout="centered")

# --- Sidebar Selector ---
st.sidebar.title("Pilih Pengguna")
user = st.sidebar.radio("", ["Yandi", "Ilham"])

# ============================================================
# YANDI
# ============================================================
if user == "Yandi":
    st.title("Aplikasi Generate Cover Letter menggunakan AI")
    st.write("Masukkan informasi berikut untuk menghasilkan cover letter yang sesuai dengan kebutuhan Anda:")

    position = st.text_input("Posisi yang dilamar")
    company = st.text_input("Nama perusahaan")
    deskripsi = st.text_area("Deskripsi pekerjaan")

    def extract_keywords_yandi(text):
        text = text.lower()
        keywords = []
        tools = ["python", "sql", "excel", "tableau", "power bi", "spark"]
        skills = ["analysis", "visualization", "machine learning", "reporting", "dashboard"]
        soft = ["communication", "teamwork", "problem solving", "adaptability", "fast-paced"]
        for word in tools + skills + soft:
            if word in text:
                keywords.append(word)
        return list(set(keywords))

    keywords = extract_keywords_yandi(deskripsi)

    resume = """
Key Skills:
- Python (pandas, scikit-learn), SQL (PostgreSQL, MySQL, BigQuery)
- Data Analysis: classification, regression, clustering, time-series
- Data Visualization: Power BI, Tableau, Google Data Studio
- Machine Learning & Statistical Analysis
- Data Cleaning, EDA, and Feature Engineering

Relevant Experience:
- Technical Operations at PT. Putra Mulia Telecommunication:
  Monitored network performance, analyzed downtime data, and created reports for stakeholders.
- English Tutor at Yayasan Cipta Mandiri:
  Developed communication, teaching, and structured problem-solving skills.

Projects:
- Built end-to-end data analysis portfolio (classification, clustering, A/B testing, RFM, time-series)
- Developed SQL datasets and analytical case studies for educational content
- Created structured data analytics learning materials and content (TikTok & GitHub)

Key Strengths:
- Strong analytical and problem-solving mindset
- Ability to translate data into actionable insights
- Fast learner with high curiosity in data-driven decision making
"""

    prompt = f"""
You are a professional HR writer.
Task:
Write a compelling cover letter (250–300 words).

Context:
- Position: {position}
- Company: {company}
- Job Description: {deskripsi}

Candidate Background:
{resume}

Job Keywords:
{", ".join(keywords)}

Writing Style:
Use a confident yet professional tone, balancing assertiveness with clarity.

Instructions:
- Incorporate these keywords naturally into the cover letter
- Align candidate experience with these requirements
- Match the candidate's skills explicitly with the job requirements.
- Provide a specific and plausible reason for interest based on the company's industry and role
- Use professional tone
- Avoid generic phrases and clichés (e.g., "I am excited to apply", "I am writing this letter")
- Use varied sentence structures
- Start directly with a strong opening sentence without greetings like "Dear Hiring Manager"
- Write in 3–4 paragraphs
- Ensure smooth transitions between paragraphs
- Do not use bullet points
- Include specific connections between the candidate's experience and the job requirements
- Avoid repeating the same idea
- Make the writing sound natural and not robotic
- Highlight one unique strength that differentiates the candidate from others
- Quantify impact where possible (e.g., improvements, results, outcomes)
- End with a strong and confident closing statement that reinforces value
- Avoid overly complex or exaggerated language; keep it clear and credible
- Prioritize the most relevant skills and experiences based on the job description
- Ensure each paragraph has a clear purpose (introduction, alignment, value, closing)

Output:
- Output only the cover letter
- Do not include explanations or labels
- Use subtle variation in sentence length (mix short and long sentences)
"""

    st.subheader("Generated Cover Letter:")
    if st.button("Generate Cover Letter"):
        st.code(prompt, language="text")


# ============================================================
# ILHAM
# ============================================================
elif user == "Ilham":
    st.title("Aplikasi Generate Cover Letter menggunakan AI")
    st.write("Masukkan informasi berikut untuk menghasilkan cover letter yang sesuai dengan kebutuhan Anda:")

    position = st.text_input("Posisi yang dilamar")
    company = st.text_input("Nama perusahaan")
    deskripsi = st.text_area("Deskripsi pekerjaan")

    def extract_keywords_ilham(text):
        text = text.lower()
        keywords = []
        operations = ["store operations", "qsc", "inventory", "stock", "pos", "cash handling", "scheduling"]
        leadership = ["team leader", "leadership", "training", "coaching", "supervising", "delegation"]
        sales = ["sales", "revenue", "upselling", "target", "performance", "reporting"]
        service = ["customer service", "customer experience", "complaint", "issue resolution"]
        retail = ["merchandising", "procurement", "supplier", "product placement", "stock rotation"]
        marketing = ["marketing", "promotion", "digital marketing", "local marketing", "engagement"]
        soft = ["communication", "teamwork", "problem solving", "adaptability", "fast-paced"]
        for word in operations + leadership + sales + service + retail + marketing + soft:
            if word in text:
                keywords.append(word)
        return list(set(keywords))

    keywords = extract_keywords_ilham(deskripsi)

    resume = """
Key Skills:
- Store Operations & QSC Compliance (Quality, Service, Cleanliness)
- Inventory Control & Stock Reconciliation (system vs. physical count)
- POS System Operation & Cash Handling
- Team Leadership & On-the-Job Training (teams of 8–12 staff)
- Sales Monitoring & Revenue Growth Strategies
- Shift Scheduling & Workforce Efficiency
- Merchandising & Visual Product Placement
- Customer Service & Issue Resolution
- Performance Tracking & Sales Reporting
- Local Marketing & Promotional Execution
- Basic Digital Marketing & Customer Engagement

Relevant Experience:
- Team Leader at Burger King (2017–2022):
  Supervised daily operations serving 200+ customers per shift. Led and trained a team of
  8–12 staff, managed inventory, assisted in shift scheduling, and consistently contributed
  to achieving and exceeding monthly sales and operational targets.

- Small Business Owner – Grocery Shop (2022–Present):
  Managed full retail operations including procurement, pricing, inventory, and supplier
  coordination. Implemented financial tracking and budgeting; adapted product offerings
  based on customer demand and market trends.

Education:
- Management Informatics, Universitas Bina Sarana Informatika (2016)

Key Strengths:
- Proven ability to lead teams and maintain high service standards in high-volume environments
- Strong operational mindset with hands-on experience in both corporate and self-run businesses
- Customer-focused with a track record of building loyalty and resolving issues effectively
- Entrepreneurial experience demonstrating initiative, financial awareness, and adaptability
"""

    prompt = f"""
You are a professional HR writer.

Task:
Write a compelling cover letter (250–300 words).

Context:
- Position: {position}
- Company: {company}
- Job Description: {deskripsi}

Candidate Background:
{resume}

Job Keywords:
{", ".join(keywords) if keywords else "No specific keywords detected"}

Writing Style:
Use a confident yet professional tone, balancing assertiveness with clarity.

Instructions:
- Incorporate these keywords naturally into the cover letter
- Align candidate experience with the job requirements
- Match the candidate's skills explicitly with the job requirements
- Provide a specific and plausible reason for interest based on the company's industry and role
- Use professional tone
- Avoid generic phrases and clichés (e.g., "I am excited to apply", "I am writing this letter")
- Use varied sentence structures
- Start directly with a strong opening sentence without greetings like "Dear Hiring Manager"
- Write in 3–4 paragraphs
- Ensure smooth transitions between paragraphs
- Do not use bullet points
- Include specific connections between the candidate's experience and the job requirements
- Avoid repeating the same idea
- Make the writing sound natural and not robotic
- Highlight one unique strength that differentiates the candidate from others
- Quantify impact where possible (e.g., improvements, results, outcomes)
- End with a strong and confident closing statement that reinforces value
- Avoid overly complex or exaggerated language; keep it clear and credible
- Prioritize the most relevant skills and experiences based on the job description
- Ensure each paragraph has a clear purpose (introduction, alignment, value, closing)

Output:
- Output only the cover letter
- Do not include explanations or labels
- Use subtle variation in sentence length (mix short and long sentences)
- Write in English
"""

    st.subheader("Generated Cover Letter:")
    if st.button("Generate Cover Letter"):
        st.code(prompt, language="text")
