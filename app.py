
import streamlit as st
import pandas as pd

st.title("AI Job Skill Gap Analyzer")

st.write("Find your job skill match percentage")

student_skills = st.multiselect(
    "Select Your Skills",
    ["Python", "Excel", "SQL", "Power BI",
     "Machine Learning", "Communication"]
)

job_skills = st.selectbox(
    "Select Job Role",
    ["Data Analyst", "ML Engineer", "Business Analyst"]
)

st.write("Your Skills:", student_skills)
st.write("Selected Job:", job_skills)

job_requirements = {
    "Data Analyst": ["Python", "SQL", "Power BI"],
    "ML Engineer": ["Python", "Machine Learning", "SQL"],
    "Business Analyst": ["Excel", "SQL", "Power BI"]
}

if st.button("Analyze My Skills"):
    required = job_requirements[job_skills]

    matching = set(student_skills) & set(required)
    missing = set(required) - set(student_skills)

    score = len(matching) / len(required) * 100

    st.subheader("Analysis Results")
    st.metric("Job Match", f"{score:.0f}%")
    st.write("Matching Skills:", list(matching))
    st.write("Missing Skills:", list(missing))
