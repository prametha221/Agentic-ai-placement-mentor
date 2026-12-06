from fastapi import FastAPI, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from passlib.context import CryptContext
from database import Base, engine, get_db

from agents.placement_test_agent import (
    get_placement_test_questions
)

from models import (
    Student,
    Assessment,
    Progress,
    TestAttempt,
    StudyTask
)

from schemas import (
    StudentCreate,
    StudentResponse,
    StudentRegister,
    StudentLogin,
    ScoreAssessmentRequest,
    ProgressRequest,
    PracticeAnswerRequest,
    TestSubmitRequest,
    StudyTaskCompleteRequest
)


from agents.assessment_agent import get_questions

from agents.planning_agent import generate_plan
from agents.orchestrator import AgentOrchestrator
from agents.progress_agent import (
    calculate_progress,
    get_progress_status
)

from agents.practice_agent import (
    get_practice_questions,
    get_adaptive_question,
    get_next_difficulty
)
# -------------------------------------------------
# PASSWORD HASHING
# -------------------------------------------------

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# -------------------------------------------------
# CREATE DATABASE TABLES
# -------------------------------------------------

Base.metadata.create_all(bind=engine)


# -------------------------------------------------
# CREATE FASTAPI APPLICATION
# -------------------------------------------------

app = FastAPI(
    title="Agentic AI Placement Mentor",
    version="0.1.0"
)


# -------------------------------------------------
# CORS
# -------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------------------------------
# HOME
# -------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Agentic AI Placement Mentor API is running"
    }
# -------------------------------------------------
# REGISTER
# -------------------------------------------------

