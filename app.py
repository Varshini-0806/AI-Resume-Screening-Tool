import os
import fitz  # PyMuPDF for reading PDF files
import spacy
import pandas as pd
import streamlit as st

# Load NLP model
nlp = spacy.load("en_core_web_sm")

# Function to read text from PDF
def extract_text_from_pdf(file_path):
    doc = fitz.open(file_path)
    return " ".join(page.get_text() for page in doc)

# Function to extract skills from resume text
def extract_skills(text, skills_list):
    found = [skill for skill in skills_list if skill.lower() in text.lower()]
    return list(set(found))

# Function to calculate skill match score
def match_score(candidate_skills, job_skills):
    if len(job_skills) == 0:
        return 0
    return round(len(set(candidate_skills) & set(job_skills)) / len(job_skills) * 100, 2)

# Load required job skills from skills.txt
job_skills = open("skills.txt").read().splitlines()

# Streamlit app title
st.title("AI Resume Screening Tool")

results = []

# Loop through all PDF resumes in the 'resumes' folder
for file in os.listdir("resumes"):
    if file.endswith(".pdf"):
        text = extract_text_from_pdf(f"resumes/{file}")
        skills = extract_skills(text, job_skills)
        score = match_score(skills, job_skills)

        results.append({
            "Name": file.replace(".pdf", ""),
            "Skills": ", ".join(skills),
            "Score": score
        })

# Show results in a table sorted by highest score
if results:
    df = pd.DataFrame(results).sort_values("Score", ascending=False)
    st.dataframe(df)
else:
    st.warning("No PDF resumes found in the 'resumes' folder.")
