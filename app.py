import streamlit as st
import PyPDF2
from openai import OpenAI

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

st.title("AI Resume Analyzer")

st.write("Upload your resume and get AI feedback!")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

def extract_text_from_pdf(file):
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""

    for page in pdf_reader.pages:
        text += page.extract_text()

    return text

def analyze_resume(resume_text, job_description):

    prompt = f"""
    You are an expert ATS resume reviewer.

    Analyze this resume against the job description.

    Give:

    1. ATS Match Score (0-100)
    2. Strengths
    3. Weaknesses
    4. Missing Keywords
    5. Improvements
    6. Final Hiring Recommendation

    JOB DESCRIPTION:
    {job_description}

    RESUME:
    {resume_text}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a professional ATS resume analyzer."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content

if uploaded_file is not None:
    st.success("File uploaded successfully!")

    resume_text = extract_text_from_pdf(uploaded_file)

    st.subheader("Extracted Resume Text:")
    st.write(resume_text)

    job_description = st.text_area(
    "Paste Job Description",
    height=200
)

if st.button("Analyze Resume"):

    if not job_description:
        st.warning("Please paste a job description.")

    else:
        with st.spinner("Analyzing..."):

            feedback = analyze_resume(
                resume_text,
                job_description
            )

        st.subheader("AI Feedback")
        st.write(feedback)