@app.post(
    "/api/auth/register",
    response_model=StudentResponse
)
def register_student(
    student: StudentRegister,
    db: Session = Depends(get_db)
):

    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    hashed_password = pwd_context.hash(
        student.password
    )

    new_student = Student(

        name=student.name,

        email=student.email,

        password_hash=hashed_password,

        target_role=student.target_role
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student
# -------------------------------------------------
# LOGIN
# -------------------------------------------------

@app.post("/api/auth/login")
def login_student(
    student: StudentLogin,
    db: Session = Depends(get_db)
):

    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if not existing_student:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    password_valid = pwd_context.verify(

        student.password,

        existing_student.password_hash
    )

    if not password_valid:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    return {

        "message": "Login successful",

        "student": {

            "id": existing_student.id,

            "name": existing_student.name,

            "email": existing_student.email,

            "target_role": existing_student.target_role
        }
    }

# -------------------------------------------------
# STUDENT APIs
# -------------------------------------------------

@app.post(
    "/api/students",
    response_model=StudentResponse
)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    existing_student = db.query(Student).filter(
        Student.email == student.email
    ).first()

    if existing_student:

        raise HTTPException(
            status_code=400,
            detail="Student email already exists"
        )

    new_student = Student(

        name=student.name,

        email=student.email,

        target_role=student.target_role
    )

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student


@app.get(
    "/api/student/{student_id}",
    response_model=StudentResponse
)
def get_student(
    student_id: int,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# -------------------------------------------------
# ASSESSMENT QUESTIONS
# -------------------------------------------------

@app.get("/assessment/questions")
def assessment_questions():

    return get_questions()


# -------------------------------------------------
# ASSESSMENT
# -------------------------------------------------

@app.post("/api/assessment")
def submit_assessment(
    request: ScoreAssessmentRequest,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == request.student_id
    ).first()

    if not student:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    scores = request.scores


    # ---------------------------------------------
    # GET SUBJECT SCORES
    # ---------------------------------------------

    dsa_score = scores.get(
        "DSA",
        0
    )

    dbms_score = scores.get(
        "DBMS",
        0
    )

    oop_score = scores.get(
        "OOP",
        0
    )

    os_score = scores.get(
        "Operating Systems",
        0
    )

    aptitude_score = scores.get(
        "Aptitude",
        0
    )


    # ---------------------------------------------
    # CALCULATE OVERALL SCORE
    # ---------------------------------------------

    score_values = list(
        scores.values()
    )

    overall_score = 0

    if score_values:

        overall_score = (
            sum(score_values)
            /
            len(score_values)
        )


    # ---------------------------------------------
    # SAVE ASSESSMENT
    # ---------------------------------------------

    assessment = Assessment(

        student_id=request.student_id,

        dsa_score=dsa_score,

        dbms_score=dbms_score,

        oop_score=oop_score,

        os_score=os_score,

        aptitude_score=aptitude_score,

        overall_score=overall_score
    )

    db.add(assessment)

    db.commit()


    # ---------------------------------------------
    # ANALYZE PERFORMANCE
    # ---------------------------------------------

    strong_areas = []

    weak_areas = []

    moderate_areas = []


    for topic, score in scores.items():

        if score >= 70:

            strong_areas.append(
                topic
            )

        elif score < 50:

            weak_areas.append(
                topic
            )

        else:

            moderate_areas.append(
                topic
            )


    # ---------------------------------------------
    # RECOMMENDATION
    # ---------------------------------------------

    if weak_areas:

        recommendation = (
            "Focus more on: "
            +
            ", ".join(weak_areas)
        )

    else:

        recommendation = (
            "Good performance. "
            "Continue advanced practice."
        )


    return {

        "student_id": request.student_id,

        "scores": scores,

        "overall_score": round(
            overall_score,
            2
        ),

        "strong_areas": strong_areas,

        "weak_areas": weak_areas,

        "moderate_areas": moderate_areas,

        "recommendation": recommendation
    }


# -------------------------------------------------
# STUDY PLAN
# -------------------------------------------------

@app.post("/api/study-plan")
def create_study_plan(
    request: ScoreAssessmentRequest,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == request.student_id
    ).first()

    if not student:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )


    strong_areas = []

    weak_areas = []


    for topic, score in request.scores.items():

        if score >= 70:

            strong_areas.append(
                topic
            )

        elif score < 50:

            weak_areas.append(
                topic
            )


    plan = generate_plan(

        weak_areas,

        strong_areas
    )


    return {

        "student_id": request.student_id,

        "weak_areas": weak_areas,

        "strong_areas": strong_areas,

        "study_plan": plan
    }


# -------------------------------------------------
# MANUAL PROGRESS
# -------------------------------------------------

@app.post("/api/progress")
def student_progress(
    request: ProgressRequest,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == request.student_id
    ).first()

    if not student:

        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )


    progress_percentage = calculate_progress(

        request.completed_tasks,

        request.total_tasks
    )


    status = get_progress_status(
        progress_percentage
    )


    progress_record = Progress(

        student_id=request.student_id,

        completed_tasks=request.completed_tasks,

        total_tasks=request.total_tasks,

        progress_percentage=progress_percentage,

        status=status
    )


    db.add(progress_record)

    db.commit()


    return {

        "student_id": request.student_id,

        "completed_tasks": request.completed_tasks,

        "total_tasks": request.total_tasks,

        "progress_percentage": progress_percentage,

        "status": status
    }


# -------------------------------------------------
# NORMAL PRACTICE QUESTIONS
# -------------------------------------------------

@app.get("/api/practice")
def get_normal_practice_questions():

    questions = get_practice_questions()

    return {
        "questions": questions
    }


# -------------------------------------------------
# CHECK NORMAL PRACTICE ANSWER
# -------------------------------------------------

@app.post("/api/practice/answer")
def check_practice_answer(
    request: PracticeAnswerRequest
):

    questions = get_questions()


    if (
        request.question_index < 0
        or
        request.question_index >= len(questions)
    ):

        raise HTTPException(

            status_code=400,

            detail="Invalid question index"
        )


    question = questions[
        request.question_index
    ]


    is_correct = (

        request.answer.strip().lower()

        ==

        question.correct_answer.strip().lower()
    )


    return {

        "student_id": request.student_id,

        "question": question.question,

        "your_answer": request.answer,

        "correct_answer": question.correct_answer,

        "is_correct": is_correct,

        "explanation": (

            "Review the concept related to "

            +

            question.topic
        )
    }


# -------------------------------------------------
# PLACEMENT TEST
# -------------------------------------------------

@app.get("/api/test")
def get_placement_test():

    questions = get_placement_test_questions()

    return {

        "total_questions": len(questions),

        "questions": questions
    }


