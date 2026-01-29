aptitude_questions = [
    {
        "question": "What is 5 + 7?",
        "options": ["10", "12", "13", "14"],
        "answer": "12"
    },
    {
        "question": "If x=2, what is 3x + 4?",
        "options": ["6", "8", "10", "12"],
        "answer": "10"
    },
    {
        "question": "Which is a prime number?",
        "options": ["4", "6", "9", "7"],
        "answer": "7"
    },
    {
        "question": "What is 15 / 3?",
        "options": ["4", "5", "6", "7"],
        "answer": "5"
    },
    {
        "question": "If a train travels 60 km in 1.5 hours, speed = ?",
        "options": ["30", "40", "50", "60"],
        "answer": "40"
    }
]

interview_questions = [
    {
        "question": "What is Python?",
        "keywords": ["programming", "language", "interpreted"]
    },
    {
        "question": "What is Flask?",
        "keywords": ["web", "framework", "python"]
    },
    {
        "question": "What is SQL?",
        "keywords": ["database", "query", "data"]
    },
    {
        "question": "Explain Machine Learning.",
        "keywords": ["data", "model", "prediction", "algorithm"]
    },
    {
        "question": "What is API?",
        "keywords": ["interface", "communication", "request", "response"]
    }
]



import nltk
from nltk.corpus import stopwords
nltk.download('stopwords')

import os

UPLOAD_FOLDER = "static/uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)


# AI Resume Scoring Function
def score_resume(file_path):
    full_stack_keywords = [
        "html", "css", "javascript", "react", "bootstrap", "tailwind",
        "python", "flask", "django", "node", "express",
        "rest api", "api", "json",
        "sql", "mysql", "postgresql", "sqlite", "database",
        "authentication", "authorization", "jwt", "session",
        "crud", "orm", "sqlalchemy",
        "git", "github", "deployment", "cloud",
        "project", "full stack", "web application"
    ]

    try:
        # Read resume
        with open(file_path, 'r', encoding='utf-8') as f:
            text = f.read().lower()

        matched_keywords = 0

        # Keyword matching (word + phrase level)
        for kw in full_stack_keywords:
            if kw in text:
                matched_keywords += 1

        total_keywords = len(full_stack_keywords)

        # Percentage match
        match_percentage = (matched_keywords / total_keywords) * 100

        # Convert percentage to score out of 100
        score = int(match_percentage)

        return score

    except Exception as e:
        print("Error scoring resume:", e)
        return 0



from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os

app = Flask(__name__)
app.secret_key = "ai_hiring_secret_key"

# Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['UPLOAD_FOLDER'] = 'uploads'

db = SQLAlchemy(app)

# ---------------- DATABASE MODEL ----------------

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)

    # Basic info
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    email = db.Column(db.String(100), unique=True)
    password = db.Column(db.String(200))

    # Profile details
    phone = db.Column(db.String(20))
    address = db.Column(db.Text)
    gender = db.Column(db.String(10))
    dob = db.Column(db.String(20))
    role = db.Column(db.String(50))
    about = db.Column(db.Text)
    photo = db.Column(db.String(200))

    # Hiring process fields
    resume_uploaded = db.Column(db.Boolean, default=False)
    resume_score = db.Column(db.Integer, default=0)

    aptitude_completed = db.Column(db.Boolean, default=False)
    aptitude_score = db.Column(db.Integer, default=0)

    interview_completed = db.Column(db.Boolean, default=False)
    interview_score = db.Column(db.Integer, default=0)

    status = db.Column(db.String(50), default="Not Applied")


# ---------------- ROUTES ----------------

@app.route('/')
def home():
    return redirect(url_for('login'))

