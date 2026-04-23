import json

# Define the domains and their exact courses
faculties = {
    "Medicine & Health Sciences": ["General Surgery", "Dentistry", "Nursing", "Pharmacy", "Optometry"],
    "Business & Economics": ["Finance & Accounting", "Marketing", "Human Resources", "Economics"],
    "Engineering": ["Civil Engineering", "Mechanical Engineering", "Electrical Engineering", "Software Engineering"],
    "Computing & IT": ["Computer Science", "Cybersecurity", "Data Science", "IT Management"],
    "Hospitality & Tourism": ["Culinary Arts", "Hotel Management", "Tourism & Travel", "Event Management"],
    "Education & Arts": ["Graphic Design", "Literature & Linguistics", "History & Sociology", "Special Education"],
    "Law & Justice": ["Corporate Law", "Criminal Justice", "International Law", "Paralegal Studies"],
    "Agriculture & Environment": ["Agricultural Engineering", "Environmental Science", "Agribusiness", "Forestry"]
}

# Base careers mapped to specific degree and interest
base_careers = {
    "General Surgery": {
        "Direct Care / Client Facing": "Attending Surgeon",
        "Research & Analysis": "Clinical Research Surgeon",
        "Management & Leadership": "Chief of Surgery"
    },
    "Dentistry": {
        "Direct Care / Client Facing": "Orthodontist / General Dentist",
        "Research & Analysis": "Dental Materials Researcher",
        "Management & Leadership": "Dental Clinic Director"
    },
    "Nursing": {
        "Direct Care / Client Facing": "Registered Nurse (RN) / Practitioner",
        "Management & Leadership": "Charge Nurse / Ward Manager"
    },
    "Optometry": {
        "Direct Care / Client Facing": "Optometrist",
        "Research & Analysis": "Vision Scientist"
    },
    "Pharmacy": {
        "Direct Care / Client Facing": "Clinical Pharmacist",
        "Research & Analysis": "Pharmaceutical R&D Scientist"
    },
    "Finance & Accounting": {
        "Research & Analysis": "Financial Analyst / Actuary",
        "Management & Leadership": "Chief Financial Officer (CFO)"
    },
    "Marketing": {
        "Direct Care / Client Facing": "Public Relations Manager",
        "Research & Analysis": "Market Research Analyst",
        "Management & Leadership": "Chief Marketing Officer"
    },
    "Software Engineering": {
        "Technical & Practical Application": "Senior Full-Stack Developer",
        "Management & Leadership": "Software Engineering Manager",
        "Research & Analysis": "Systems Architect"
    },
    "Cybersecurity": {
        "Technical & Practical Application": "Penetration Tester",
        "Management & Leadership": "Chief Information Security Officer",
        "Research & Analysis": "Threat Intelligence Analyst"
    },
    "Corporate Law": {
        "Direct Care / Client Facing": "Corporate Attorney",
        "Management & Leadership": "General Counsel"
    },
    "Environmental Science": {
        "Research & Analysis": "Environmental Policy Analyst",
        "Technical & Practical Application": "Field Conservationist"
    }
}

rules = []
rule_id = 1

# Generate specific rules based on exact degree, interest, and experience
for faculty, degrees in faculties.items():
    for degree in degrees:
        if degree in base_careers:
            for interest, career in base_careers[degree].items():
                # Generate variations based on education and experience
                for edu in ["Degree", "Diploma"]:
                    for exp in ["None", "1-3 Years", "3+ Years"]:
                        
                        # Adjust career title based on experience/edu
                        final_career = career
                        if edu == "Diploma":
                            final_career = "Assistant " + career.split(" / ")[0]
                        if exp == "None":
                            final_career = "Junior " + final_career
                        elif exp == "3+ Years" and edu == "Degree":
                            final_career = "Senior " + final_career
                            
                        rules.append({
                            "id": rule_id,
                            "conditions": {
                                "education_level": edu,
                                "field_of_study": faculty,
                                "exact_degree": degree,
                                "primary_interest": interest,
                                "experience": exp
                            },
                            "recommendation": {
                                "career_specialization": final_career,
                                "reasoning": f"Based on your {edu} in {degree}, your interest in {interest}, and having {exp} experience, you are perfectly aligned for this role."
                            }
                        })
                        rule_id += 1
        
        # Add a default fallback for every exact degree to catch unmatched combinations
        rules.append({
            "id": rule_id,
            "conditions": {
                "field_of_study": faculty,
                "exact_degree": degree
            },
            "recommendation": {
                "career_specialization": f"{degree} Specialist",
                "reasoning": f"With your background in {degree}, you have a broad range of opportunities within the {faculty} sector."
            }
        })
        rule_id += 1

with open('knowledge_base.json', 'w') as f:
    json.dump(rules, f, indent=2)

print(f"Generated {len(rules)} rules in knowledge_base.json")
