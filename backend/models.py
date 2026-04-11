from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="student")  # student | admin
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    profile = relationship("StudentProfile", back_populates="user", uselist=False)
    applications = relationship("Application", back_populates="student")
    recommendation_logs = relationship("RecommendationLog", back_populates="user")


class StudentProfile(Base):
    __tablename__ = "student_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    full_name = Column(String, default="")
    university = Column(String, default="")
    degree = Column(String, default="")
    cgpa = Column(Float, default=0.0)
    skills = Column(Text, default="")          # comma-separated: "Python,ML,SQL"
    interests = Column(Text, default="")       # comma-separated
    preferred_domain = Column(String, default="")
    preferred_location = Column(String, default="")
    resume_path = Column(String, default="")
    resume_skills = Column(Text, default="")   # extracted by NLP
    bio = Column(Text, default="")
    is_verified = Column(Boolean, default=False)
    verified_badge = Column(String, default="") # e.g. "verified-expert"
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", back_populates="profile")


class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    industry = Column(String, default="")
    website = Column(String, default="")
    logo_url = Column(String, default="")
    description = Column(Text, default="")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    internships = relationship("Internship", back_populates="company")


class Internship(Base):
    __tablename__ = "internships"

    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("companies.id"))
    title = Column(String, nullable=False)
    domain = Column(String, default="")        # e.g. "Data Science"
    description = Column(Text, default="")
    requirements = Column(Text, default="")    # skills required (comma-sep)
    location = Column(String, default="")
    stipend = Column(Integer, default=0)       # monthly in currency
    duration = Column(String, default="")      # e.g. "3 months"
    is_remote = Column(Boolean, default=False)
    is_stipend = Column(Boolean, default=True)
    apply_url = Column(String, default="") # IMPORTANT: Real external URL
    source = Column(String, default="Direct") # LinkedIn | Internshala | Indeed
    is_approved = Column(Boolean, default=True)
    deadline = Column(String, default="")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    company = relationship("Company", back_populates="internships")
    applications = relationship("Application", back_populates="internship")


class Application(Base):
    __tablename__ = "applications"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    internship_id = Column(Integer, ForeignKey("internships.id"))
    status = Column(String, default="applied")  # applied | shortlisted | rejected | accepted
    applied_at = Column(DateTime(timezone=True), server_default=func.now())
    cover_letter = Column(Text, default="")

    student = relationship("User", back_populates="applications")
    internship = relationship("Internship", back_populates="applications")


class RecommendationLog(Base):
    __tablename__ = "recommendation_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    internship_id = Column(Integer, ForeignKey("internships.id"))
    score = Column(Float, default=0.0)
    method = Column(String, default="hybrid")  # content | collab | hybrid
    logged_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="recommendation_logs")


class InteractionLog(Base):
    __tablename__ = "interaction_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    internship_id = Column(Integer, ForeignKey("internships.id"), nullable=True)
    event = Column(String, default="click")       # click | view | apply | time_spent
    value = Column(Float, default=1.0)            # e.g. seconds for time_spent
    domain = Column(String, default="")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="interactions")


class SkillGraph(Base):
    __tablename__ = "skill_graph"

    id = Column(Integer, primary_key=True, index=True)
    skill_from = Column(String, nullable=False, index=True)
    skill_to = Column(String, nullable=False, index=True)
    strength = Column(Float, default=0.5)         # 0.0–1.0 relationship strength
    category = Column(String, default="")


class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    role = Column(String, default="user")          # user | assistant
    content = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="chat_messages")


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), index=True)
    type = Column(String, default="info")          # info | internship | skill | course
    title = Column(String, nullable=False)
    message = Column(Text, default="")
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="notifications")


class UserCourse(Base):
    __tablename__ = "user_courses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    course_title = Column(String, nullable=False)
    platform = Column(String, default="")        # Coursera | Udemy | edX
    status = Column(String, default="ongoing")   # ongoing | completed | verified
    certificate_path = Column(String, default="")# Path to uploaded PDF/Image
    completed_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", backref="courses")


class UserGamification(Base):
    __tablename__ = "user_gamification"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), unique=True)
    xp = Column(Integer, default=0)
    level = Column(Integer, default=1)
    badges = Column(Text, default="")              # comma-separated badge names
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    user = relationship("User", backref="gamification")
