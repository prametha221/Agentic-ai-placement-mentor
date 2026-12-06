from schemas import Question


questions = [

    # =========================
    # DSA
    # =========================

    Question(
        question="Which data structure is commonly used to implement recursion?",
        options=[
            "Queue",
            "Stack",
            "Array",
            "Graph"
        ],
        correct_answer="Stack",
        topic="DSA",
        difficulty="Easy"
    ),

    Question(
        question="What is the worst-case time complexity of linear search?",
        options=[
            "O(1)",
            "O(log n)",
            "O(n)",
            "O(n²)"
        ],
        correct_answer="O(n)",
        topic="DSA",
        difficulty="Easy"
    ),


    # =========================
    # DBMS
    # =========================

    Question(
        question="Which of the following is used to uniquely identify a record in a table?",
        options=[
            "Foreign Key",
            "Primary Key",
            "Index",
            "View"
        ],
        correct_answer="Primary Key",
        topic="DBMS",
        difficulty="Easy"
    ),

    Question(
        question="Which SQL command is used to add new data into a table?",
        options=[
            "ADD",
            "INSERT",
            "UPDATE",
            "CREATE"
        ],
        correct_answer="INSERT",
        topic="DBMS",
        difficulty="Easy"
    ),


    # =========================
    # OOP
    # =========================

    Question(
        question="Which OOP concept hides internal implementation details?",
        options=[
            "Inheritance",
            "Encapsulation",
            "Abstraction",
            "Polymorphism"
        ],
        correct_answer="Abstraction",
        topic="OOP",
        difficulty="Easy"
    ),

    Question(
        question="Which keyword is commonly used to create an object in Java?",
        options=[
            "class",
            "new",
            "object",
            "create"
        ],
        correct_answer="new",
        topic="OOP",
        difficulty="Easy"
    ),


    # =========================
    # OPERATING SYSTEMS
    # =========================

    Question(
        question="What is the main function of an operating system?",
        options=[
            "Design websites",
            "Manage hardware and software resources",
            "Create databases",
            "Compile programs"
        ],
        correct_answer="Manage hardware and software resources",
        topic="Operating Systems",
        difficulty="Easy"
    ),

    Question(
        question="Which of the following is an example of an operating system?",
        options=[
            "Linux",
            "Python",
            "MySQL",
            "HTML"
        ],
        correct_answer="Linux",
        topic="Operating Systems",
        difficulty="Easy"
    ),


    # =========================
    # APTITUDE
    # =========================

    Question(
        question="What is 25% of 400?",
        options=[
            "50",
            "75",
            "100",
            "125"
        ],
        correct_answer="100",
        topic="Aptitude",
        difficulty="Easy"
    ),

    Question(
        question="If 5 workers complete a job in 10 days, how many worker-days are required?",
        options=[
            "15",
            "25",
            "50",
            "100"
        ],
        correct_answer="50",
        topic="Aptitude",
        difficulty="Easy"
    )
]


def get_questions():
    return questions