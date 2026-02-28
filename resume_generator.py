def generate_summary(name, domain):
    return (
        f"{name} is a motivated and detail-oriented student specializing in {domain}. "
        "Strong analytical mindset with passion for learning and applying technical skills "
        "to solve real-world problems."
    )


def create_resume(data):
    return f"""
====================================================
                        RESUME
====================================================

Name: {data['name']}
Email: {data['email']}
Phone: {data['phone']}

----------------------------------------------------
PROFESSIONAL SUMMARY
----------------------------------------------------
{data['summary']}

----------------------------------------------------
EDUCATION
----------------------------------------------------
{data['education']}

----------------------------------------------------
TECHNICAL SKILLS
----------------------------------------------------
{', '.join(data['skills'])}

----------------------------------------------------
PROJECTS
----------------------------------------------------
{data['projects']}

====================================================
"""