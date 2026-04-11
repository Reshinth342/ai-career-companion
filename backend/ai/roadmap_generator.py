"""
Career Roadmap Generator
━━━━━━━━━━━━━━━━━━━━━━━━
Generates step-by-step career roadmaps in 4 phases:
Learn → Practice → Build → Apply
Personalized based on current skills and target career/domain.
"""
from typing import Dict, Any, List


# ── Domain-specific roadmaps ─────────────────────────────────────────────────
ROADMAPS = {
    "Machine Learning": {
        "total_duration": "6-9 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Build Mathematical & Programming Foundations",
                "description": "Master Python, linear algebra, statistics, and probability — the pillars of ML.",
                "duration": "6-8 weeks",
                "resources": ["Coursera: Mathematics for ML", "freeCodeCamp: Python", "3Blue1Brown: Linear Algebra"],
                "skills": ["Python", "NumPy", "Linear Algebra", "Statistics"],
            },
            {
                "phase": "Learn",
                "title": "Core Machine Learning Algorithms",
                "description": "Study supervised/unsupervised learning, regression, classification, clustering, and evaluation metrics.",
                "duration": "6-8 weeks",
                "resources": ["Coursera: ML Specialization", "Scikit-learn docs", "Kaggle Learn: Intro to ML"],
                "skills": ["Scikit-learn", "Pandas", "Data Preprocessing", "Model Evaluation"],
            },
            {
                "phase": "Practice",
                "title": "Hands-on with Datasets & Competitions",
                "description": "Participate in Kaggle competitions, work with real datasets, and practice feature engineering.",
                "duration": "4-6 weeks",
                "resources": ["Kaggle Competitions", "UCI ML Repository", "Google Dataset Search"],
                "skills": ["Feature Engineering", "EDA", "Model Tuning", "Cross-validation"],
            },
            {
                "phase": "Build",
                "title": "Build End-to-End ML Projects",
                "description": "Create 2-3 portfolio projects: prediction system, recommendation engine, NLP classifier.",
                "duration": "6-8 weeks",
                "resources": ["GitHub for portfolio", "Streamlit for demos", "MLflow for tracking"],
                "skills": ["TensorFlow", "Project Architecture", "API Development", "Deployment"],
            },
            {
                "phase": "Apply",
                "title": "Apply for ML Internships & Roles",
                "description": "Polish resume with project links, practice ML interview questions, and apply strategically.",
                "duration": "4-6 weeks",
                "resources": ["LeetCode ML questions", "Glassdoor interview prep", "LinkedIn networking"],
                "skills": ["Interview Prep", "System Design", "Communication"],
            },
        ],
    },
    "Data Science": {
        "total_duration": "5-8 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Statistics, SQL & Python Fundamentals",
                "description": "Master statistics, SQL queries, and Python data libraries (Pandas, NumPy, Matplotlib).",
                "duration": "6-8 weeks",
                "resources": ["Khan Academy: Statistics", "SQLBolt", "Kaggle: Pandas Course"],
                "skills": ["Python", "SQL", "Pandas", "Statistics", "Matplotlib"],
            },
            {
                "phase": "Learn",
                "title": "Data Analysis & Visualization",
                "description": "Learn EDA techniques, dashboard creation, and storytelling with data.",
                "duration": "4-6 weeks",
                "resources": ["Google Data Analytics Certificate", "Tableau Public", "Seaborn tutorials"],
                "skills": ["EDA", "Tableau", "Seaborn", "Data Storytelling"],
            },
            {
                "phase": "Practice",
                "title": "Real-World Data Projects",
                "description": "Analyze real datasets, create dashboards, and write data reports.",
                "duration": "4-6 weeks",
                "resources": ["Kaggle Datasets", "Our World in Data", "FiveThirtyEight datasets"],
                "skills": ["Data Cleaning", "Report Writing", "Dashboard Design"],
            },
            {
                "phase": "Build",
                "title": "Portfolio Data Science Projects",
                "description": "Build a customer analysis dashboard, a prediction model, and an interactive data app.",
                "duration": "6-8 weeks",
                "resources": ["Streamlit", "Jupyter Notebooks", "GitHub Pages"],
                "skills": ["Machine Learning", "Streamlit", "Project Management"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Data Science Roles",
                "description": "Prepare case studies, practice SQL interviews, and showcase your portfolio.",
                "duration": "4 weeks",
                "resources": ["StrataScratch", "DataLemur", "LinkedIn"],
                "skills": ["Case Studies", "SQL Interviews", "Presentation"],
            },
        ],
    },
    "Full Stack Development": {
        "total_duration": "5-7 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "HTML, CSS & JavaScript Mastery",
                "description": "Build responsive websites with modern CSS, learn JavaScript ES6+, DOM manipulation.",
                "duration": "6 weeks",
                "resources": ["freeCodeCamp: Responsive Web Design", "The Odin Project", "MDN Web Docs"],
                "skills": ["HTML", "CSS", "JavaScript", "Responsive Design"],
            },
            {
                "phase": "Learn",
                "title": "React Frontend & Node.js Backend",
                "description": "Build dynamic UIs with React, create REST APIs with Node.js/Express, connect to databases.",
                "duration": "8 weeks",
                "resources": ["Full Stack Open", "React docs", "Express.js Guide"],
                "skills": ["React", "Node.js", "Express", "REST API", "MongoDB"],
            },
            {
                "phase": "Practice",
                "title": "Clone Popular Applications",
                "description": "Recreate Twitter, Trello, or a chat app to practice full-stack patterns.",
                "duration": "4-6 weeks",
                "resources": ["GitHub: Clone projects", "YouTube tutorials", "CodeSandbox"],
                "skills": ["Authentication", "State Management", "Database Design"],
            },
            {
                "phase": "Build",
                "title": "Build Original Full Stack Projects",
                "description": "Create 2 original projects with real users: a SaaS tool and a community platform.",
                "duration": "6-8 weeks",
                "resources": ["Vercel for deployment", "Supabase/Firebase", "Stripe for payments"],
                "skills": ["Docker", "CI/CD", "TypeScript", "Testing"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Full Stack Roles",
                "description": "Deploy projects live, create video demos, and apply to internships.",
                "duration": "4 weeks",
                "resources": ["LinkedIn", "AngelList", "HackerRank"],
                "skills": ["System Design", "Interview Prep", "Communication"],
            },
        ],
    },
    "Cybersecurity": {
        "total_duration": "6-9 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Networking & Linux Fundamentals",
                "description": "Understand TCP/IP, DNS, firewalls, Linux CLI, and basic system administration.",
                "duration": "6 weeks",
                "resources": ["CompTIA Network+ materials", "TryHackMe: Pre-Security", "Linux Journey"],
                "skills": ["Linux", "Networking", "CLI", "TCP/IP"],
            },
            {
                "phase": "Learn",
                "title": "Security Concepts & Tools",
                "description": "Learn OWASP Top 10, ethical hacking basics, Wireshark, Nmap, and security auditing.",
                "duration": "8 weeks",
                "resources": ["Google Cybersecurity Certificate", "OWASP docs", "Hack The Box Academy"],
                "skills": ["OWASP", "Nmap", "Wireshark", "Vulnerability Assessment"],
            },
            {
                "phase": "Practice",
                "title": "Capture The Flag & Labs",
                "description": "Solve CTF challenges, practice on vulnerable VMs, and write security reports.",
                "duration": "6 weeks",
                "resources": ["TryHackMe rooms", "Hack The Box", "PicoCTF"],
                "skills": ["Penetration Testing", "Forensics", "Report Writing"],
            },
            {
                "phase": "Build",
                "title": "Security Projects & Certifications",
                "description": "Build security tools (scanner, monitor), pursue CompTIA Security+ or CEH.",
                "duration": "8 weeks",
                "resources": ["CompTIA Security+", "Python for security", "SIEM tools"],
                "skills": ["Python Scripting", "SIEM", "Incident Response"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Security Roles",
                "description": "Showcase CTF rankings, certifications, and security project portfolio.",
                "duration": "4 weeks",
                "resources": ["CyberSeek career pathway", "LinkedIn Security groups"],
                "skills": ["Interview Prep", "Technical Writing"],
            },
        ],
    },
    "Mobile Development": {
        "total_duration": "5-7 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Dart & Flutter Fundamentals",
                "description": "Learn Dart programming and Flutter widget system for cross-platform development.",
                "duration": "6 weeks",
                "resources": ["Flutter.dev official docs", "Dart language tour", "Flutter Codelabs"],
                "skills": ["Dart", "Flutter", "Widget Architecture"],
            },
            {
                "phase": "Learn",
                "title": "State Management & API Integration",
                "description": "Master Provider/Riverpod, REST API calls, local storage, and Firebase integration.",
                "duration": "6 weeks",
                "resources": ["Riverpod docs", "Firebase Flutter codelab", "REST API tutorials"],
                "skills": ["State Management", "REST API", "Firebase", "Local Storage"],
            },
            {
                "phase": "Practice",
                "title": "Build Practice Apps",
                "description": "Clone popular apps: weather app, news reader, todo app with cloud sync.",
                "duration": "4 weeks",
                "resources": ["Flutter cookbook", "YouTube Flutter tutorials"],
                "skills": ["UI Design", "Navigation", "Animations"],
            },
            {
                "phase": "Build",
                "title": "Original Mobile App Portfolio",
                "description": "Publish 2 apps to Play Store/App Store with real functionality.",
                "duration": "8 weeks",
                "resources": ["Google Play Console", "App Store Connect", "Flutter testing"],
                "skills": ["App Publishing", "Testing", "Performance"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Mobile Dev Roles",
                "description": "Showcase published apps, demo videos, and apply for Flutter/mobile internships.",
                "duration": "4 weeks",
                "resources": ["LinkedIn", "Indeed", "Flutter community"],
                "skills": ["Interview Prep", "Portfolio Presentation"],
            },
        ],
    },
    "Cloud Computing": {
        "total_duration": "5-8 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Linux, Networking & Cloud Basics",
                "description": "Learn Linux administration, networking concepts, and cloud computing fundamentals.",
                "duration": "6 weeks",
                "resources": ["Linux Academy", "AWS Cloud Practitioner", "Networking fundamentals"],
                "skills": ["Linux", "Networking", "Cloud Concepts"],
            },
            {
                "phase": "Learn",
                "title": "AWS/GCP Core Services & Docker",
                "description": "Master EC2, S3, Lambda, RDS, and containerization with Docker.",
                "duration": "8 weeks",
                "resources": ["AWS Free Tier labs", "Docker curriculum", "A Cloud Guru"],
                "skills": ["AWS", "Docker", "Serverless", "Storage"],
            },
            {
                "phase": "Practice",
                "title": "Infrastructure as Code & CI/CD",
                "description": "Automate deployments with Terraform, build CI/CD pipelines with GitHub Actions.",
                "duration": "6 weeks",
                "resources": ["Terraform tutorials", "GitHub Actions docs", "Jenkins tutorials"],
                "skills": ["Terraform", "CI/CD", "GitHub Actions", "IaC"],
            },
            {
                "phase": "Build",
                "title": "Cloud Architecture Projects",
                "description": "Design and deploy a scalable microservices architecture with Kubernetes.",
                "duration": "6 weeks",
                "resources": ["Kubernetes docs", "Helm charts", "Prometheus monitoring"],
                "skills": ["Kubernetes", "Monitoring", "Microservices"],
            },
            {
                "phase": "Apply",
                "title": "Certifications & Job Applications",
                "description": "Pursue AWS Solutions Architect or GCP certification, then apply for DevOps/cloud roles.",
                "duration": "4 weeks",
                "resources": ["AWS Certifications", "GCP certifications", "LinkedIn"],
                "skills": ["Cloud Certifications", "Interview Prep"],
            },
        ],
    },
    # ── Multi-domain roadmaps ─────────────────────────────────────────────
    "Medical / Healthcare": {
        "total_duration": "6-9 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Biology, Statistics & Health Informatics Basics",
                "description": "Understand anatomy/physiology fundamentals, biostatistics, and the healthcare data ecosystem (EHR, FHIR).",
                "duration": "6-8 weeks",
                "resources": ["Khan Academy: Biology", "Coursera: Biostatistics", "HL7 FHIR docs"],
                "skills": ["Biostatistics", "R", "Excel", "Healthcare IT"],
            },
            {
                "phase": "Learn",
                "title": "Data Analysis for Healthcare",
                "description": "Master Python for clinical data analysis, HIPAA compliance, and health informatics tools.",
                "duration": "6-8 weeks",
                "resources": ["Coursera: Health Informatics", "Python for healthcare analytics", "HIPAA training"],
                "skills": ["Python", "SQL", "HIPAA", "Clinical Data", "EHR"],
            },
            {
                "phase": "Practice",
                "title": "Clinical Data Projects",
                "description": "Work with public health datasets (CDC, WHO), build patient outcome dashboards and risk models.",
                "duration": "4-6 weeks",
                "resources": ["CDC datasets", "Kaggle healthcare challenges", "WHO data portal"],
                "skills": ["Data Visualization", "Pandas", "Risk Modeling"],
            },
            {
                "phase": "Build",
                "title": "Healthcare AI Portfolio",
                "description": "Build a patient risk predictor, a clinical dashboard, and an EHR data pipeline.",
                "duration": "6-8 weeks",
                "resources": ["Streamlit", "Scikit-learn", "Tableau Public"],
                "skills": ["Machine Learning", "Dashboard Design", "Report Writing"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Healthcare Data Roles",
                "description": "Target health informatics, medical data analyst, and clinical research positions.",
                "duration": "4 weeks",
                "resources": ["LinkedIn Healthcare groups", "Health IT job boards"],
                "skills": ["Interview Prep", "Communication"],
            },
        ],
    },
    "Agriculture": {
        "total_duration": "5-8 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Agricultural Science & Data Fundamentals",
                "description": "Learn crop science basics, GIS/remote sensing concepts, and Python for data analysis.",
                "duration": "6-8 weeks",
                "resources": ["Coursera: GIS Specialization", "FAO resources", "Python for geospatial data"],
                "skills": ["Python", "GIS", "Remote Sensing", "Data Analysis"],
            },
            {
                "phase": "Learn",
                "title": "IoT & ML for Precision Agriculture",
                "description": "Understand IoT sensor networks, satellite imagery analysis, and ML for yield prediction.",
                "duration": "6-8 weeks",
                "resources": ["Coursera: IoT Specialization", "Google Earth Engine", "OpenCV for agriculture"],
                "skills": ["IoT", "Machine Learning", "Computer Vision", "SQL"],
            },
            {
                "phase": "Practice",
                "title": "Agricultural Data Analysis",
                "description": "Analyze crop datasets, build weather correlation models, and map soil conditions with GIS.",
                "duration": "4-6 weeks",
                "resources": ["Kaggle: Agriculture datasets", "USDA data", "QGIS tutorials"],
                "skills": ["QGIS", "Pandas", "Data Cleaning", "Visualization"],
            },
            {
                "phase": "Build",
                "title": "AgriTech Portfolio Projects",
                "description": "Build a crop disease detector (CV), a yield prediction model, and a smart irrigation dashboard.",
                "duration": "6-8 weeks",
                "resources": ["TensorFlow", "Streamlit", "Arduino/Raspberry Pi"],
                "skills": ["Deep Learning", "Dashboard Design", "IoT Prototyping"],
            },
            {
                "phase": "Apply",
                "title": "Apply for AgriTech Roles",
                "description": "Target precision agriculture, agri-data analyst, and agricultural AI positions.",
                "duration": "4 weeks",
                "resources": ["AgriTech job boards", "LinkedIn", "FAO careers"],
                "skills": ["Interview Prep", "Portfolio Presentation"],
            },
        ],
    },
    "Business / Management": {
        "total_duration": "4-6 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Business Fundamentals & Excel Mastery",
                "description": "Master Excel, financial modeling basics, business communication, and PowerPoint presentations.",
                "duration": "4-6 weeks",
                "resources": ["Coursera: Excel Specialization", "Wharton Business Foundations", "McKinsey case prep"],
                "skills": ["Excel", "Financial Modeling", "PowerPoint", "Communication"],
            },
            {
                "phase": "Learn",
                "title": "Data Analytics & Visualization for Business",
                "description": "Learn SQL, Tableau/Power BI, and data-driven decision making for business contexts.",
                "duration": "6 weeks",
                "resources": ["Coursera: Google Data Analytics", "Tableau Public tutorials", "SQL for business"],
                "skills": ["SQL", "Tableau", "Power BI", "Data Analysis"],
            },
            {
                "phase": "Practice",
                "title": "Case Studies & Business Projects",
                "description": "Solve consulting case studies, build financial models, and analyze real business data.",
                "duration": "4-6 weeks",
                "resources": ["CaseCoach", "Victor Cheng case prep", "Harvard Business cases"],
                "skills": ["Case Analysis", "Problem Solving", "Accounting"],
            },
            {
                "phase": "Build",
                "title": "Business Analysis Portfolio",
                "description": "Build a market analysis report, a financial model, and a data-driven strategy presentation.",
                "duration": "4-6 weeks",
                "resources": ["Excel templates", "Canva for presentations", "Notion"],
                "skills": ["Report Writing", "Strategy", "Presentation Skills"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Consulting & Business Roles",
                "description": "Prepare for case interviews, network with professionals, and apply for consulting internships.",
                "duration": "4 weeks",
                "resources": ["LinkedIn", "Glassdoor", "PrepLounge"],
                "skills": ["Interview Prep", "Networking", "Communication"],
            },
        ],
    },
    "Government / Public Policy": {
        "total_duration": "5-7 months",
        "steps": [
            {
                "phase": "Learn",
                "title": "Public Policy & Research Methods",
                "description": "Study public policy frameworks, research methodology, statistics, and governance structures.",
                "duration": "6-8 weeks",
                "resources": ["Coursera: Public Policy", "Research Methods courses", "Government open data"],
                "skills": ["Research", "Statistics", "Report Writing", "Excel"],
            },
            {
                "phase": "Learn",
                "title": "Data Analysis for Public Sector",
                "description": "Master Python/SQL for government data, GIS for spatial analysis, and data visualization.",
                "duration": "6 weeks",
                "resources": ["Data.gov datasets", "QGIS tutorials", "Python for data analysis"],
                "skills": ["Python", "SQL", "GIS", "Data Analysis"],
            },
            {
                "phase": "Practice",
                "title": "Policy Research & Data Projects",
                "description": "Analyze census data, create policy briefs, and build public data dashboards.",
                "duration": "4-6 weeks",
                "resources": ["Census data", "World Bank Open Data", "NITI Aayog datasets"],
                "skills": ["Data Visualization", "Policy Analysis", "Communication"],
            },
            {
                "phase": "Build",
                "title": "Public Sector Analytics Portfolio",
                "description": "Build a governance dashboard, a policy impact assessment, and a data-driven research paper.",
                "duration": "4-6 weeks",
                "resources": ["Tableau Public", "LaTeX/Overleaf", "GitHub"],
                "skills": ["Dashboard Design", "Academic Writing", "Presentation"],
            },
            {
                "phase": "Apply",
                "title": "Apply for Government & Policy Roles",
                "description": "Target positions at think tanks, government agencies, and public policy organizations.",
                "duration": "4 weeks",
                "resources": ["Government job portals", "Think tank career pages", "LinkedIn"],
                "skills": ["Interview Prep", "Networking"],
            },
        ],
    },
}

