import streamlit as st
import PyPDF2
import google.generativeai as genai

# ---------------------------
# SET PAGE
# ---------------------------
st.set_page_config(page_title="AI Resume Screener", page_icon="📄")
st.title("📄 AI Resume Screener")
st.write("Upload your resume and paste the job description to get an AI-based match analysis.")

# ---------------------------
# GEMINI API KEY INPUT
# ---------------------------
api_key = st.text_input("Enter your Gemini API Key", type="password")

if api_key:
    genai.configure(api_key=api_key)

# ---------------------------
# FUNCTION TO READ PDF TEXT
# ---------------------------
def extract_text_from_pdf(uploaded_file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(uploaded_file)
    for page in pdf_reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted
    return text

# ---------------------------
# FILE UPLOAD + JOB DESCRIPTION
# ---------------------------
uploaded_resume = st.file_uploader("Upload Resume (PDF only)", type=["pdf"])
job_description = st.text_area("Paste Job Description Here")

# ---------------------------
# ANALYZE BUTTON
# ---------------------------
if st.button("Analyze Resume"):
    if not api_key:
        st.error("Please enter your Gemini API Key.")
    elif not uploaded_resume:
        st.error("Please upload a resume PDF.")
    elif not job_description.strip():
        st.error("Please paste the job description.")
    else:
        with st.spinner("Reading resume..."):
            resume_text = extract_text_from_pdf(uploaded_resume)

        prompt = f"""
        You are an expert ATS Resume Screener and HR recruiter.

        Compare the following resume with the job description.

        Give output in this exact format:

        1. Match Score (out of 100)
        2. Missing Skills
        3. Strengths in Resume
        4. Weaknesses / Gaps
        5. Suggestions to Improve Resume
        6. Final Recommendation (Selected / Not Selected / Maybe)

        RESUME:
        {resume_text}

        JOB DESCRIPTION:
        {job_description}
        """

        try:
            with st.spinner("Analyzing with Gemini AI..."):
                model = genai.GenerativeModel("gemini-flash-latest")
                response = model.generate_content(prompt)

            st.success("Analysis Complete!")
            st.subheader("📊 Resume Analysis Result")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")
            
