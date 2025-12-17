# Resume Screening AI 

An AI-powered Resume Screening system that automatically analyzes and ranks resumes based on their relevance to a given job description using Machine Learning and Natural Language Processing (NLP).

This project simulates how modern Applicant Tracking Systems (ATS) work by reducing manual resume screening effort and improving candidate shortlisting.

---

## Features
- Upload multiple resumes in PDF format  
- Paste a job description  
- Extracts and cleans resume text  
- Uses TF-IDF for text vectorization  
- Calculates similarity using cosine similarity  
- Ranks resumes based on match score  
- Simple and interactive Streamlit UI  

---

## Tech Stack
- **Programming Language:** Python  
- **Libraries:**  
  - Scikit-learn  
  - Pandas  
  - PyPDF2  
  - Streamlit  
- **Concepts Used:**  
  - Natural Language Processing (NLP)  
  - TF-IDF Vectorization  
  - Cosine Similarity  

---

## Project Structure
resume-screening-ai/
│
├── app.py # Streamlit application
├── utils.py # Text processing & similarity logic
├── requirements.txt # Project dependencies
├── .gitignore
└── README.md

---

## How It Works
1. The user uploads resumes (PDF files).
2. Text is extracted and preprocessed.
3. The job description and resumes are converted into TF-IDF vectors.
4. Cosine similarity is calculated between the job description and each resume.
5. Resumes are ranked based on similarity scores.


