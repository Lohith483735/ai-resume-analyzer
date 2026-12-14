import re

SKILLS = ("Python", "Java", "JavaScript", "TypeScript", "C++", "C#", "SQL",
          "HTML", "CSS", "React", "Angular", "Node.js", "Spring Boot", "Flask",
          "Django", "FastAPI", "MySQL", "PostgreSQL", "MongoDB", "Redis",
          "Git", "Docker", "Kubernetes", "AWS", "Azure", "Linux", "REST",
          "Machine Learning", "Deep Learning", "NLP", "RAG", "Generative AI",
          "Pandas", "NumPy", "TensorFlow", "PyTorch", "JUnit", "Selenium",
          "Excel", "Power BI", "Tableau", "CI/CD", "Agile", "Spark")

def extract_skills(text):
    return {skill for skill in SKILLS if re.search(
        r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])",
        text, re.IGNORECASE)}

def analyze(resume, job):
    requested = extract_skills(job)
    matched = requested & extract_skills(resume)
    missing = requested - matched
    return {"requested": sorted(requested), "matched": sorted(matched),
            "missing": sorted(missing),
            "score": round(100 * len(matched) / len(requested), 1) if requested else None}