# -------- Register --------
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email'].strip().lower()

        password = request.form['password']
        confirm_password = request.form['confirm_password']

        if password != confirm_password:
            return "Passwords do not match!"

        hashed_password = generate_password_hash(password)

        phone = request.form['phone']
        address = request.form['address']
        gender = request.form['gender']
        dob = request.form['dob']
        role = request.form['role']
        about = request.form['about']

        # PHOTO SAVE
        UPLOAD_FOLDER = "static/uploads"
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)

        photo = request.files['photo']
        photo_filename = None

        if photo and photo.filename != "":
            photo_filename = secure_filename(photo.filename)
            photo.save(os.path.join(UPLOAD_FOLDER, photo_filename))

        if User.query.filter_by(email=email).first():
            return "Email already exists!"

        user = User(
            first_name=first_name,
            last_name=last_name,
            email=email,
            password=hashed_password,
            phone=phone,
            address=address,
            gender=gender,
            dob=dob,
            role=role,
            about=about,
            photo=photo_filename
        )

        db.session.add(user)
        db.session.commit()

        return redirect(url_for('login'))

    return render_template('register.html')



# -------- Login --------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email'].strip().lower()
        password = request.form['password']

        user = User.query.filter_by(email=email).first()

        if user is None:
            return "Invalid email or password"

        if check_password_hash(user.password, password):
            session.clear()
            session['user_id'] = user.id
            return redirect(url_for('dashboard'))

        return "Invalid email or password"

    return render_template('login.html')


# -------- Dashboard --------
@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    if user is None:
        session.clear()
        return redirect(url_for('login'))

    return render_template(
        'dashboard.html',
        user=user
    )



# -------- Upload Resume --------
@app.route('/upload', methods=['GET', 'POST'])
def upload_resume():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    if user is None:
        session.clear()
        return redirect(url_for('login'))

    if request.method == 'POST':
        # Check if file exists
        if 'resume' not in request.files:
            return redirect(url_for('upload_resume'))

        resume = request.files['resume']

        # Check if filename is empty
        if resume.filename == '':
            return redirect(url_for('upload_resume'))

        # Save resume
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], resume.filename)
        resume.save(save_path)

        # AI resume scoring
        score = score_resume(save_path)

        # Update user details
        user.resume_uploaded = True
        user.resume_score = score

        # ✅ 35% eligibility rule
        if score >= 35:
            user.status = "Shortlisted"
        else:
            user.status = "Rejected"

        db.session.commit()
        return redirect(url_for('dashboard'))

    return render_template('upload_resume.html')


@app.route('/aptitude', methods=['GET', 'POST'])
def aptitude():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])
    if user is None or not user.resume_uploaded:
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        score = 0

        # 🔴 Read tab switch count from form
        tab_switches = int(request.form.get('tab_switches', 0))

        for q in aptitude_questions:
            selected = request.form.get(q['question'])
            if selected == q['answer']:
                score += 20

        # Save aptitude result
        user.aptitude_score = score
        user.aptitude_completed = True

        # 🚨 Cheating detection logic
        if tab_switches > 3:
            user.status = "Rejected - Cheating Detected"
        elif score >= 50:
            user.status = "Eligible for AI Interview"
        else:
            user.status = "Failed Aptitude Test"

        db.session.commit()
        return redirect(url_for('dashboard'))

    return render_template(
    'aptitude.html',
    questions=aptitude_questions,
    user=user
)


    

@app.route('/interview', methods=['GET', 'POST'])
def interview():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = User.query.get(session['user_id'])

    if user is None or user.status != "Eligible for AI Interview":
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        answers = request.form
        score = evaluate_interview(answers)

        user.interview_score = score
        user.interview_completed = True

        if score >= 60:
            user.status = "Selected"
        else:
            user.status = "Rejected"

        db.session.commit()
        return redirect(url_for('dashboard'))

    return render_template('interview.html', questions=interview_questions)


def evaluate_interview(answers):
    score = 0

    for i, q in enumerate(interview_questions):
        answer = answers.get(f"q{i}", "").lower()
        match_count = 0

        for kw in q["keywords"]:
            if kw in answer:
                match_count += 1

        if match_count >= 2:
            score += 20

    return score



# -------- Logout --------
@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

# ---------------- MAIN ----------------
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
