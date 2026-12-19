
import re


# Technical skill dictionary with alternative names
SKILL_KEYWORDS = {

    "Python": ["python", "python programming"],
    "Java": ["java", "java programming"],
    "C": ["c programming", "language c"],
    "C++": ["c++"],
    "JavaScript": ["javascript", "js"],
    "HTML": ["html", "html5"],
    "CSS": ["css", "css3"],
    "SQL": ["sql", "structured query language"],
    "MySQL": ["mysql"],
    "PostgreSQL": ["postgresql", "postgres"],
    "MongoDB": ["mongodb"],

    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "Natural Language Processing": ["natural language processing", "nlp"],
    "Data Science": ["data science"],
    "Data Analytics": ["data analytics"],
    "Data Analysis": ["data analysis"],
    "Artificial Intelligence": ["artificial intelligence", "ai"],

    "NumPy": ["numpy"],
    "Pandas": ["pandas"],
    "Matplotlib": ["matplotlib"],
    "Seaborn": ["seaborn"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "TensorFlow": ["tensorflow"],
    "PyTorch": ["pytorch"],

    "Flask": ["flask"],
    "Django": ["django"],
    "Streamlit": ["streamlit"],
    "React": ["react", "reactjs"],
    "Node.js": ["node.js", "nodejs"],

    "Git": ["git"],
    "GitHub": ["github"],
    "Docker": ["docker"],
    "Kubernetes": ["kubernetes"],
    "AWS": ["aws", "amazon web services"],
    "Microsoft Azure": ["microsoft azure", "azure"],

    "Power BI": ["power bi"],
    "Tableau": ["tableau"],
    "Excel": ["excel", "microsoft excel"],

    "Data Visualization": ["data visualization"],
    "Statistics": ["statistics", "statistical analysis"],
    "Data Cleaning": ["data cleaning", "data preprocessing"],
    "Data Structures": ["data structures"],
    "Operating Systems": ["operating systems"],
    "DBMS": ["dbms", "database management system"],
}


def extract_skills(text):

    """
    Extract technical skills from resume text.

    Args:
        text (str): Extracted resume text.

    Returns:
        list: Unique technical skills found in resume.
    """

    if not text or not isinstance(text, str):
        return []

    extracted = []

    text = text.lower()

    # Check every skill and its alternative keywords
    for skill, keywords in SKILL_KEYWORDS.items():

        for keyword in keywords:

            # Match complete words and phrases
            pattern = (
                r"(?<![a-zA-Z0-9])"
                + re.escape(keyword.lower())
                + r"(?![a-zA-Z0-9])"
            )

            match = re.search(pattern, text)

            if match:
                extracted.append((match.start(), skill))
                break

    # Sort skills by their first appearance in the resume
    extracted.sort(key=lambda item: item[0])

    return [skill for position, skill in extracted]


# Test the skill extractor
if __name__ == "__main__":

    resume_text = """
    I have experience in Python, SQL, Machine Learning,
    Flask, Pandas, NumPy, Data Analysis and MySQL.

    I also have knowledge of HTML, CSS, JavaScript,
    GitHub, Docker and Power BI.
    """

    skills = extract_skills(resume_text)

    print("Extracted Skills:")
    for skill in skills:
        print("-", skill)

    print("\nTotal Skills:", len(skills))
