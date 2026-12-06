# ============================================================
# AGENT ORCHESTRATOR
# ============================================================

from agents.planning_agent import generate_plan
from agents.practice_agent import get_adaptive_question
from agents.progress_agent import calculate_progress, get_progress_status

class AgentOrchestrator:
    """
    Coordinates the execution of specialized agents.

    Current workflow:

    Assessment Agent
          ↓
    Planning Agent
          ↓
    Practice Agent

    The output of one agent is used as the
    input/context for the next agent.
    """

    def __init__(self):
        self.workflow_state = "STARTED"
        self.agent_history = []

    # ========================================================
    # RECORD AGENT COMPLETION
    # ========================================================

    def record_agent_completion(self, agent_name):
        """Record that an agent has completed its task."""

        self.agent_history.append(agent_name)

    # ========================================================
    # ASSESSMENT → PLANNING
    # ========================================================

    def trigger_planning_agent(
        self,
        weak_areas,
        strong_areas
    ):
        """
        Automatically trigger the Planning Agent
        after the Assessment Agent completes.
        """

        # Assessment Agent has completed its analysis
        self.workflow_state = "ASSESSMENT_COMPLETED"

        self.record_agent_completion(
            "Assessment Agent"
        )

        # Automatically trigger Planning Agent
        self.workflow_state = "PLANNING_AGENT_TRIGGERED"

        study_plan = generate_plan(
            weak_areas,
            strong_areas
        )

        # Planning Agent completed
        self.record_agent_completion(
            "Planning Agent"
        )

        self.workflow_state = "PLANNING_COMPLETED"

        return {
            "triggered_agent": "Planning Agent",
            "study_plan": study_plan,
            "workflow_state": self.workflow_state,
            "agent_history": self.agent_history
        }

    # ========================================================
    # PLANNING → PRACTICE
    # ========================================================

    def trigger_practice_agent(
        self,
        study_plan
    ):
        """
        Automatically trigger the Practice Agent
        after the Planning Agent generates a study plan.

        The first study task provides the topic and
        difficulty for the Practice Agent.
        """

        # Planning Agent has completed
        self.workflow_state = "PLANNING_COMPLETED"

        # Check whether the plan contains tasks
        if not study_plan:

            self.workflow_state = "NO_PRACTICE_TASK"

            return {
                "triggered_agent": None,
                "topic": None,
                "difficulty": None,
                "question": None,
                "workflow_state": self.workflow_state,
                "agent_history": self.agent_history
            }

        # Take the first task from the generated plan
        first_task = study_plan[0]

        topic = first_task["subject"]
        difficulty = first_task["difficulty"]

        # Automatically trigger Practice Agent
        self.workflow_state = "PRACTICE_AGENT_TRIGGERED"

        question = get_adaptive_question(
            topic,
            difficulty
        )

        # Check whether a matching question exists
        if not question:

            self.workflow_state = "PRACTICE_QUESTION_NOT_FOUND"

            return {
                "triggered_agent": "Practice Agent",
                "topic": topic,
                "difficulty": difficulty,
                "question": None,
                "workflow_state": self.workflow_state,
                "agent_history": self.agent_history
            }

        # Practice Agent successfully generated a question
        self.record_agent_completion(
            "Practice Agent"
        )

        self.workflow_state = "PRACTICE_READY"

        return {
            "triggered_agent": "Practice Agent",
            "topic": question.topic,
            "difficulty": question.difficulty,
            "question": question.question,
            "options": question.options,
            "workflow_state": self.workflow_state,
            "agent_history": self.agent_history
        }

    # ========================================================
    # PRACTICE / TASK COMPLETION → PROGRESS
    # ========================================================

    def trigger_progress_agent(
        self,
        completed_tasks,
        total_tasks
    ):
        """
        Automatically trigger the Progress Agent
        when a study task is completed.
        """

        # Practice / study task completion event
        self.workflow_state = "PRACTICE_COMPLETED"

        # Automatically trigger Progress Agent
        self.workflow_state = "PROGRESS_AGENT_TRIGGERED"

        progress_percentage = calculate_progress(
            completed_tasks,
            total_tasks
        )

        status = get_progress_status(
            progress_percentage
        )

        # Progress Agent completed
        self.record_agent_completion(
            "Progress Agent"
        )

        self.workflow_state = "PROGRESS_COMPLETED"

        return {
            "triggered_agent": "Progress Agent",
            "completed_tasks": completed_tasks,
            "total_tasks": total_tasks,
            "progress_percentage": progress_percentage,
            "status": status,
            "workflow_state": self.workflow_state,
            "agent_history": self.agent_history
        }

    # ========================================================
    # PROGRESS → REPLANNING
    # ========================================================

    def trigger_replanning_agent(
        self,
        weak_areas,
        strong_areas,
        progress_percentage
    ):
        """
        Automatically trigger the Planning Agent again
        when student progress is below the target level.
        """

        # ---------------------------------------------
        # CHECK PROGRESS CONDITION
        # ---------------------------------------------

        if progress_percentage >= 50:

            self.workflow_state = "PROGRESS_SUFFICIENT"

            return {
                "replanning_triggered": False,
                "triggered_agent": None,
                "study_plan": [],
                "workflow_state": self.workflow_state,
                "agent_history": self.agent_history
            }

        # ---------------------------------------------
        # TRIGGER REPLANNING
        # ---------------------------------------------

        self.workflow_state = "REPLANNING_AGENT_TRIGGERED"

        revised_plan = generate_plan(
            weak_areas,
            strong_areas
        )

        # Planning Agent completed another cycle
        self.record_agent_completion(
            "Planning Agent - Replanning"
        )

        self.workflow_state = "REPLANNING_COMPLETED"

        return {
            "replanning_triggered": True,
            "triggered_agent": "Planning Agent - Replanning",
            "study_plan": revised_plan,
            "workflow_state": self.workflow_state,
            "agent_history": self.agent_history
        }
    
    # ========================================================
    # WORKFLOW STATUS
    # ========================================================

    def get_workflow_status(self):
        """Return the current agent workflow status."""

        return {
            "workflow_state": self.workflow_state,
            "agent_history": self.agent_history
        }