# -------------------------------------------------
# SUBMIT PLACEMENT TEST
# -------------------------------------------------

@app.post("/api/test/submit")
def submit_test(
    request: TestSubmitRequest,
    db: Session = Depends(get_db)
):

    student = db.query(Student).filter(
        Student.id == request.student_id
    ).first()


    if not student:

        raise HTTPException(

            status_code=404,

            detail="Student not found"
        )


    questions = get_placement_test_questions()


    score = 0


    for index, answer in enumerate(
        request.answers
    ):

        if index >= len(questions):

            break


        correct_answer = (
            questions[index].correct_answer
        )


        if (

            answer.strip().lower()

            ==

            correct_answer.strip().lower()

        ):

            score += 1


    total_questions = len(
        questions
    )


    percentage = (

        score
        /
        total_questions

    ) * 100


    # ---------------------------------------------
    # SAVE TEST ATTEMPT
    # ---------------------------------------------

    test_attempt = TestAttempt(

        student_id=request.student_id,

        score=score,

        total_questions=total_questions,

        percentage=percentage
    )


    db.add(test_attempt)

    db.commit()


    return {

        "student_id": request.student_id,

        "score": score,

        "total_questions": total_questions,

        "percentage": round(
            percentage,
            2
        )
    }


# -------------------------------------------------
# TEST HISTORY
# -------------------------------------------------

@app.get("/api/test/history/{student_id}")
def get_test_history(
    student_id: int,
    db: Session = Depends(get_db)
):

    attempts = db.query(
        TestAttempt
    ).filter(

        TestAttempt.student_id
        ==
        student_id

    ).all()


    return {

        "student_id": student_id,

        "attempts": attempts
    }


# -------------------------------------------------
# LATEST TEST
# -------------------------------------------------

@app.get("/api/test/latest/{student_id}")
def get_latest_test(
    student_id: int,
    db: Session = Depends(get_db)
):

    latest_test = db.query(
        TestAttempt
    ).filter(

        TestAttempt.student_id
        ==
        student_id

    ).order_by(

        TestAttempt.id.desc()

    ).first()


    if not latest_test:

        raise HTTPException(

            status_code=404,

            detail="No test attempt found"
        )


    return {

        "student_id": latest_test.student_id,

        "score": latest_test.score,

        "total_questions": (
            latest_test.total_questions
        ),

        "percentage": (
            latest_test.percentage
        )
    }


# -------------------------------------------------
# SIMPLE PLAN API
# -------------------------------------------------

@app.post("/api/plan")
def create_plan(
    weak_areas: list[str],
    strong_areas: list[str]
):

    plan = generate_plan(

        weak_areas,

        strong_areas
    )


    return {

        "study_plan": plan
    }


# -------------------------------------------------
# AUTOMATIC ASSESSMENT + STUDY PLAN
# -------------------------------------------------

