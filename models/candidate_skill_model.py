
from database.connection import db


class CandidateSkill(db.Model):
    __tablename__ = "candidate_skills"

    candidate_skill_id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    skill_name = db.Column(db.String(100), nullable=False)
    proficiency = db.Column(db.String(50))
    years_experience = db.Column(db.Float)

    candidate = db.relationship(
        "User",
        back_populates="candidate_skills"
    )

    __table_args__ = (
        db.UniqueConstraint(
            "user_id",
            "skill_name",
            name="unique_candidate_skill"
        ),
    )
