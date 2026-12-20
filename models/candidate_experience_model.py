
from database.connection import db


class CandidateExperience(db.Model):
    __tablename__ = "candidate_experience"

    experience_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    company_name = db.Column(db.String(200), nullable=False)
    job_title = db.Column(db.String(150))
    employment_type = db.Column(db.String(80))
    location = db.Column(db.String(150))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)
    is_current = db.Column(db.Boolean, default=False)
    description = db.Column(db.Text)

    candidate = db.relationship(
        "User",
        back_populates="experiences"
    )
