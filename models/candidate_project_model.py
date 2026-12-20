
from database.connection import db


class CandidateProject(db.Model):
    __tablename__ = "candidate_projects"

    project_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    project_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    technologies = db.Column(db.Text)
    project_url = db.Column(db.String(255))
    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

    candidate = db.relationship(
        "User",
        back_populates="projects"
    )