@app.post("/api/assessment/plan")
def assessment_and_plan(
    request: ScoreAssessmentRequest,
    db: Session = Depends(get_db)
):

    # ---------------------------------------------
    # CHECK STUDENT
    # ---------------------------------------------

    student = db.query(Student).filter(

        Student.id == request.student_id

    ).first()


    if not student:

        raise HTTPException(

            status_code=404,

            detail="Student not found"
        )


    scores = request.scores


    # ---------------------------------------------
    # GET SUBJECT SCORES
    # ---------------------------------------------

    dsa_score = scores.get(
        "DSA",
        0
    )

    dbms_score = scores.get(
        "DBMS",
        0
    )

    oop_score = scores.get(
        "OOP",
        0
    )

    os_score = scores.get(
        "Operating Systems",
        0
    )

    aptitude_score = scores.get(
        "Aptitude",
        0
    )


    # ---------------------------------------------
    # CALCULATE OVERALL SCORE
    # ---------------------------------------------

    score_values = list(
        scores.values()
    )

    overall_score = 0

    if score_values:

        overall_score = (
            sum(score_values)
            /
            len(score_values)
        )


    # ---------------------------------------------
    # SAVE ASSESSMENT
    # ---------------------------------------------

    assessment = Assessment(

        student_id=request.student_id,

        dsa_score=dsa_score,

        dbms_score=dbms_score,

        oop_score=oop_score,

        os_score=os_score,

        aptitude_score=aptitude_score,

        overall_score=overall_score
    )

    db.add(assessment)

    db.commit()


    # --------------------------------------------
    # ANALYZE PERFORMANCE
    # ---------------------------------------------

    strong_areas = []

    weak_areas = []

    moderate_areas = []

    # ---------------------------------------------
    # ASSESSMENT AGENT ANALYSIS
    # ---------------------------------------------

    for topic, score in scores.items():

        if score >= 70:

            strong_areas.append(
                topic
            )

        elif score < 50:

            weak_areas.append(
                topic
            )

        else:

            moderate_areas.append(
                topic
            )


    # ---------------------------------------------
    # AGENT ORCHESTRATION
    # ---------------------------------------------

    orchestrator = AgentOrchestrator()

    workflow_result = orchestrator.trigger_planning_agent(
        weak_areas,
        strong_areas
    )

    study_plan = workflow_result["study_plan"]

    # -------------------------------------------------
    # AUTOMATIC PLANNING → PRACTICE TRIGGER
    # -------------------------------------------------

    practice_result = orchestrator.trigger_practice_agent(
        study_plan
    )

    # -------------------------------------------------
    # AUTOMATIC PRACTICE → PROGRESS TRIGGER
    # -------------------------------------------------

    progress_result = orchestrator.trigger_progress_agent(
        completed_tasks=0,
        total_tasks=len(study_plan)
    )

    # ---------------------------------------------
    # AUTOMATIC PROGRESS → REPLANNING TRIGGER
    # ---------------------------------------------

    
    # =============================================
    # REMOVE OLD STUDY TASKS
    # =============================================

    db.query(
        StudyTask
    ).filter(

        StudyTask.student_id
        ==
        request.student_id

    ).delete()


    # =============================================
    # SAVE NEW STUDY PLAN TASKS
    # =============================================

    for plan_task in study_plan:


        new_task = StudyTask(

            student_id=request.student_id,

            day=plan_task["day"],

            subject=plan_task["subject"],

            task=plan_task["task"],

            difficulty=plan_task["difficulty"],

            hours=plan_task["hours"],

            completed=False
        )


        db.add(
            new_task
        )


    # =============================================
    # SAVE TASKS TO DATABASE
    # =============================================

    db.commit()


    # ---------------------------------------------
    # CALCULATE OVERALL SCORE
    # ---------------------------------------------

    overall_score = 0


    if scores:

        overall_score = (

            sum(scores.values())

            /

            len(scores)

        )


    # ---------------------------------------------
    # RESPONSE
    # ---------------------------------------------

    return {

        "student_id": request.student_id,

        "overall_score": round(
            overall_score,
            2
        ),

        "strong_areas": strong_areas,

        "weak_areas": weak_areas,

        "moderate_areas": moderate_areas,

        "study_plan": study_plan,

        "agent_message": (
            "Assessment Agent completed successfully. "
            "Orchestrator automatically triggered the "
            "Planning Agent, which generated the study plan, "
            "and then automatically triggered the Practice Agent."
        ),

        "workflow": {
            "state": progress_result["workflow_state"],
            "triggered_agent": progress_result["triggered_agent"],
            "agent_history": progress_result["agent_history"]
        },

        "practice": {
            "topic": practice_result["topic"],
            "difficulty": practice_result["difficulty"],
            "question": practice_result["question"],
            "options": practice_result.get("options")
        },

        "progress": {
            "completed_tasks": progress_result["completed_tasks"],
            "total_tasks": progress_result["total_tasks"],
            "progress_percentage": progress_result["progress_percentage"],
            "status": progress_result["status"]
        }

        
    }


# -------------------------------------------------
# ADAPTIVE PRACTICE AGENT
# -------------------------------------------------

