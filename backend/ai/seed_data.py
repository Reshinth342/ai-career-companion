"""
Seed Data — populates the database with realistic companies and internships.
Run once on app startup if DB is empty.
"""
from sqlalchemy.orm import Session
import models


COMPANIES = [
    {"name": "Google", "industry": "Technology", "website": "https://google.com", "description": "Search & Cloud giant"},
    {"name": "Microsoft", "industry": "Technology", "website": "https://microsoft.com", "description": "Software & Cloud"},
    {"name": "Amazon", "industry": "E-Commerce / Cloud", "website": "https://amazon.com", "description": "AWS & Retail"},
    {"name": "OpenAI", "industry": "AI Research", "website": "https://openai.com", "description": "Leading AI lab"},
    {"name": "Meta", "industry": "Social Media", "website": "https://meta.com", "description": "Facebook, Instagram, WhatsApp"},
    {"name": "Tesla", "industry": "Automotive / AI", "website": "https://tesla.com", "description": "Electric vehicles & AI"},
    {"name": "Netflix", "industry": "Entertainment", "website": "https://netflix.com", "description": "Streaming platform"},
    {"name": "Stripe", "industry": "FinTech", "website": "https://stripe.com", "description": "Payment infrastructure"},
    {"name": "Infosys", "industry": "IT Services", "website": "https://infosys.com", "description": "Global IT consulting"},
    {"name": "TCS", "industry": "IT Services", "website": "https://tcs.com", "description": "Tata Consultancy Services"},
    # ── Multi-domain companies (Medical, Agriculture, Business, Govt) ──────
    {"name": "Apollo Hospitals", "industry": "Healthcare", "website": "https://apollohospitals.com", "description": "Leading hospital chain with AI-driven diagnostics"},
    {"name": "Bayer CropScience", "industry": "Agriculture", "website": "https://bayer.com", "description": "Global leader in agricultural science and crop protection"},
    {"name": "Syngenta", "industry": "Agriculture", "website": "https://syngenta.com", "description": "Agri-tech innovation for sustainable farming"},
    {"name": "McKinsey & Company", "industry": "Management Consulting", "website": "https://mckinsey.com", "description": "Top global management consulting firm"},
    {"name": "Deloitte", "industry": "Consulting / Audit", "website": "https://deloitte.com", "description": "Big Four accounting and consulting services"},
    {"name": "NITI Aayog", "industry": "Government", "website": "https://niti.gov.in", "description": "India's premier policy think tank"},
]

