# AI Resume Screening Agent

An AI-powered Resume Screening Agent built with **Streamlit**, **LangChain**, and **Google Gemini**.

This application allows recruiters, hiring managers, and developers to:

* Upload a candidate's resume (PDF)
* Paste a job description
* Analyze candidate-job compatibility
* Generate a match score
* Identify matching and missing skills
* Receive an AI-generated hiring recommendation

---

## Features

✅ Upload Resume PDF

✅ Paste Job Description

✅ AI-Powered Resume Analysis

✅ Match Score (0-100)

✅ Matching Skills Detection

✅ Missing Skills Detection

✅ Experience Evaluation

✅ Strengths & Weaknesses Analysis

✅ Hiring Recommendation

---

## Tech Stack

| Technology    | Purpose               |
| ------------- | --------------------- |
| Python        | Backend Logic         |
| Streamlit     | Web Interface         |
| LangChain     | LLM Integration       |
| Google Gemini | AI Analysis           |
| PyPDF         | PDF Text Extraction   |
| Python Dotenv | Environment Variables |

---

## Project Structure

```text
resume-agent/

│
├── app.py
├── requirements.txt
├── .env
├── README.md
└── Resume.pdf
```

---

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/resume-agent.git

cd resume-agent
```

### 2. Create Virtual Environment

Windows:

```bash
python -m venv venv

venv\Scripts\activate
```

Linux / Mac:

```bash
python -m venv venv

source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Get Gemini API Key

1. Visit Google AI Studio
2. Sign in with your Google Account
3. Generate an API Key
4. Copy the key

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY_HERE
```

---

## Run Application

```bash
python -m streamlit run app.py
```

The application will automatically open in your browser.

Default URL:

```text
http://localhost:8501
```

---

## How It Works

### Step 1

Upload a candidate resume PDF.

### Step 2

Paste the target job description.

### Step 3

Click:

```text
Analyze Candidate
```

### Step 4

The system:

* Extracts text from the PDF
* Reads the Job Description
* Sends both to Gemini
* Compares candidate skills and experience
* Generates an evaluation report

---

## Example Output

```text
Candidate Name:
John Doe

Match Score:
82%

Matching Skills:
- Python
- Node.js
- AWS

Missing Skills:
- Rust

Strengths:
- Strong Backend Experience
- Cloud Knowledge

Weaknesses:
- No Rust Experience

Recommendation:
Good Match
```

---

## Future Improvements

### Version 2

* Multiple Resume Upload
* Candidate Ranking System
* Resume Database
* CSV Export

### Version 3

* LangGraph Agent Workflow
* Multi-Agent Evaluation
* ATS Scoring
* Interview Question Generator

### Version 4

* Supabase Integration
* Recruiter Dashboard
* Candidate History Tracking

---

## Use Cases

* Recruiters
* HR Teams
* Hiring Managers
* Freelance Recruiters
* Staffing Agencies
* Students Learning AI Agents

---

## Learning Objectives

This project demonstrates:

* Streamlit Web Development
* LangChain Integration
* Google Gemini API Usage
* PDF Processing
* Prompt Engineering
* AI Application Development

---

## Author

Md Shahinur Rahman

Software Engineer | Full Stack Developer | AI Enthusiast

---

## License

This project is licensed under the MIT License.
