
from database.connection import db


class CandidateCertification(db.Model):
    __tablename__ = "candidate_certifications"

    certification_id = db.Column(
        db.Integer,
        primary_key=True
    )

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    certification_name = db.Column(
        db.String(200),
        nullable=False
    )

    issuing_organization = db.Column(db.String(200))
    issue_date = db.Column(db.Date)
    expiry_date = db.Column(db.Date)
    credential_id = db.Column(db.String(150))
    credential_url = db.Column(db.String(255))

    candidate = db.relationship(
        "User",
        back_populates="certifications"
    )