@app.get("/api/practice/adaptive")
def get_adaptive_practice_question(
    topic: str,
    difficulty: str = "Easy"
):

    question = get_adaptive_question(
        topic,
        difficulty
    )

    if not question:

        raise HTTPException(
            status_code=404,
            detail="No question found for this topic"
        )

    return {

        "agent": "Adaptive Practice Agent",

        "topic": question.topic,

        "difficulty": question.difficulty,

        "question": question.question,

        "options": question.options,

        "correct_answer": question.correct_answer
    }


# -------------------------------------------------
# CHECK ADAPTIVE PRACTICE ANSWER
# -------------------------------------------------

@app.post("/api/practice/adaptive/answer")
def check_adaptive_answer(

    topic: str,

    difficulty: str,

    answer: str
):

    question = get_adaptive_question(

        topic,

        difficulty
    )


    if not question:

        raise HTTPException(

            status_code=404,

            detail="Question not found"
        )


    is_correct = (

        answer.strip().lower()

        ==

        question.correct_answer.strip().lower()
    )


    next_difficulty = get_next_difficulty(

        difficulty,

        is_correct
    )


    return {

        "agent": "Adaptive Practice Agent",

        "topic": topic,

        "current_difficulty": difficulty,

        "your_answer": answer,

        "correct_answer": question.correct_answer,

        "is_correct": is_correct,

        "next_difficulty": next_difficulty,

        "agent_message": (

            "Correct answer! Difficulty increased."

            if is_correct

            else

            "Incorrect answer. Difficulty adjusted "
            "for better learning."
        )
    }


# -------------------------------------------------
# GET STUDY TASKS
# -------------------------------------------------

@app.get("/api/study-tasks/{student_id}")
def get_study_tasks(

    student_id: int,

    db: Session = Depends(get_db)
):

    student = db.query(
        Student
    ).filter(

        Student.id == student_id

    ).first()


    if not student:

        raise HTTPException(

            status_code=404,

            detail="Student not found"
        )


    tasks = db.query(
        StudyTask
    ).filter(

        StudyTask.student_id
        ==
        student_id

    ).all()


    return {

        "student_id": student_id,

        "tasks": tasks
    }


# -------------------------------------------------
# UPDATE STUDY TASK
# -------------------------------------------------

