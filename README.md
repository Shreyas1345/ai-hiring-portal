# AI Hiring System

An AI-powered hiring platform built using **Python Flask** that automates the recruitment process. The system allows candidates to register, upload resumes, get AI-based resume scoring, complete aptitude tests, attend AI-based interviews, and receive final selection results.

---

## 🚀 Features

### 👤 Candidate Management

* User registration and login system
* Secure password hashing
* Candidate profile creation
* Profile photo upload
* Session-based authentication

### 📄 AI Resume Screening

* Resume upload functionality
* Automatic resume analysis using keyword matching
* Full-stack developer skill evaluation
* Resume score generation (out of 100)
* Candidate shortlisting based on score

### 🧠 Aptitude Test Module

* Multiple-choice aptitude questions
* Automatic answer evaluation
* Score calculation
* Eligibility checking
* Tab-switch monitoring for cheating detection

### 🤖 AI Interview Evaluation

* Technical interview questions
* Keyword-based answer evaluation
* Automatic interview scoring
* Final candidate selection/rejection

### 📊 Candidate Status Tracking

The system tracks the hiring progress:

```
Not Applied
      ↓
Resume Uploaded
      ↓
Shortlisted / Rejected
      ↓
Aptitude Test
      ↓
Eligible for AI Interview
      ↓
Interview Evaluation
      ↓
Selected / Rejected
```

---

# 🛠️ Technologies Used

## Backend

* Python
* Flask
* Flask SQLAlchemy

## Database

* SQLite

## Security

* Werkzeug Password Hashing
* Flask Session Authentication

## AI / Automation

* Resume keyword-based scoring
* Automated interview evaluation
* Aptitude evaluation system
* Cheating detection logic

## Frontend

* HTML
* CSS
* Bootstrap (optional)

---

# 📂 Project Structure

```
AI-Hiring-System/

│
├── app.py
├── database.db
├── requirements.txt
│
├── static/
│   └── uploads/
│       └── profile photos
│       └── resumes
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── upload_resume.html
│   ├── aptitude.html
│   └── interview.html
│
└── README.md
```

---

# ⚙️ Installation Guide

## 1. Clone the Repository

```bash
git clone <repository-url>
```

Move into the project folder:

```bash
cd AI-Hiring-System
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

Install required packages:

```bash
pip install flask flask-sqlalchemy werkzeug nltk
```

---

## 4. Download NLTK Resources

Run Python:

```python
import nltk
nltk.download('stopwords')
```

---

# ▶️ Running the Application

Start Flask server:

```bash
python app.py
```

The application will run at:

```
http://127.0.0.1:5000/
```

---

# 🔐 Application Workflow

## Step 1: Registration

Candidate provides:

* Name
* Email
* Password
* Phone number
* Address
* Gender
* Date of birth
* Role
* About information
* Profile photo

---

## Step 2: Login

Candidate logs into the system using email and password.

---

## Step 3: Resume Upload

Candidate uploads a resume.

The AI system checks skills such as:

* HTML
* CSS
* JavaScript
* React
* Python
* Flask
* Django
* SQL
* APIs
* Git
* Deployment
* Database knowledge

Resume score is calculated:

```
Score = Matched Skills / Total Skills × 100
```

Eligibility:

```
Score >= 35  → Shortlisted

Score < 35   → Rejected
```

---

## Step 4: Aptitude Test

Candidate answers MCQ questions.

Evaluation:

```
Each correct answer = 20 marks
Total Score = 100
```

Rules:

```
Score >= 50
       |
       ↓
Eligible for AI Interview


Tab switches > 3
       |
       ↓
Rejected - Cheating Detected
```

---

## Step 5: AI Interview

Candidate answers technical questions.

The system checks keywords related to:

* Programming
* Frameworks
* Database
* Machine Learning
* APIs

Evaluation:

```
Each question = 20 marks

Score >= 60
      |
      ↓
Selected

Score < 60
      |
      ↓
Rejected
```

---

# 🗄️ Database Model

## User Table

| Field               | Description           |
| ------------------- | --------------------- |
| id                  | User ID               |
| first_name          | Candidate first name  |
| last_name           | Candidate last name   |
| email               | Login email           |
| password            | Encrypted password    |
| phone               | Contact number        |
| address             | Address               |
| gender              | Gender                |
| dob                 | Date of birth         |
| role                | Applied role          |
| about               | Candidate description |
| photo               | Profile image         |
| resume_uploaded     | Resume status         |
| resume_score        | AI resume score       |
| aptitude_completed  | Aptitude status       |
| aptitude_score      | Aptitude marks        |
| interview_completed | Interview status      |
| interview_score     | Interview marks       |
| status              | Hiring status         |

---

# 🔒 Security Features

* Password encryption using Werkzeug
* Session authentication
* Duplicate email prevention
* Protected routes
* Secure file uploads

---

# 🔮 Future Improvements

Possible enhancements:

* Real AI resume parser using NLP models
* PDF/DOCX resume support
* Face recognition during interview
* Speech-to-text interview answers
* LLM-based interview evaluation
* Admin dashboard
* Email notifications
* Video interview integration
* Machine learning candidate ranking

---

# 👨‍💻 Author

**AI Hiring System Project**

Developed using Flask and Python.

---

# 📜 License

This project is created for educational and demonstration purposes.
