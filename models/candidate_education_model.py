
from database.connection import db


class CandidateEducation(db.Model):
    __tablename__ = "candidate_education"

    education_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    institution = db.Column(db.String(200), nullable=False)
    degree = db.Column(db.String(150))
    field_of_study = db.Column(db.String(150))
    start_year = db.Column(db.Integer)
    end_year = db.Column(db.Integer)
    grade = db.Column(db.String(50))

    candidate = db.relationship(
        "User",
        back_populates="education"
    )
