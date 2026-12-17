
from database.connection import db
from datetime import datetime


class Application(db.Model):
    __tablename__ = "applications"

    application_id = db.Column(
        db.Integer,
        primary_key=True
    )

    candidate_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    job_id = db.Column(
        db.Integer,
        db.ForeignKey("jobs.job_id"),
        nullable=False
    )

    status = db.Column(
        db.String(30),
        default="Applied"
    )

    applied_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    __table_args__ = (
        db.UniqueConstraint(
            "candidate_id",
            "job_id",
            name="unique_candidate_job"
        ),
    )

    job = db.relationship(
        "Job",
        backref="applications"
    )
