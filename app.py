import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import os

# Load API Key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

# Gemini Model
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=api_key
)

# Page Config
st.set_page_config(
    page_title="AI Resume Screening Agent",
    page_icon="🤖",
    layout="centered"
)

# Title
st.title("🤖 AI Resume Screening Agent")

st.write(
    "Upload a resume and paste a job description to analyze candidate matching."
)

# Upload Resume
uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

# Job Description Input
job_description = st.text_area(
    "Paste Job Description",
    height=250
)

# Analyze Button
if st.button("Analyze Candidate"):

    # Validation
    if uploaded_file is None:
        st.error("Please upload a resume PDF.")
    
    elif job_description.strip() == "":
        st.error("Please paste a job description.")

    else:

        with st.spinner("Analyzing Resume..."):

            # Read PDF
            reader = PdfReader(uploaded_file)

            resume_text = ""

            for page in reader.pages:
                text = page.extract_text()

                if text:
                    resume_text += text

            # Prompt
            prompt = f"""
            You are an expert technical recruiter.

            Compare this resume with the job description.

            JOB DESCRIPTION:
            {job_description}

            RESUME:
            {resume_text}

            Provide:

            1. Candidate Name

            2. Match Score (0-100)

            3. Matching Skills

            4. Missing Skills

            5. Experience Analysis

            6. Strengths

            7. Weaknesses

            8. Final Recommendation

            Recommendation Categories:
            - Excellent Match
            - Good Match
            - Average Match
            - Poor Match
            """

            # AI Response
            response = llm.invoke(prompt)

            # Show Result
            st.success("Analysis Complete!")

            st.markdown("## 📊 Screening Report")

            st.write(response.content)