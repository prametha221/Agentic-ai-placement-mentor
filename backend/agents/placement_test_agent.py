from schemas import Question


# =================================================
# PLACEMENT TEST QUESTION BANK
# =================================================

placement_test_questions = [

    # =============================================
    # DSA
    # =============================================

    Question(
        question="Which data structure is most suitable for implementing a priority queue?",
        options=[
            "Heap",
            "Stack",
            "Queue",
            "Linked List"
        ],
        correct_answer="Heap",
        topic="DSA",
        difficulty="Medium"
    ),

    Question(
        question="What is the worst-case time complexity of searching in a balanced Binary Search Tree?",
        options=[
            "O(1)",
            "O(log n)",
            "O(n)",
            "O(n log n)"
        ],
        correct_answer="O(log n)",
        topic="DSA",
        difficulty="Medium"
    ),

    Question(
        question="Which algorithm is commonly used for minimum spanning trees?",
        options=[
            "Kruskal's Algorithm",
            "Binary Search",
            "Quick Sort",
            "Linear Search"
        ],
        correct_answer="Kruskal's Algorithm",
        topic="DSA",
        difficulty="Hard"
    ),


    # =============================================
    # DBMS
    # =============================================

    Question(
        question="Which SQL command is used to modify existing records?",
        options=[
            "UPDATE",
            "ALTER",
            "INSERT",
            "CREATE"
        ],
        correct_answer="UPDATE",
        topic="DBMS",
        difficulty="Easy"
    ),

    Question(
        question="What is the purpose of a foreign key?",
        options=[
            "To uniquely identify a row",
            "To establish a relationship between tables",
            "To delete duplicate records",
            "To sort table data"
        ],
        correct_answer="To establish a relationship between tables",
        topic="DBMS",
        difficulty="Medium"
    ),

    Question(
        question="Which ACID property ensures that concurrent transactions do not interfere with each other?",
        options=[
            "Atomicity",
            "Consistency",
            "Isolation",
            "Durability"
        ],
        correct_answer="Isolation",
        topic="DBMS",
        difficulty="Hard"
    ),


    # =============================================
    # OOP
    # =============================================

    Question(
        question="What is a constructor?",
        options=[
            "A special method used to initialize objects",
            "A method used to delete objects",
            "A database command",
            "A loop structure"
        ],
        correct_answer="A special method used to initialize objects",
        topic="OOP",
        difficulty="Easy"
    ),

    Question(
        question="Which concept allows a child class to acquire properties of a parent class?",
        options=[
            "Inheritance",
            "Encapsulation",
            "Abstraction",
            "Composition"
        ],
        correct_answer="Inheritance",
        topic="OOP",
        difficulty="Medium"
    ),

    Question(
        question="What is runtime polymorphism commonly achieved through?",
        options=[
            "Method overriding",
            "Method overloading",
            "Encapsulation",
            "Constructors"
        ],
        correct_answer="Method overriding",
        topic="OOP",
        difficulty="Hard"
    ),


    # =============================================
    # OPERATING SYSTEMS
    # =============================================

    Question(
        question="Which memory management technique divides memory into fixed-size blocks?",
        options=[
            "Paging",
            "Segmentation",
            "Swapping",
            "Compaction"
        ],
        correct_answer="Paging",
        topic="Operating Systems",
        difficulty="Medium"
    ),

    Question(
        question="What is context switching?",
        options=[
            "Switching CPU execution from one process to another",
            "Deleting a process",
            "Restarting the computer",
            "Allocating disk space"
        ],
        correct_answer="Switching CPU execution from one process to another",
        topic="Operating Systems",
        difficulty="Medium"
    ),

    Question(
        question="Which scheduling algorithm may cause starvation?",
        options=[
            "Priority Scheduling",
            "Round Robin",
            "FCFS",
            "FIFO"
        ],
        correct_answer="Priority Scheduling",
        topic="Operating Systems",
        difficulty="Hard"
    ),


    # =============================================
    # APTITUDE
    # =============================================

    Question(
        question="A product costs ₹800 and is sold at a 25% profit. What is the selling price?",
        options=[
            "₹900",
            "₹950",
            "₹1000",
            "₹1100"
        ],
        correct_answer="₹1000",
        topic="Aptitude",
        difficulty="Easy"
    ),

    Question(
        question="If the simple interest on ₹1000 for 2 years is ₹200, what is the annual interest rate?",
        options=[
            "5%",
            "10%",
            "15%",
            "20%"
        ],
        correct_answer="10%",
        topic="Aptitude",
        difficulty="Medium"
    ),

    Question(
        question="A can complete a task in 10 days and B can complete it in 15 days. How many days will they take together?",
        options=[
            "5 days",
            "6 days",
            "8 days",
            "12 days"
        ],
        correct_answer="6 days",
        topic="Aptitude",
        difficulty="Hard"
    )
]


# =================================================
# GET PLACEMENT TEST QUESTIONS
# =================================================

def get_placement_test_questions():

    return placement_test_questions