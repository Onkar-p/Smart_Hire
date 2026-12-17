
from database.connection import db
from datetime import datetime
from models.skill_model import job_skills


class Job(db.Model):
    __tablename__ = "jobs"

    job_id = db.Column(db.Integer, primary_key=True)

    recruiter_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    title = db.Column(db.String(150), nullable=False)

    company = db.Column(db.String(150), nullable=False)

    location = db.Column(db.String(150))

    description = db.Column(db.Text, nullable=False)

    employment_type = db.Column(db.String(50))

    salary_min = db.Column(db.Numeric(12, 2))

    salary_max = db.Column(db.Numeric(12, 2))

    is_active = db.Column(db.Boolean, default=True)

    posted_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    skills = db.relationship(
        "Skill",
        secondary=job_skills,
        backref="jobs"
    )
