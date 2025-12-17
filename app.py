import streamlit as st
import pandas as pd
from utils import extract_text_from_pdf, clean_text, calculate_similarity

st.set_page_config(page_title="Resume Screening AI", layout="centered")
st.title("📄 Resume Screening AI")

job_desc = st.text_area("Paste Job Description Here")

uploaded_files = st.file_uploader(
    "Upload Resumes (PDF only)",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("Analyze Resumes"):
    if job_desc and uploaded_files:
        resume_texts = []
        names = []

        for file in uploaded_files:
            text = extract_text_from_pdf(file)
            text = clean_text(text)
            resume_texts.append(text)
            names.append(file.name)

        scores = calculate_similarity(clean_text(job_desc), resume_texts)

        results = pd.DataFrame({
            "Resume": names,
            "Match Score (%)": [round(score*100, 2) for score in scores]
        }).sort_values(by="Match Score (%)", ascending=False)

        st.success("Analysis Complete 🎉")
        st.dataframe(results)
    else:
        st.warning("Please upload resumes and job description")
