
# SmartHire – AI Resume Scanner & Job Recommendation System

SmartHire is an AI-powered recruitment platform designed to simplify the hiring process by automating resume analysis, candidate evaluation, and job recommendations.

The system uses Natural Language Processing (NLP) and Machine Learning (ML) techniques to extract relevant information from resumes, identify candidate skills, calculate resume-job compatibility scores, and recommend suitable job opportunities.

It provides separate dashboards for candidates and recruiters.

---

## 🚀 Project Objectives

- Automate resume scanning and information extraction.
- Extract technical and professional skills using NLP.
- Analyze candidate resumes and calculate compatibility scores.
- Recommend relevant job opportunities.
- Identify missing skills through skill gap analysis.
- Help recruiters discover suitable candidates.
- Simplify recruitment and job application management.

---

## ✨ Key Features

### 👨‍💻 Candidate Features
- Candidate registration and login.
- Upload resumes in PDF and DOCX formats.
- Automatic resume parsing.
- Extract skills, education, and experience.
- Resume analysis and scoring.
- Personalized job recommendations.
- Skill gap analysis.
- Apply for suitable job opportunities.
- Track application status.

### 🏢 Recruiter Features
- Recruiter registration and login.
- Recruiter dashboard.
- Create and manage job postings.
- View candidate applications.
- Scan and analyze candidate resumes.
- Identify matching candidates.
- View candidate skills and compatibility scores.
- Manage applicant status.

### 🤖 AI & Machine Learning Features
- Resume text extraction.
- NLP-based skill extraction.
- Text preprocessing.
- TF-IDF vectorization.
- Cosine similarity-based job matching.
- Resume-job compatibility scoring.
- Skill gap identification.
- Job recommendation and ranking.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | MySQL |
| ORM | Flask-SQLAlchemy |
| NLP | NLTK |
| Machine Learning | Scikit-learn |
| Data Processing | Pandas, NumPy |
| PDF Processing | PyMuPDF |
| DOCX Processing | python-docx |
| Visualization | Plotly |
| Version Control | Git & GitHub |

---

## 📂 Project Structure

```text
SmartHire/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── schema.sql
│
├── routes/
│   ├── __init__.py
│   ├── auth_routes.py
│   ├── candidate_routes.py
│   ├── recruiter_routes.py
│   ├── resume_routes.py
│   └── job_routes.py
│
├── models/
│   ├── __init__.py
│   ├── user_model.py
│   ├── resume_model.py
│   ├── job_model.py
│   └── application_model.py
│
├── services/
│   ├── __init__.py
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── resume_scorer.py
│   ├── job_recommender.py
│   └── skill_gap_analyzer.py
│
├── ml/
│   ├── __init__.py
│   ├── preprocessing.py
│   ├── similarity.py
│   └── model_utils.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── candidate/
│   └── recruiter/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── uploads/
│   └── resumes/
│
├── tests/
│   ├── test_auth.py
│   ├── test_resume.py
│   └── test_recommendation.py
│
└── logs/
    └── app.log
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SmartHire
```

### 2. Create Virtual Environment

```bash
python -m venv smarthire_env
```

### 3. Activate Virtual Environment

Windows:

```bash
smarthire_env\Scripts\activate
```

Linux / macOS:

```bash
source smarthire_env/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

```env
SECRET_KEY=your_secret_key

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=smarthire_db
```

Replace the database credentials with your own values.

### 6. Create MySQL Database

Open MySQL and execute:

```sql
CREATE DATABASE smarthire_db;
```

Execute the database schema after creating the tables in `database/schema.sql`.

### 7. Run the Application

```bash
python app.py
```

Open your browser:

```text
http://127.0.0.1:5000/
```

---

## 🧠 Machine Learning Workflow

SmartHire follows the following workflow:

1. Candidate uploads a resume.
2. Resume parser extracts text from the uploaded document.
3. NLP preprocessing cleans and processes the text.
4. Skill extraction identifies candidate skills.
5. Job descriptions are processed.
6. TF-IDF converts resume and job descriptions into numerical vectors.
7. Cosine similarity calculates resume-job relevance.
8. The system ranks relevant jobs.
9. Skill gap analysis identifies missing required skills.
10. Results are displayed on the candidate dashboard.

---

## 📊 Recommendation System

The initial recommendation engine will use:

**TF-IDF (Term Frequency-Inverse Document Frequency)**

**Cosine Similarity**

Cosine similarity measures the similarity between resume and job-description vectors.

The similarity score is used to rank job opportunities based on relevance.

---

## 🔐 Security Features

- Password hashing.
- Role-based access control.
- Secure session management.
- Environment-based configuration.
- File type validation.
- Secure resume file handling.
- Protection of database credentials.

---

## 🗺️ Development Roadmap

- [x] Project architecture design
- [x] Project folder structure
- [ ] Flask application setup
- [ ] MySQL database integration
- [ ] Candidate and recruiter authentication
- [ ] Resume upload functionality
- [ ] Resume text extraction
- [ ] NLP-based skill extraction
- [ ] Resume scoring system
- [ ] Job recommendation engine
- [ ] Skill gap analysis
- [ ] Recruiter dashboard
- [ ] Candidate dashboard
- [ ] Testing and validation
- [ ] Deployment

---

## 🔮 Future Enhancements

- Advanced semantic job recommendations.
- AI-powered resume improvement suggestions.
- Interview preparation recommendations.
- Automated candidate ranking.
- Integration with external job portals.
- Advanced analytics for recruiters.

---

## 👨‍💻 Author

**Onkar Purjalkar**

Machine Learning & Data Analytics Enthusiast

GitHub: https://github.com/Onkar-p

---

## 📌 Project Status

**Status:** Under Development

SmartHire is currently under development. Features and functionalities will be implemented incrementally.

---

## 📄 License

This project is intended for educational and portfolio purposes.
