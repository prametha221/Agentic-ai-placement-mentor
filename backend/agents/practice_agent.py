from schemas import Question


# =================================================
# PRACTICE QUESTION BANK
# =================================================

practice_questions = [

    # =============================================
    # DSA - EASY
    # =============================================

    Question(
        question="Which data structure follows the FIFO principle?",
        options=["Stack", "Queue", "Tree", "Graph"],
        correct_answer="Queue",
        topic="DSA",
        difficulty="Easy"
    ),

    Question(
        question="Which data structure is used to store elements in a hierarchical form?",
        options=["Array", "Tree", "Stack", "Queue"],
        correct_answer="Tree",
        topic="DSA",
        difficulty="Easy"
    ),


    # =============================================
    # DSA - MEDIUM
    # =============================================

    Question(
        question="What is the time complexity of Binary Search?",
        options=["O(n)", "O(log n)", "O(n²)", "O(1)"],
        correct_answer="O(log n)",
        topic="DSA",
        difficulty="Medium"
    ),

    Question(
        question="Which algorithm is commonly used to find the shortest path in a graph with non-negative weights?",
        options=[
            "Dijkstra's Algorithm",
            "Binary Search",
            "Quick Sort",
            "Linear Search"
        ],
        correct_answer="Dijkstra's Algorithm",
        topic="DSA",
        difficulty="Medium"
    ),


    # =============================================
    # DSA - HARD
    # =============================================

    Question(
        question="Which traversal of a Binary Search Tree produces values in sorted order?",
        options=[
            "Preorder",
            "Inorder",
            "Postorder",
            "Level Order"
        ],
        correct_answer="Inorder",
        topic="DSA",
        difficulty="Hard"
    ),

    Question(
        question="What is the worst-case time complexity of Merge Sort?",
        options=["O(n)", "O(log n)", "O(n log n)", "O(n²)"],
        correct_answer="O(n log n)",
        topic="DSA",
        difficulty="Hard"
    ),


    # =============================================
    # DBMS - EASY
    # =============================================

    Question(
        question="What does SQL stand for?",
        options=[
            "Structured Query Language",
            "Simple Query Language",
            "Sequential Query Language",
            "System Query Language"
        ],
        correct_answer="Structured Query Language",
        topic="DBMS",
        difficulty="Easy"
    ),

    Question(
        question="Which SQL command is used to remove records from a table?",
        options=["DELETE", "REMOVE", "DROP", "CLEAR"],
        correct_answer="DELETE",
        topic="DBMS",
        difficulty="Easy"
    ),


    # =============================================
    # DBMS - MEDIUM
    # =============================================

    Question(
        question="Which normal form removes transitive dependency?",
        options=["1NF", "2NF", "3NF", "BCNF"],
        correct_answer="3NF",
        topic="DBMS",
        difficulty="Medium"
    ),

    Question(
        question="Which SQL clause is used to filter records?",
        options=["WHERE", "ORDER BY", "GROUP BY", "SELECT"],
        correct_answer="WHERE",
        topic="DBMS",
        difficulty="Medium"
    ),


    # =============================================
    # DBMS - HARD
    # =============================================

    Question(
        question="Which property ensures that a transaction is completed fully or not executed at all?",
        options=[
            "Atomicity",
            "Consistency",
            "Isolation",
            "Durability"
        ],
        correct_answer="Atomicity",
        topic="DBMS",
        difficulty="Hard"
    ),

    Question(
        question="Which type of join returns only matching rows from both tables?",
        options=[
            "INNER JOIN",
            "LEFT JOIN",
            "RIGHT JOIN",
            "FULL OUTER JOIN"
        ],
        correct_answer="INNER JOIN",
        topic="DBMS",
        difficulty="Hard"
    ),


    # =============================================
    # OOP - EASY
    # =============================================

    Question(
        question="Which OOP concept combines data and methods into a single unit?",
        options=[
            "Encapsulation",
            "Inheritance",
            "Polymorphism",
            "Abstraction"
        ],
        correct_answer="Encapsulation",
        topic="OOP",
        difficulty="Easy"
    ),

    Question(
        question="Which of the following represents an object?",
        options=[
            "Instance of a class",
            "Function",
            "Loop",
            "Database"
        ],
        correct_answer="Instance of a class",
        topic="OOP",
        difficulty="Easy"
    ),


    # =============================================
    # OOP - MEDIUM
    # =============================================

    Question(
        question="What is method overriding?",
        options=[
            "Redefining a parent class method in a child class",
            "Using multiple constructors",
            "Deleting a method",
            "Calling a static method"
        ],
        correct_answer="Redefining a parent class method in a child class",
        topic="OOP",
        difficulty="Medium"
    ),

    Question(
        question="Which concept allows one interface to have multiple implementations?",
        options=[
            "Polymorphism",
            "Encapsulation",
            "Constructor",
            "Inheritance"
        ],
        correct_answer="Polymorphism",
        topic="OOP",
        difficulty="Medium"
    ),


    # =============================================
    # OOP - HARD
    # =============================================

    Question(
        question="Which relationship represents a strong ownership relationship between objects?",
        options=[
            "Composition",
            "Association",
            "Inheritance",
            "Polymorphism"
        ],
        correct_answer="Composition",
        topic="OOP",
        difficulty="Hard"
    ),


    # =============================================
    # OPERATING SYSTEMS - EASY
    # =============================================

    Question(
        question="Which component manages computer hardware resources?",
        options=[
            "Operating System",
            "Compiler",
            "Database",
            "Browser"
        ],
        correct_answer="Operating System",
        topic="Operating Systems",
        difficulty="Easy"
    ),

    Question(
        question="Which of the following is responsible for managing running programs?",
        options=[
            "Operating System",
            "Text Editor",
            "HTML",
            "Database"
        ],
        correct_answer="Operating System",
        topic="Operating Systems",
        difficulty="Easy"
    ),


    # =============================================
    # OPERATING SYSTEMS - MEDIUM
    # =============================================

    Question(
        question="Which scheduling algorithm selects the process with the smallest execution time?",
        options=[
            "SJF",
            "FCFS",
            "Round Robin",
            "Priority Scheduling"
        ],
        correct_answer="SJF",
        topic="Operating Systems",
        difficulty="Medium"
    ),

    Question(
        question="What is a process?",
        options=[
            "A program currently being executed",
            "A computer virus",
            "A storage device",
            "A programming language"
        ],
        correct_answer="A program currently being executed",
        topic="Operating Systems",
        difficulty="Medium"
    ),


    # =============================================
    # OPERATING SYSTEMS - HARD
    # =============================================

    Question(
        question="Which condition is NOT one of the Coffman conditions for deadlock?",
        options=[
            "Mutual Exclusion",
            "Circular Wait",
            "Preemption",
            "Hold and Wait"
        ],
        correct_answer="Preemption",
        topic="Operating Systems",
        difficulty="Hard"
    ),


    # =============================================
    # APTITUDE - EASY
    # =============================================

    Question(
        question="What is 15% of 200?",
        options=["20", "30", "40", "50"],
        correct_answer="30",
        topic="Aptitude",
        difficulty="Easy"
    ),

    Question(
        question="What is the average of 10, 20 and 30?",
        options=["15", "20", "25", "30"],
        correct_answer="20",
        topic="Aptitude",
        difficulty="Easy"
    ),


    # =============================================
    # APTITUDE - MEDIUM
    # =============================================

    Question(
        question="A car travels 120 km in 2 hours. What is its speed?",
        options=[
            "40 km/h",
            "50 km/h",
            "60 km/h",
            "80 km/h"
        ],
        correct_answer="60 km/h",
        topic="Aptitude",
        difficulty="Medium"
    ),

    Question(
        question="If the ratio of two numbers is 2:3 and their sum is 25, what is the smaller number?",
        options=["8", "10", "12", "15"],
        correct_answer="10",
        topic="Aptitude",
        difficulty="Medium"
    ),


    # =============================================
    # APTITUDE - HARD
    # =============================================

    Question(
        question="If a number is increased by 20% and then decreased by 20%, what is the overall result?",
        options=[
            "No change",
            "4% increase",
            "4% decrease",
            "20% decrease"
        ],
        correct_answer="4% decrease",
        topic="Aptitude",
        difficulty="Hard"
    )
]


# =================================================
# GET ALL PRACTICE QUESTIONS
# =================================================

def get_practice_questions():
    return practice_questions


# =================================================
# GET ADAPTIVE QUESTION
# =================================================

def get_adaptive_question(topic, difficulty):

    matching_questions = [

        question

        for question in practice_questions

        if (
            question.topic.lower() == topic.lower()
            and
            question.difficulty.lower() == difficulty.lower()
        )
    ]


    # Return an exact topic + difficulty match
    if matching_questions:

        return matching_questions[0]


    # If exact difficulty does not exist,
    # return any available question for that topic
    for question in practice_questions:

        if question.topic.lower() == topic.lower():

            return question


    return None


# =================================================
# GET NEXT DIFFICULTY
# =================================================

def get_next_difficulty(
    current_difficulty,
    is_correct
):

    difficulty_order = [

        "Easy",

        "Medium",

        "Hard"
    ]


    current_index = difficulty_order.index(
        current_difficulty
    )


    if is_correct:

        if current_index < len(difficulty_order) - 1:

            return difficulty_order[
                current_index + 1
            ]

        return "Hard"


    else:

        if current_index > 0:

            return difficulty_order[
                current_index - 1
            ]

        return "Easy"