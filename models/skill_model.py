
from database.connection import db


resume_skills = db.Table(
    "resume_skills",
    db.Column(
        "resume_id",
        db.Integer,
        db.ForeignKey("resumes.resume_id"),
        primary_key=True
    ),
    db.Column(
        "skill_id",
        db.Integer,
        db.ForeignKey("skills.skill_id"),
        primary_key=True
    )
)


job_skills = db.Table(
    "job_skills",
    db.Column(
        "job_id",
        db.Integer,
        db.ForeignKey("jobs.job_id"),
        primary_key=True
    ),
    db.Column(
        "skill_id",
        db.Integer,
        db.ForeignKey("skills.skill_id"),
        primary_key=True
    )
)


class Skill(db.Model):
    __tablename__ = "skills"

    skill_id = db.Column(db.Integer, primary_key=True)

    skill_name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )
