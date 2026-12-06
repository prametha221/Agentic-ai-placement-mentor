from pydantic import BaseModel
from typing import List, Dict


# -------------------------------------------------
# STUDENT SCHEMAS
# -------------------------------------------------

class StudentCreate(BaseModel):

    name: str

    email: str

    target_role: str = "Software Developer"


class StudentResponse(BaseModel):

    id: int

    name: str

    email: str

    target_role: str

    class Config:
        from_attributes = True
# -------------------------------------------------
# AUTHENTICATION SCHEMAS
# -------------------------------------------------

class StudentRegister(BaseModel):

    name: str

    email: str

    password: str

    target_role: str = "Software Developer"


class StudentLogin(BaseModel):

    email: str

    password: str


# -------------------------------------------------
# QUESTION SCHEMA
# -------------------------------------------------

class Question(BaseModel):

    question: str

    options: List[str]

    correct_answer: str

    topic: str

    difficulty: str = "Easy"


# -------------------------------------------------
# ASSESSMENT SCHEMAS
# -------------------------------------------------

class AssessmentRequest(BaseModel):

    student_name: str

    answers: List[str]


class AssessmentResult(BaseModel):

    student_name: str

    score: int

    total_questions: int

    strong_areas: List[str]

    weak_areas: List[str]

    recommendation: str


class ScoreAssessmentRequest(BaseModel):

    student_id: int

    scores: Dict[str, float]


# -------------------------------------------------
# PROGRESS SCHEMA
# -------------------------------------------------

class ProgressRequest(BaseModel):

    student_id: int

    completed_tasks: int

    total_tasks: int


# -------------------------------------------------
# STUDY TASK SCHEMAS
# -------------------------------------------------

class StudyTaskCreate(BaseModel):

    student_id: int

    day: str

    subject: str

    task: str

    difficulty: str = "Medium"

    hours: float = 1


class StudyTaskCompleteRequest(BaseModel):

    completed: bool


# -------------------------------------------------
# PRACTICE SCHEMAS
# -------------------------------------------------

class PracticeAnswerRequest(BaseModel):

    student_id: int

    question_index: int

    answer: str

# -------------------------
# TEST SCHEMAS
# -------------------------

class TestSubmitRequest(BaseModel):

    student_id: int

    answers: List[str]


# -------------------------
# STUDY TASK SCHEMAS
# -------------------------

class StudyTaskCompleteRequest(BaseModel):

    completed: bool
