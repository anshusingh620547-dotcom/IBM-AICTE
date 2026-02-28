import os
from resume_generator import generate_summary, create_resume
from cover_letter_generator import generate_cover_letter
from portfolio_generator import generate_portfolio
from suggestions import skill_suggestions
from pdf_generator import generate_pdf_resume


# Create output folder if not exists
if not os.path.exists("output"):
    os.makedirs("output")


print("==============================================")
print("     AI Resume & Portfolio Builder System     ")
print("==============================================\n")

# USER INPUT
name = input("Enter your full name: ")
email = input("Enter your email: ")
phone = input("Enter your phone number: ")
domain = input("Enter your domain: ")
education = input("Enter your education details: ")
projects = input("Enter your project details: ")

# AI LOGIC
summary = generate_summary(name, domain)
skills = skill_suggestions(domain)

data = {
    "name": name,
    "email": email,
    "phone": phone,
    "domain": domain,
    "education": education,
    "projects": projects,
    "summary": summary,
    "skills": skills
}

# MENU
print("\nWhat would you like to generate?")
print("1. Resume (TXT)")
print("2. Cover Letter (TXT)")
print("3. Portfolio (TXT)")
print("4. Generate All (TXT)")
print("5. Resume (PDF)")

choice = input("Enter your choice (1-5): ")

if choice == "1":
    with open("output/resume.txt", "w", encoding="utf-8") as f:
        f.write(create_resume(data))
    print("✅ Resume generated successfully!")

elif choice == "2":
    company = input("Enter company name: ")
    position = input("Enter job position: ")
    with open("output/cover_letter.txt", "w", encoding="utf-8") as f:
        f.write(generate_cover_letter(data, company, position))
    print("✅ Cover Letter generated successfully!")

elif choice == "3":
    with open("output/portfolio.txt", "w", encoding="utf-8") as f:
        f.write(generate_portfolio(data))
    print("✅ Portfolio generated successfully!")

elif choice == "4":
    company = input("Enter company name: ")
    position = input("Enter job position: ")

    with open("output/resume.txt", "w", encoding="utf-8") as f:
        f.write(create_resume(data))

    with open("output/cover_letter.txt", "w", encoding="utf-8") as f:
        f.write(generate_cover_letter(data, company, position))

    with open("output/portfolio.txt", "w", encoding="utf-8") as f:
        f.write(generate_portfolio(data))

    print("✅ All TXT files generated successfully!")

elif choice == "5":
    print("Choose Template:")
    print("1. Classic Blue")
    print("2. Modern Green")
    template_choice = int(input("Enter template number (1 or 2): "))
    generate_pdf_resume(data, template_choice)
    print("✅ PDF Resume generated successfully!")

else:
    print("❌ Invalid option selected!")