INTERNSHIPS = [
    # ── Real-World Tech Internships ──────────────────────────────────────────
    {
        "company_idx": 0, "title": "Software Engineering Intern (Summer 2025)",
        "domain": "Software Development", "duration": "3 months",
        "requirements": "Java,Python,System Design,Algorithms,Data Structures",
        "description": "Join Google's Core Engineering team to build scalable systems used by billions.",
        "location": "Bangalore, India", "stipend": 50000, "is_remote": False, "deadline": "2025-06-30",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://www.google.com/about/careers/applications/jobs/results/"
    },
    {
        "company_idx": 0, "title": "Data Scientist Intern",
        "domain": "Data Science", "duration": "6 months",
        "requirements": "Python,SQL,Statistical Modeling,MLOps,Cloud Computing",
        "description": "Apply machine learning to solve real-world problems in Google Cloud.",
        "location": "Palo Alto, CA", "stipend": 75000, "is_remote": False, "deadline": "2025-07-15",
        "is_stipend": True, "source": "Internshala", "apply_url": "https://internshala.com/internships/data-science-internship"
    },
    {
        "company_idx": 1, "title": "AI/ML Research Intern",
        "domain": "Machine Learning", "duration": "4 months",
        "requirements": "PyTorch,TensorFlow,Deep Learning,NLP,Mathematics",
        "description": "Develop next-gen AI models for Microsoft Copilot and Azure AI.",
        "location": "Remote", "stipend": 60000, "is_remote": True, "deadline": "2025-08-01",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://www.linkedin.com/jobs/view/microsoft-ai-intern-2025"
    },
    {
        "company_idx": 2, "title": "Cloud Infrastructure Intern",
        "domain": "Cloud Computing", "duration": "3 months",
        "requirements": "AWS,Docker,Kubernetes,Linux,Terraform",
        "description": "Help scale the world's most comprehensive cloud platform at AWS.",
        "location": "Seattle, WA", "stipend": 70000, "is_remote": False, "deadline": "2025-05-15",
        "is_stipend": True, "source": "Indeed", "apply_url": "https://www.amazon.jobs/en/teams/internships-for-students"
    },
    {
        "company_idx": 3, "title": "NLP Engineer Intern",
        "domain": "NLP / AI", "duration": "6 months",
        "requirements": "Python,LLMs,RAG,Transformers,Prompt Engineering",
        "description": "Contribute to building GPT-5 and advanced reasoning agents.",
        "location": "San Francisco, CA", "stipend": 90000, "is_remote": False, "deadline": "2025-09-01",
        "is_stipend": True, "source": "Direct", "apply_url": "https://openai.com/careers"
    },
    {
        "company_idx": 4, "title": "React Frontend Intern",
        "domain": "Web Development", "duration": "3 months",
        "requirements": "React,TypeScript,Tailwind CSS,Figma,Redux",
        "description": "Implement high-fidelity components for Instagram and Facebook.",
        "location": "Mountain View, CA", "stipend": 55000, "is_remote": True, "deadline": "2025-07-20",
        "is_stipend": True, "source": "Internshala", "apply_url": "https://internshala.com/internships/web-development-internship"
    },
    {
        "company_idx": 8, "title": "Cybersecurity Analyst Intern",
        "domain": "Cybersecurity", "duration": "6 months",
        "requirements": "Network Security,Ethical Hacking,SIEM,Python,Linux",
        "description": "Audit enterprise security protocols for global banking clients.",
        "location": "Mysuru, India", "stipend": 25000, "is_remote": False, "deadline": "2025-08-30",
        "is_stipend": True, "source": "Direct", "apply_url": "https://www.infosys.com/careers/internships.html"
    },
    {
        "company_idx": 9, "title": "Mobile App Developer (Flutter)",
        "domain": "Mobile Development", "duration": "4 months",
        "requirements": "Flutter,Dart,Firebase,Push Notifications,Git",
        "description": "Build high-performance mobile apps for Tata Group companies.",
        "location": "Remote", "stipend": 20000, "is_remote": True, "deadline": "2025-06-15",
        "is_stipend": True, "source": "Indeed", "apply_url": "https://www.tcs.com/careers"
    },
    # ── Real-World Non-Tech & Mixed Internships ──────────────────────────────
    {
        "company_idx": 10, "title": "Health Informatics Intern",
        "domain": "Medical / Healthcare", "duration": "3 months",
        "requirements": "Data Analysis,SQL,Python,EHR Systems,Healthcare Informatics",
        "description": "Optimize digital patient record systems at Apollo Hospitals.",
        "location": "Chennai, India", "stipend": 15000, "is_remote": False, "deadline": "2025-07-10",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://www.apollohospitals.com/careers/"
    },
    {
        "company_idx": 11, "title": "Agri-Tech ML Intern",
        "domain": "Agriculture", "duration": "4 months",
        "requirements": "Python,Computer Vision,IoT,Remote Sensing,Machine Learning",
        "description": "Build disease detection models for large-scale wheat farming.",
        "location": "Hyderabad, India", "stipend": 18000, "is_remote": False, "deadline": "2025-06-25",
        "is_stipend": True, "source": "Internshala", "apply_url": "https://internshala.com/internships/agriculture-internship"
    },
    {
        "company_idx": 12, "title": "Sustainable Farming Intern",
        "domain": "Agriculture", "duration": "6 months",
        "requirements": "Botany,Environmental Science,Data Analysis,Research",
        "description": "Research on next-gen pesticide-free farming solutions.",
        "location": "Remote", "stipend": 0, "is_remote": True, "deadline": "2025-08-05",
        "is_stipend": False, "source": "Indeed", "apply_url": "https://www.syngenta.com/en/careers"
    },
    {
        "company_idx": 13, "title": "Strategy Consulting Intern",
        "domain": "Business / Management", "duration": "3 months",
        "requirements": "Excel,PowerPoint,Critical Thinking,Market Research",
        "description": "Work with McKinsey consultants on a multi-billion dollar M&A deal.",
        "location": "Mumbai, India", "stipend": 45000, "is_remote": False, "deadline": "2025-06-15",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://www.mckinsey.com/careers/students"
    },
    {
        "company_idx": 14, "title": "Financial Auditor Intern",
        "domain": "Business / Management", "duration": "2 months",
        "requirements": "Accounting,SQL,Excel,Communication Skills",
        "description": "Audit the financial statements of top-tier technology firms.",
        "location": "Delhi, India", "stipend": 35000, "is_remote": False, "deadline": "2024-12-31",
        "is_stipend": True, "source": "Indeed", "apply_url": "https://www.deloitte.com/careers"
    },
    {
        "company_idx": 15, "title": "Public Policy Research Intern",
        "domain": "Government / Public Policy", "duration": "6 months",
        "requirements": "Research,Economics,Writing,Data Analysis,Social Media",
        "description": "Assist NITI Aayog in researching the impact of AI on rural education.",
        "location": "New Delhi, India", "stipend": 10000, "is_remote": False, "deadline": "2025-01-30",
        "is_stipend": True, "source": "Direct", "apply_url": "https://www.niti.gov.in/internship"
    },
    # ── Additional Authentic Entries (20+ Total) ───────────────────────────
    {
        "company_idx": 7, "title": "FinTech Backend Developer",
        "domain": "FinTech", "duration": "3 months",
        "requirements": "Go,Ruby,PostgreSQL,Redis,Security Protocols",
        "description": "Build high-throughput payment APIs for global commerce.",
        "location": "Dublin, Ireland", "stipend": 85000, "is_remote": True, "deadline": "2025-05-15",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://stripe.com/jobs/search?q=intern"
    },
    {
        "company_idx": 6, "title": "Streaming Optimization Intern",
        "domain": "Backend Development", "duration": "4 months",
        "requirements": "Java,C++,Networking,Algorithms,Linux",
        "description": "Optimize video encoding pipelines for the Netflix catalog.",
        "location": "Los Gatos, CA", "stipend": 80000, "is_remote": False, "deadline": "2025-06-10",
        "is_stipend": True, "source": "Direct", "apply_url": "https://jobs.netflix.com/"
    },
    {
        "company_idx": 5, "title": "FSD Perception Intern",
        "domain": "Computer Vision", "duration": "6 months",
        "requirements": "Python,PyTorch,C++,CUDA,Deep Learning",
        "description": "Improve Tesla's Full Self-Driving perception models.",
        "location": "Palo Alto, CA", "stipend": 65000, "is_remote": False, "deadline": "2025-04-15",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://www.tesla.com/careers/search/?query=intern"
    },
    {
        "company_idx": 4, "title": "Marketing Analytics Intern",
        "domain": "Marketing", "duration": "3 months",
        "requirements": "SQL,R,Data Visualization,Communication,Marketing Logic",
        "description": "Analyze user churn for Meta platforms.",
        "location": "Remote", "stipend": 45000, "is_remote": True, "deadline": "2025-08-01",
        "is_stipend": True, "source": "Indeed", "apply_url": "https://www.metacareers.com/"
    },
    {
        "company_idx": 2, "title": "Operations Specialist Intern",
        "domain": "Business Operations", "duration": "3 months",
        "requirements": "Excel,Project Management,Process Optimization,SQL",
        "description": "Streamline warehouse logistics using data-driven methods.",
        "location": "Hyderabad, India", "stipend": 30000, "is_remote": False, "deadline": "2025-06-05",
        "is_stipend": True, "source": "Internshala", "apply_url": "https://www.amazon.jobs/"
    },
    {
        "company_idx": 1, "title": "User Experience Intern",
        "domain": "UI/UX Design", "duration": "3 months",
        "requirements": "Figma,Adobe XD,User Research,Prototyping",
        "description": "Design modern interfaces for Microsoft 365 apps.",
        "location": "Redmond, WA", "stipend": 50000, "is_remote": False, "deadline": "2025-05-15",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://careers.microsoft.com/students/"
    },
    {
        "company_idx": 0, "title": "Security Engineering Intern",
        "domain": "Cybersecurity", "duration": "4 months",
        "requirements": "Identity Management,Python,Security Audit,Networking",
        "description": "Enhance security protocols for Google Identity services.",
        "location": "Remote", "stipend": 60000, "is_remote": True, "deadline": "2025-07-05",
        "is_stipend": True, "source": "LinkedIn", "apply_url": "https://www.google.com/about/careers/"
    },
]


