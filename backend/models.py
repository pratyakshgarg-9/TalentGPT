from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from pgvector.sqlalchemy import Vector  # pgvector support
import datetime

Base = declarative_base()

class Candidate(Base):
    __tablename__ = "candidates"
    
    id = Column(Integer, primary_key=True)
    full_name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True)
    bio = Column(Text)
    github_url = Column(String(255))
    linkedin_url = Column(String(255))
    
    # 1536 is standard for Gemini/OpenAI embeddings
    resume_vector = Column(Vector(1536)) 
    
    # Relationships
    verified_skills = relationship("VerifiedSkill", back_populates="candidate")

class Skill(Base):
    __tablename__ = "skills"
    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True) # e.g., "Python", "DSA"

class VerifiedSkill(Base):
    __tablename__ = "verified_skills"
    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    skill_id = Column(Integer, ForeignKey("skills.id"))
    score = Column(Float)  # Result from the micro-quiz (0.0 to 1.0)
    is_verified = Column(Boolean, default=False)
    last_tested = Column(DateTime, default=datetime.datetime.utcnow)

    candidate = relationship("Candidate", back_populates="verified_skills")

class JobPosting(Base):
    __tablename__ = "job_postings"
    id = Column(Integer, primary_key=True)
    company_name = Column(String(255))
    requirement_prompt = Column(Text) # The raw prompt HR wrote
    embedding = Column(Vector(1536)) # Vectorized requirements

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True)
    candidate_id = Column(Integer, ForeignKey("candidates.id"))
    job_id = Column(Integer, ForeignKey("job_postings.id"))
    match_score = Column(Float)
    
    # THE SECOND CHANCE FLAG
    is_near_miss = Column(Boolean, default=False) 
    ai_summary = Column(Text) # AI-generated blurb: "Why this person fits"