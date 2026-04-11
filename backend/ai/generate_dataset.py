import random
import os
import sys

# Add the current directory to sys.path
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from database import engine, SessionLocal
import models
from auth import hash_password

COMPANIES = [
    {"name": "Google", "url": "https://careers.google.com", "industry": "Tech"},
    {"name": "Microsoft", "url": "https://careers.microsoft.com", "industry": "Tech"},
    {"name": "Amazon", "url": "https://amazon.jobs", "industry": "E-commerce"},
    {"name": "Netflix", "url": "https://jobs.netflix.com", "industry": "Streaming"},
    {"name": "Meta", "url": "https://www.metacareers.com", "industry": "Social Media"},
    {"name": "Apple", "url": "https://www.apple.com/jobs", "industry": "Tech"},
    {"name": "Uber", "url": "https://www.uber.com/careers", "industry": "Transport"},
    {"name": "Lyft", "url": "https://www.lyft.com/careers", "industry": "Transport"},
    {"name": "Airbnb", "url": "https://careers.airbnb.com", "industry": "Hospitality"},
    {"name": "Salesforce", "url": "https://www.salesforce.com/company/careers", "industry": "SaaS"},
    {"name": "Adobe", "url": "https://www.adobe.com/careers", "industry": "Software"},
    {"name": "Slack", "url": "https://slack.com/careers", "industry": "SaaS"},
    {"name": "Zoom", "url": "https://careers.zoom.us", "industry": "SaaS"},
    {"name": "Spotify", "url": "https://www.lifeatspotify.com", "industry": "Music"},
    {"name": "Robinhood", "url": "https://robinhood.com/us/en/about/careers", "industry": "FinTech"},
    {"name": "Stripe", "url": "https://stripe.com/jobs", "industry": "FinTech"},
    {"name": "Coinbase", "url": "https://www.coinbase.com/careers", "industry": "Crypto"},
    {"name": "Binance", "url": "https://www.binance.com/en/careers", "industry": "Crypto"},
    {"name": "Tesla", "url": "https://www.tesla.com/careers", "industry": "Automotive"},
    {"name": "SpaceX", "url": "https://www.spacex.com/careers", "industry": "Aerospace"},
    {"name": "Razorpay", "url": "https://razorpay.com/jobs", "industry": "FinTech"},
    {"name": "Zomato", "url": "https://www.zomato.com/careers", "industry": "FoodTech"},
    {"name": "Swiggy", "url": "https://www.swiggy.com/careers", "industry": "FoodTech"},
    {"name": "Paytm", "url": "https://paytm.com/careers", "industry": "FinTech"},
    {"name": "Freshworks", "url": "https://www.freshworks.com/company/careers", "industry": "SaaS"},
    {"name": "Zoho", "url": "https://www.zoho.com/careers", "industry": "SaaS"},
    {"name": "CRED", "url": "https://cred.club/careers", "industry": "FinTech"},
    {"name": "Infosys", "url": "https://www.infosys.com/careers", "industry": "IT Services"},
    {"name": "TCS", "url": "https://www.tcs.com/careers", "industry": "IT Services"},
    {"name": "Wipro", "url": "https://www.wipro.com/careers", "industry": "IT Services"},
    {"name": "Accenture", "url": "https://www.accenture.com/careers", "industry": "IT Services"},
    {"name": "Deloitte", "url": "https://www2.deloitte.com/careers", "industry": "Consulting"},
    {"name": "IBM", "url": "https://www.ibm.com/employment", "industry": "Tech"},
    {"name": "Intel", "url": "https://jobs.intel.com", "industry": "Hardware"},
    {"name": "Nvidia", "url": "https://www.nvidia.com/en-us/about-nvidia/careers", "industry": "Hardare"},
    {"name": "AMD", "url": "https://www.amd.com/en/corporate/careers", "industry": "Hardware"},
    {"name": "Atlassian", "url": "https://www.atlassian.com/company/careers", "industry": "SaaS"},
    {"name": "Canva", "url": "https://www.canva.com/careers", "industry": "Design"},
    {"name": "Figma", "url": "https://www.figma.com/careers", "industry": "Design"},
    {"name": "Twitter", "url": "https://careers.twitter.com", "industry": "Social Media"},
    {"name": "Discord", "url": "https://discord.com/careers", "industry": "Social Media"},
]

SOURCES = [
    "Internshala", "LinkedIn Jobs", "Indeed", "Glassdoor", "Wellfound", "Naukri", "Official Careers"
]

