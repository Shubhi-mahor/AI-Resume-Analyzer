import streamlit as st
import PyPDF2

from resume_logic import analyze_resume

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

st.markdown(
"""
### 🚀 AI-powered resume screening tool
Upload your resume and compare it with any job description.
"""
)

# PDF creation function

def create_pdf(report):

    file_name = "AI_Resume_Report.pdf"

    pdf = SimpleDocTemplate(file_name)

    styles = getSampleStyleSheet()

    content = []


    for line in report.split("\n"):

        content.append(
            Paragraph(line, styles["Normal"])
        )

        content.append(
            Spacer(1, 12)
        )


    pdf.build(content)

    return file_name





# App UI

st.title("AI Resume Analyzer")

st.write(
    "Upload your resume and get AI-powered feedback"
)



uploaded_file = st.file_uploader(
    "Upload your Resume PDF",
    type="pdf"
)



if uploaded_file:


    st.success("Resume uploaded successfully!")


    reader = PyPDF2.PdfReader(uploaded_file)


    resume_text = ""


    for page in reader.pages:

        text = page.extract_text()

        if text:

            resume_text += text




    st.subheader("Extracted Resume Text")

    st.write(resume_text)



    st.subheader("Job Description")


    job_description = st.text_area(
        "Paste the job description here"
    )




    if st.button("Analyze Resume"):


        if job_description.strip() == "":

            st.warning(
                "Please enter a job description first"
            )


        else:


            with st.spinner(
                "AI is analyzing your resume..."
            ):


                score, found_skills, missing_skills, feedback = analyze_resume(

                    resume_text,

                    job_description

                )



            st.subheader("ATS Score")

            st.success(f"{score}%")



            st.subheader("Detected Skills")

            st.write(found_skills)



            st.subheader("Missing Skills")

            st.write(missing_skills)



            st.subheader("AI Recruiter Feedback")

            st.write(feedback)





            final_report = f"""


AI RESUME ANALYZER REPORT



ATS SCORE:

{score}%



FOUND SKILLS:

{found_skills}



MISSING SKILLS:

{missing_skills}



AI RECRUITER FEEDBACK:


{feedback}

"""




            pdf_file = create_pdf(final_report)



            with open(pdf_file, "rb") as file:


                st.download_button(


                    label="Download PDF Report",


                    data=file,


                    file_name="AI_Resume_Report.pdf",


                    mime="application/pdf"


                )