def seed_database(db: Session):
    """Seed companies and internships if DB is empty."""
    if db.query(models.Company).count() > 0:
        return  # Already seeded

    print("[Seed] Seeding database with companies and internships...")

    # Create admin user
    from auth import hash_password
    admin_exists = db.query(models.User).filter(models.User.role == "admin").first()
    if not admin_exists:
        admin = models.User(
            email="admin@internhub.com",
            hashed_password=hash_password("admin123"),
            role="admin"
        )
        db.add(admin)
        db.commit()
        print("[Seed] Admin created: admin@internhub.com / admin123")

    # Seed companies
    company_objs = []
    for c in COMPANIES:
        company = models.Company(**c)
        db.add(company)
        company_objs.append(company)
    db.commit()

    # Seed internships
    for i_data in INTERNSHIPS:
        idx = i_data.pop("company_idx")
        company = company_objs[idx]
        internship = models.Internship(company_id=company.id, **i_data)
        db.add(internship)
    db.commit()

    print(f"[Seed] Created {len(COMPANIES)} companies and {len(INTERNSHIPS)} internships.")

    # Seed skill graph relationships
    SKILL_RELATIONS = [
        ("python", "machine learning", 0.85, "AI/ML"),
        ("python", "deep learning", 0.80, "AI/ML"),
        ("python", "data analysis", 0.90, "Data"),
        ("python", "pandas", 0.95, "Data"),
        ("python", "numpy", 0.95, "Data"),
        ("machine learning", "deep learning", 0.90, "AI/ML"),
        ("machine learning", "tensorflow", 0.85, "AI/ML"),
        ("machine learning", "pytorch", 0.85, "AI/ML"),
        ("machine learning", "scikit-learn", 0.90, "AI/ML"),
        ("deep learning", "tensorflow", 0.90, "AI/ML"),
        ("deep learning", "pytorch", 0.90, "AI/ML"),
        ("deep learning", "computer vision", 0.80, "AI/ML"),
        ("deep learning", "nlp", 0.80, "AI/ML"),
        ("nlp", "transformers", 0.90, "AI/ML"),
        ("nlp", "bert", 0.85, "AI/ML"),
        ("javascript", "react", 0.90, "Frontend"),
        ("javascript", "node.js", 0.85, "Backend"),
        ("javascript", "typescript", 0.90, "Frontend"),
        ("react", "redux", 0.85, "Frontend"),
        ("react", "html", 0.80, "Frontend"),
        ("react", "css", 0.80, "Frontend"),
        ("html", "css", 0.95, "Frontend"),
        ("docker", "kubernetes", 0.85, "DevOps"),
        ("docker", "aws", 0.75, "DevOps"),
        ("aws", "gcp", 0.70, "Cloud"),
        ("aws", "azure", 0.70, "Cloud"),
        ("sql", "postgresql", 0.90, "Database"),
        ("sql", "mysql", 0.90, "Database"),
        ("mongodb", "redis", 0.60, "Database"),
        ("flutter", "dart", 0.95, "Mobile"),
        ("android", "kotlin", 0.85, "Mobile"),
        ("ios", "swift", 0.90, "Mobile"),
        ("git", "github actions", 0.75, "DevOps"),
        ("linux", "bash", 0.90, "DevOps"),
        ("cybersecurity", "penetration testing", 0.85, "Security"),
        ("data analysis", "tableau", 0.80, "Data"),
        ("data analysis", "power bi", 0.80, "Data"),
        # ── Medical / Healthcare ──────────────────────────────────────────
        ("biostatistics", "r", 0.85, "Medical"),
        ("biostatistics", "data analysis", 0.90, "Medical"),
        ("clinical data", "ehr", 0.90, "Medical"),
        ("clinical data", "fhir", 0.85, "Medical"),
        ("healthcare it", "hipaa", 0.80, "Medical"),
        ("python", "biostatistics", 0.70, "Medical"),
        # ── Agriculture ───────────────────────────────────────────────────
        ("gis", "remote sensing", 0.90, "Agriculture"),
        ("iot", "machine learning", 0.70, "Agriculture"),
        ("computer vision", "remote sensing", 0.75, "Agriculture"),
        ("python", "gis", 0.65, "Agriculture"),
        # ── Business / Management ─────────────────────────────────────────
        ("excel", "financial modeling", 0.90, "Business"),
        ("excel", "data analysis", 0.85, "Business"),
        ("powerpoint", "communication", 0.70, "Business"),
        ("tableau", "data analysis", 0.85, "Business"),
        ("financial modeling", "accounting", 0.80, "Business"),
        # ── Government / Public Policy ────────────────────────────────────
        ("data analysis", "statistics", 0.90, "Government"),
        ("research", "report writing", 0.85, "Government"),
        ("python", "statistics", 0.80, "Government"),
        ("gis", "data analysis", 0.75, "Government"),
    ]

    for skill_from, skill_to, strength, category in SKILL_RELATIONS:
        edge = models.SkillGraph(
            skill_from=skill_from,
            skill_to=skill_to,
            strength=strength,
            category=category,
        )
        db.add(edge)
    db.commit()
    print(f"[Seed] Created {len(SKILL_RELATIONS)} skill graph relationships.")