@app.put("/api/study-tasks/{task_id}")
def update_study_task(
    task_id: int,
    request: StudyTaskCompleteRequest,
    db: Session = Depends(get_db)
):

    # ---------------------------------------------
    # FIND STUDY TASK
    # ---------------------------------------------

    task = db.query(
        StudyTask
    ).filter(
        StudyTask.id == task_id
    ).first()

    if not task:

        raise HTTPException(
            status_code=404,
            detail="Study task not found"
        )

    # ---------------------------------------------
    # UPDATE TASK COMPLETION
    # ---------------------------------------------

    task.completed = request.completed

    db.commit()

    db.refresh(task)

    # ---------------------------------------------
    # CALCULATE ACTUAL PROGRESS
    # ---------------------------------------------

    student_tasks = db.query(
        StudyTask
    ).filter(
        StudyTask.student_id == task.student_id
    ).all()

    total_tasks = len(student_tasks)

    completed_tasks = len([
        study_task
        for study_task in student_tasks
        if study_task.completed
    ])

    # ---------------------------------------------
    # AUTOMATIC PROGRESS AGENT TRIGGER
    # ---------------------------------------------

    orchestrator = AgentOrchestrator()

    progress_result = orchestrator.trigger_progress_agent(
        completed_tasks=completed_tasks,
        total_tasks=total_tasks
    )

    # ---------------------------------------------
    # GET LATEST ASSESSMENT
    # ---------------------------------------------

    latest_assessment = db.query(
        Assessment
    ).filter(
        Assessment.student_id == task.student_id
    ).order_by(
        Assessment.id.desc()
    ).first()

    weak_areas = []
    strong_areas = []

    if latest_assessment:

        assessment_scores = {
            "DSA": latest_assessment.dsa_score,
            "DBMS": latest_assessment.dbms_score,
            "OOP": latest_assessment.oop_score,
            "Operating Systems": latest_assessment.os_score,
            "Aptitude": latest_assessment.aptitude_score
        }

        for topic, score in assessment_scores.items():

            if score >= 70:

                strong_areas.append(topic)

            elif score < 50:

                weak_areas.append(topic)

    # ---------------------------------------------
    # GET COMPLETED SUBJECTS
    # ---------------------------------------------

    completed_subjects = set([
        study_task.subject
        for study_task in student_tasks
        if study_task.completed
    ])

    # ---------------------------------------------
    # REMOVE ALREADY COMPLETED SUBJECTS
    # FROM REPLANNING INPUT
    # ---------------------------------------------

    remaining_weak_areas = [
        topic
        for topic in weak_areas
        if topic not in completed_subjects
    ]

    remaining_strong_areas = [
        topic
        for topic in strong_areas
        if topic not in completed_subjects
    ]

    # ---------------------------------------------
    # AUTOMATIC PROGRESS → REPLANNING
    # ---------------------------------------------

    replanning_result = orchestrator.trigger_replanning_agent(
        weak_areas=remaining_weak_areas,
        strong_areas=remaining_strong_areas,
        progress_percentage=progress_result["progress_percentage"]
    )

    # ---------------------------------------------
    # SAVE REVISED PLAN
    # ---------------------------------------------

    if replanning_result["replanning_triggered"]:

        revised_plan = replanning_result["study_plan"]

        # -----------------------------------------
        # REMOVE ONLY INCOMPLETE OLD TASKS
        # -----------------------------------------

        db.query(
            StudyTask
        ).filter(
            StudyTask.student_id == task.student_id,
            StudyTask.completed == False
        ).delete(
            synchronize_session=False
        )

        # -----------------------------------------
        # SAVE NEW REPLANNED TASKS
        # -----------------------------------------

        for plan_task in revised_plan:

            new_task = StudyTask(
                student_id=task.student_id,
                day=plan_task["day"],
                subject=plan_task["subject"],
                task=plan_task["task"],
                difficulty=plan_task["difficulty"],
                hours=plan_task["hours"],
                completed=False
            )

            db.add(new_task)

        # -----------------------------------------
        # COMMIT REVISED PLAN
        # -----------------------------------------

        db.commit()

    # ---------------------------------------------
    # RESPONSE
    # ---------------------------------------------

    return {

        "message": "Task updated successfully",

        "task_id": task.id,

        "completed": task.completed,

        "progress": {
            "completed_tasks": progress_result["completed_tasks"],
            "total_tasks": progress_result["total_tasks"],
            "progress_percentage": progress_result["progress_percentage"],
            "status": progress_result["status"]
        },

        "workflow": {
            "state": replanning_result["workflow_state"],
            "triggered_agent": replanning_result["triggered_agent"],
            "agent_history": replanning_result["agent_history"]
        },

        "agent_message": (
            "Study task completion detected. "
            "The Progress Agent calculated actual progress. "
            "When progress was below the target, the "
            "Planning Agent was automatically triggered "
            "to generate a revised study plan."
        ),

        "replanning": {
            "triggered": replanning_result["replanning_triggered"],
            "triggered_agent": replanning_result["triggered_agent"],
            "study_plan": replanning_result["study_plan"],
            "workflow_state": replanning_result["workflow_state"]
        }
    }



# -------------------------------------------------
# AUTOMATIC PROGRESS
# -------------------------------------------------

@app.get("/api/progress/{student_id}")
def get_automatic_progress(

    student_id: int,

    db: Session = Depends(get_db)
):

    student = db.query(
        Student
    ).filter(

        Student.id == student_id

    ).first()


    if not student:

        raise HTTPException(

            status_code=404,

            detail="Student not found"
        )


    tasks = db.query(
        StudyTask
    ).filter(

        StudyTask.student_id
        ==
        student_id

    ).all()


    total_tasks = len(
        tasks
    )


    completed_tasks = len(

        [

            task

            for task in tasks

            if task.completed

        ]

    )


    progress_percentage = 0


    if total_tasks > 0:

        progress_percentage = (

            completed_tasks
            /
            total_tasks

        ) * 100


    status = get_progress_status(
        progress_percentage
    )


    return {

        "student_id": student_id,

        "completed_tasks": completed_tasks,

        "total_tasks": total_tasks,

        "progress_percentage": round(
            progress_percentage,
            2
        ),

        "status": status
    }