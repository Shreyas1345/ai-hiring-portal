from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

    # Resume
    resume_uploaded = db.Column(db.Boolean, default=False)
    resume_score = db.Column(db.Integer, default=0)

    # Aptitude
    aptitude_completed = db.Column(db.Boolean, default=False)
    aptitude_score = db.Column(db.Integer, default=0)
    tab_switches = db.Column(db.Integer, default=0)

    # AI Interview
    interview_completed = db.Column(db.Boolean, default=False)
    interview_score = db.Column(db.Integer, default=0)
    interview_answers = db.Column(db.Text, default="")

    # Overall status
    status = db.Column(db.String(150), default="Not Applied")
