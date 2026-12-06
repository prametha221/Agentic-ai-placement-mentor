from sqlalchemy import Column, Integer, String, Float, DateTime, Boolean
from sqlalchemy.sql import func

from database import Base
from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Boolean
)


# -------------------------------------------------
# STUDENT
# -------------------------------------------------

class Student(Base):

    __tablename__ = "students"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String,
        nullable=False
    )

    email = Column(
        String,
        unique=True,
        index=True,
        nullable=False
    )

    password_hash = Column(
        String,
        nullable=False
    )

    target_role = Column(
        String,
        default="Software Developer"
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

# -------------------------------------------------
# ASSESSMENT
# -------------------------------------------------

class Assessment(Base):

    __tablename__ = "assessments"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        nullable=False,
        index=True
    )

    dsa_score = Column(
        Float,
        default=0
    )

    dbms_score = Column(
        Float,
        default=0
    )

    oop_score = Column(
        Float,
        default=0
    )

    os_score = Column(
        Float,
        default=0
    )

    aptitude_score = Column(
        Float,
        default=0
    )

    overall_score = Column(
        Float,
        default=0
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# -------------------------------------------------
# PROGRESS
# -------------------------------------------------

class Progress(Base):

    __tablename__ = "progress"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        nullable=False,
        index=True
    )

    completed_tasks = Column(
        Integer,
        default=0
    )

    total_tasks = Column(
        Integer,
        default=0
    )

    progress_percentage = Column(
        Float,
        default=0
    )

    status = Column(String)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# -------------------------------------------------
# TEST ATTEMPTS
# -------------------------------------------------

class TestAttempt(Base):

    __tablename__ = "test_attempts"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        nullable=False,
        index=True
    )

    score = Column(
        Float,
        default=0
    )

    total_questions = Column(
        Integer,
        default=0
    )

    percentage = Column(
        Float,
        default=0
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )


# -------------------------------------------------
# STUDY TASK
# -------------------------------------------------

class StudyTask(Base):

    __tablename__ = "study_tasks"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    student_id = Column(
        Integer,
        nullable=False,
        index=True
    )

    day = Column(
        String,
        nullable=False
    )

    subject = Column(
        String,
        nullable=False
    )

    task = Column(
        String,
        nullable=False
    )

    difficulty = Column(
        String,
        default="Medium"
    )

    hours = Column(
        Float,
        default=1
    )

    completed = Column(
        Boolean,
        default=False
    )

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )