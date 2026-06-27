# AI Resume Analyzer 🚀

An AI-powered resume screening application that analyzes resumes, checks ATS compatibility, identifies missing skills, and provides AI-based recruiter feedback.

## 🔗 Live Demo

[Try AI Resume Analyzer](https://ai-resume-analyzer-kxkjffrb4tzbnwnk72rqwq.streamlit.app/)

## ✨ Features

- 📄 Resume PDF extraction
- 📊 ATS score calculation
- 🔍 Skill matching
- 📝 Missing skill detection
- 🤖 Gemini AI recruiter feedback
- 📥 Downloadable PDF report

## 🛠️ Technologies Used

- Python
- Streamlit
- Google Gemini API
- PyPDF2
- ReportLab

## ⚙️ Run Locally

Clone the repository:

```bash
git clone https://github.com/Shubhi-mahor/AI-Resume-Analyzer.git
```

Navigate to the project folder:

```bash
cd AI-Resume-Analyzer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 📂 Project Structure

```
AI-Resume-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
└── other project files
```

## 🔑 API Configuration

This project uses the Google Gemini API.

For local setup, create a `.streamlit/secrets.toml` file:

```toml
GEMINI_API_KEY = "your_api_key_here"
```

## 👩‍💻 Author

Shubhi Mahor

## 📌 Repository

[GitHub Repository](https://github.com/Shubhi-mahor/AI-Resume-Analyzer)