ROLES = [
    "Software Engineering Intern", "Machine Learning Intern", "Data Science Intern",
    "Frontend Developer Intern", "Backend Developer Intern", "Full Stack Intern",
    "AI Research Intern", "Mobile App Intern", "Cybersecurity Intern",
    "Cloud Engineering Intern", "UI/UX Design Intern", "Product Management Intern",
    "DevOps Intern", "Blockchain Intern", "System Architect Intern",
    "Embedded Systems Intern", "QA Automation Intern", "FinTech Analyst Intern",
    "Computer Vision Intern", "NLP Researcher Intern"
]

LOCATIONS = [
    "Remote", "San Francisco, CA", "New York, NY", "London, UK", "Bangalore, India",
    "Hyderabad, India", "Pune, India", "Chennai, India", "Singapore", "Berlin, Germany",
    "Toronto, Canada", "Austin, TX", "Seattle, WA", "Tokyo, Japan", "Sydney, Australia"
]

SKILLS_MAP = {
    "Software Engineering Intern": ["Python", "Java", "DSA", "SQL", "Git"],
    "Machine Learning Intern": ["Python", "PyTorch", "TensorFlow", "Scikit-Learn", "Numpy"],
    "Data Science Intern": ["R", "Python", "SQL", "Pandas", "Matplotlib"],
    "Frontend Developer Intern": ["React", "HTML", "CSS", "JavaScript", "TypeScript"],
    "Backend Developer Intern": ["Node.js", "Express", "SQL", "Redis", "Docker"],
    "Full Stack Intern": ["React", "Node.js", "PostgreSQL", "JavaScript", "AWS"],
    "AI Research Intern": ["Python", "Calculus", "Probability", "Transformer Models", "RL"],
    "Mobile App Intern": ["Flutter", "Dart", "Swift", "Kotlin", "Firebase"],
    "Cybersecurity Intern": ["Penetration Testing", "Networking", "Linux", "Security+", "Cryptogrpahy"],
    "Cloud Engineering Intern": ["AWS", "Azure", "GCP", "Kubernetes", "Terraform"],
    "UI/UX Design Intern": ["Figma", "Adobe XD", "Wireframing", "User Research", "Color Theory"],
    "Product Management Intern": ["Jira", "Agile", "Market Research", "Roadmapping", "SQL"],
    "Blockchain Intern": ["Solidity", "Ethereum", "Smart Contracts", "Web3.js", "Cryptography"],
}

def generate_internships(count=1000):
    session = SessionLocal()
    # Purge existing internships
    print("Purging old internships...")
    session.query(models.Internship).delete()
    session.commit()

    print(f"Generating {count} realistic internships...")
    
    # Ensure companies are in DB
    db_companies = []
    for c_data in COMPANIES:
        comp = session.query(models.Company).filter(models.Company.name == c_data["name"]).first()
        if not comp:
            comp = models.Company(
                name=c_data["name"],
                website=c_data["url"],
                industry=c_data["industry"]
            )
            session.add(comp)
            session.commit()
            session.refresh(comp)
        db_companies.append(comp)

    for i in range(count):
        role = random.choice(ROLES)
        company = random.choice(db_companies)
        location = random.choice(LOCATIONS)
        
        is_paid = random.random() > 0.15 # 85% are paid
        stipend = random.randint(3000, 45000) if is_paid else 0
        
        requirements = SKILLS_MAP.get(role, ["Python", "DSA", "Problem Solving"])
        req_str = ", ".join(requirements)
        
        domain = "Tech"
        if "AI" in role or "Machine Learning" in role or "NLP" in role or "Vision" in role:
            domain = "AI / ML"
        elif "Data" in role:
            domain = "Data Science"
        elif "Design" in role:
            domain = "UI/UX"
        elif "Product" in role:
            domain = "Management"
        
        internship = models.Internship(
            title=role,
            company_id=company.id,
            location=location,
            duration=random.choice(["3 Months", "6 Months", "9 Months"]),
            stipend=stipend,
            requirements=req_str,
            description=f"Join {company.name} as a {role}. You will work in our {domain} team on cutting-edge projects involving {requirements[0]} and {requirements[1]}. This is a great opportunity for students looking to scale their career.",
            domain=domain,
            deadline="2026-06-30",
            is_remote=(location == "Remote"),
            apply_url=company.website,
            source=random.choice(SOURCES)
        )
        session.add(internship)
        
        if i % 100 == 0:
            print(f"Added {i} entries...")
            session.commit()

    session.commit()
    print("--- 1000+ Internship Dataset Successfully Seeded ---")
    session.close()

if __name__ == "__main__":
    generate_internships(1050)
