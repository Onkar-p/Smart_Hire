
from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_required, current_user

from config import Config
from database.connection import db

from models.user_model import User
from models.profile_model import CandidateProfile

from routes.auth_routes import auth
from routes.resume_routes import resume_bp
from routes.profile_routes import profile_bp


app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Initialize login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"
login_manager.login_message = "Please login to access this page."


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


# Register blueprints (only once)
app.register_blueprint(auth)
app.register_blueprint(resume_bp)
app.register_blueprint(profile_bp)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
@login_required
def dashboard():

    if current_user.role == "candidate":
        return redirect(url_for("candidate_dashboard"))

    elif current_user.role == "recruiter":
        return redirect(url_for("recruiter_dashboard"))

    return "Invalid user role", 403


@app.route("/candidate/dashboard")
@login_required
def candidate_dashboard():

    if current_user.role != "candidate":
        return "Access Denied", 403

    return render_template(
        "candidate/dashboard.html",
        user=current_user
    )


@app.route("/recruiter/dashboard")
@login_required
def recruiter_dashboard():

    if current_user.role != "recruiter":
        return "Access Denied", 403

    return render_template(
        "recruiter/dashboard.html",
        user=current_user
    )


@app.route("/db-test")
def db_test():
    from sqlalchemy import text

    with db.engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "status": "success",
        "message": "MySQL connected successfully!"
    }


# Create database tables
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
