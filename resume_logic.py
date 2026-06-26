import google.generativeai as genai
import streamlit as st



def generate_ai_feedback(resume_text, job_description):

    genai.configure(
        api_key=st.secrets["GEMINI_API_KEY"]
    )


    model = genai.GenerativeModel(
        "gemini-2.5-flash"
    )


    prompt = f"""

You are a professional technical recruiter.

Analyze this resume against this job description.

RESUME:

{resume_text}


JOB DESCRIPTION:

{job_description}


Provide:

1. Resume strengths
2. Weaknesses
3. Missing skills
4. Improvement suggestions
5. Interview preparation tips

Give a professional recruiter-style report.

"""


    response = model.generate_content(prompt)


    return response.text





def analyze_resume(resume_text, job_description):


    skills = [

        "python",
        "java",
        "c++",
        "c",
        "sql",
        "mysql",
        "mongodb",

        "machine learning",
        "deep learning",
        "artificial intelligence",
        "data science",

        "pandas",
        "numpy",
        "matplotlib",

    "flask",
    "django",
    "fastapi",

    "react",
    "javascript",
    "typescript",

    "html",
    "css",

    "git",
    "github",

    "power bi",
    "excel",

    "api",
    "rest api",

    "aws",
    "cloud",

    "docker",
    "linux",

    "tensorflow",
    "pytorch",

    "communication",
    "problem solving"

    ]


    resume = resume_text.lower()

    job = job_description.lower()



    resume_skills = []

    job_skills = []



    for skill in skills:


        if skill in resume:

            resume_skills.append(skill)



        if skill in job:

            job_skills.append(skill)





    matched_skills = []

    missing_skills = []



    for skill in job_skills:


        if skill in resume_skills:

            matched_skills.append(skill)


        else:

            missing_skills.append(skill)





    if len(job_skills) > 0:


        skill_score = (

            len(matched_skills)

            /

            len(job_skills)

        ) * 100


    else:


        skill_score = 0





    project_score = 100 if "project" in resume else 50



    experience_score = 100 if (

        "experience" in resume

        or

        "internship" in resume

    ) else 50





    final_score = int(

        (

        skill_score

        +

        project_score

        +

        experience_score

        )

        /

        3

    )




    # Gemini AI feedback

    ai_feedback = generate_ai_feedback(

        resume_text,

        job_description

    )





    final_feedback = f"""

ATS SCORE:

{final_score}%



SKILL MATCH:

{round(skill_score,2)}%



MATCHED SKILLS:

{matched_skills}



MISSING SKILLS:

{missing_skills}



GEMINI AI RECRUITER REPORT:

{ai_feedback}

"""



    return (

        final_score,

        matched_skills,

        missing_skills,

        final_feedback

    )