# Default roadmap for domains not explicitly covered
DEFAULT_ROADMAP = {
    "total_duration": "5-7 months",
    "steps": [
        {
            "phase": "Learn",
            "title": "Build Core Foundations",
            "description": "Master the fundamental concepts and tools used in this field.",
            "duration": "6-8 weeks",
            "resources": ["Online courses (Coursera, Udemy)", "Official documentation", "YouTube tutorials"],
            "skills": ["Core concepts", "Basic tools", "Problem solving"],
        },
        {
            "phase": "Learn",
            "title": "Intermediate Concepts & Specialization",
            "description": "Deepen your knowledge in specific sub-areas and learn industry tools.",
            "duration": "6-8 weeks",
            "resources": ["Specialized courses", "Industry blogs", "Technical books"],
            "skills": ["Advanced tools", "Best practices", "Industry standards"],
        },
        {
            "phase": "Practice",
            "title": "Hands-on Practice & Challenges",
            "description": "Apply your knowledge through exercises, challenges, and small projects.",
            "duration": "4-6 weeks",
            "resources": ["Practice platforms", "Community challenges", "Open-source contributions"],
            "skills": ["Problem solving", "Code review", "Collaboration"],
        },
        {
            "phase": "Build",
            "title": "Portfolio Projects",
            "description": "Build 2-3 real-world projects that demonstrate your skills.",
            "duration": "6-8 weeks",
            "resources": ["GitHub", "Portfolio website", "Demo platforms"],
            "skills": ["Project management", "Documentation", "Deployment"],
        },
        {
            "phase": "Apply",
            "title": "Apply & Interview",
            "description": "Polish your resume, practice interviews, and apply for roles.",
            "duration": "4 weeks",
            "resources": ["LinkedIn", "Job boards", "Interview prep sites"],
            "skills": ["Interview prep", "Networking", "Communication"],
        },
    ],
}


def generate_roadmap(domain: str, profile=None) -> Dict[str, Any]:
    """
    Generate a career roadmap for the given domain.
    Optionally personalizes based on student profile.

    Returns: {"domain": str, "total_duration": str, "steps": [...]}
    """
    # Normalize domain name — try exact match first, then partial
    roadmap_data = ROADMAPS.get(domain)
    if not roadmap_data:
        domain_lower = domain.lower()
        for key, value in ROADMAPS.items():
            if domain_lower in key.lower() or key.lower() in domain_lower:
                roadmap_data = value
                domain = key
                break

    if not roadmap_data:
        roadmap_data = DEFAULT_ROADMAP

    return {
        "domain": domain,
        "total_duration": roadmap_data["total_duration"],
        "steps": roadmap_data["steps"],
    }
