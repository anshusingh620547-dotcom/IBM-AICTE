def skill_suggestions(domain):
    suggestions = {
        "python": ["Django", "Flask", "Machine Learning", "Data Analysis"],
        "cybersecurity": ["Ethical Hacking", "Network Security", "Penetration Testing"],
        "web": ["HTML", "CSS", "JavaScript", "React"],
        "data science": ["Pandas", "NumPy", "Matplotlib", "Scikit-learn"]
    }

    return suggestions.get(domain.lower(), ["Communication", "Teamwork", "Problem Solving"])