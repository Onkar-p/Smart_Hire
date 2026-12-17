
import os
import uuid

from flask import (
    Blueprint, render_template, request,
    redirect, url_for, flash, current_app
)

from flask_login import login_required, current_user
from werkzeug.utils import secure_filename

from database.connection import db
from models.resume_model import Resume
from services.resume_parser import extract_resume_text


resume_bp = Blueprint("resume", __name__)


def allowed_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in current_app.config["ALLOWED_EXTENSIONS"]
    )


@resume_bp.route("/upload-resume", methods=["GET", "POST"])
@login_required
def upload_resume():

    if current_user.role != "candidate":
        return "Access denied", 403

    if request.method == "POST":

        if "resume" not in request.files:
            flash("Please select a resume.", "danger")
            return redirect(url_for("resume.upload_resume"))

        file = request.files["resume"]

        if file.filename == "":
            flash("No file selected.", "danger")
            return redirect(url_for("resume.upload_resume"))

        if not allowed_file(file.filename):
            flash("Only PDF and DOCX files are allowed.", "danger")
            return redirect(url_for("resume.upload_resume"))

        original_name = secure_filename(file.filename)

        unique_name = f"{uuid.uuid4().hex}_{original_name}"

        upload_folder = current_app.config["UPLOAD_FOLDER"]

        os.makedirs(upload_folder, exist_ok=True)

        file_path = os.path.join(upload_folder, unique_name)

        try:
            file.save(file_path)

            extracted_text = extract_resume_text(file_path)

            if not extracted_text.strip():
                os.remove(file_path)
                flash("No readable text found in resume.", "danger")
                return redirect(url_for("resume.upload_resume"))

            resume = Resume(
                user_id=current_user.user_id,
                file_name=original_name,
                file_path=unique_name,
                extracted_text=extracted_text
            )

            db.session.add(resume)
            db.session.commit()

            return redirect(
                url_for(
                    "resume.resume_result",
                    resume_id=resume.resume_id
                )
            )

        except Exception:
            db.session.rollback()

            if os.path.exists(file_path):
                os.remove(file_path)

            current_app.logger.exception("Resume upload failed")

            flash("Resume processing failed.", "danger")

            return redirect(url_for("resume.upload_resume"))

    return render_template("candidate/upload_resume.html")


@resume_bp.route("/resume-result/<int:resume_id>")
@login_required
def resume_result(resume_id):

    resume = Resume.query.filter_by(
        resume_id=resume_id,
        user_id=current_user.user_id
    ).first_or_404()

    return render_template(
        "candidate/resume_result.html",
        resume=resume
    )
