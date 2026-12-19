from services.skill_extractor import extract_skills


def test_skill_extraction():

    resume_text = """
    I am a Python developer with knowledge of
    Machine Learning, SQL, Flask and Pandas.
    I have also worked with HTML, CSS and JavaScript.
    """

    expected_skills = [
        "Python",
        "Machine Learning",
        "SQL",
        "Flask",
        "Pandas",
        "HTML",
        "CSS",
        "JavaScript"
    ]

    actual_skills = extract_skills(resume_text)

    print("Expected:", expected_skills)
    print("Actual:", actual_skills)

    assert actual_skills == expected_skills

    print("\nTest Passed!")


def test_empty_resume():

    result = extract_skills("")

    assert result == []

    print("Empty Resume Test Passed!")


def test_duplicate_skills():

    resume_text = """
    Python Python Python.
    I know Python programming.
    """

    result = extract_skills(resume_text)

    assert result == ["Python"]

    print("Duplicate Skill Test Passed!")


if __name__ == "__main__":

    test_skill_extraction()
    test_empty_resume()
    test_duplicate_skills()
