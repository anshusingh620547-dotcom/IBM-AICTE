def generate_cover_letter(data, company, position):
    return f"""
====================================================
                    COVER LETTER
====================================================

Dear Hiring Manager,

I am writing to express my interest in the {position} position at {company}.
With a strong foundation in {data['domain']} and practical project experience,
I am confident in my ability to contribute effectively to your team.

Through my academic journey and technical projects, I have developed
problem-solving skills and a strong understanding of industry concepts.

I look forward to the opportunity to discuss how I can add value to your organization.

Sincerely,
{data['name']}
"""