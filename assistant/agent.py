import ollama
import asyncio
from assistant.models import AgentDecision
from tools.task_manager import (
    add_task,
    list_tasks,
    complete_task,
    delete_task
)
from tools.research import research_topic
def choose_action(user_request: str) -> AgentDecision:
    prompt = f"""
You are the decision-making system of a personal AI assistant.
Choose exactly one action from:
answer, add_task, list_tasks, complete_task, delete_task, research.
IMPORTANT RULES:
1. ADD TASK:
   If the user wants to add a task:
   - action = "add_task"
   - input = only the task title
   - task_id = null
2. LIST TASKS:
   If the user wants to see tasks:
   - action = "list_tasks"
   - input = ""
   - task_id = null
3. COMPLETE TASK:
   If the user wants to complete a task:
   - action = "complete_task"
   - Extract the numerical task ID.
   - Put that number in task_id as an integer.
   - input = ""
4. DELETE TASK:
   If the user wants to delete a task:
   - action = "delete_task"
   - Extract the numerical task ID.
   - Put that number in task_id as an integer.
   - input = ""
5. RESEARCH:
   - action = "research"
   - input = the research topic
   - task_id = null
6. GENERAL QUESTIONS:
   - action = "answer"
   - input = the complete question
   - task_id = null
Examples:
User: Complete task 10
Output: {{"action": "complete_task", "input": "", "task_id": 10}}
User: Delete task 8
Output: {{"action": "delete_task", "input": "", "task_id": 8}}
User: Add learning Python
Output: {{"action": "add_task", "input": "learning Python", "task_id": null}}
User: Show my tasks
Output: {{"action": "list_tasks", "input": "", "task_id": null}}
User request: {user_request}
"""
    response = ollama.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        format=AgentDecision.model_json_schema(),
        options={"temperature": 0}
    )
    result = response["message"]["content"]
    return AgentDecision.model_validate_json(result)
def execute_action(decision: AgentDecision):
    if decision.action == "add_task":
        task = add_task(decision.input)
        return f"Task added successfully: {task.title}"
    elif decision.action == "list_tasks":
        tasks = list_tasks()
        if not tasks:
            return "No tasks found."
        output = []
        for task in tasks:
            status = "Completed" if task["completed"] else "Pending"
            output.append(
                f'{task["id"]}. {task["title"]} - {status}'
            )
        return "\n".join(output)
    elif decision.action == "complete_task":
        if decision.task_id is None:
            return "Please provide a valid task ID."
        task = complete_task(decision.task_id)
        if task:
            return f"Task completed: {task['title']}"
        return "Task not found."
    elif decision.action == "delete_task":
        if decision.task_id is None:
            return "Please provide a valid task ID."
        confirmation = input(
            f"Are you sure you want to delete task {decision.task_id}? (yes/no): "
        )
        if confirmation.lower().strip() != "yes":
            return "Deletion cancelled."
        result = delete_task(decision.task_id)
        if result:
            return "Task deleted successfully."
        return "Task not found."
    elif decision.action == "research":
        results = asyncio.run(
            research_topic(decision.input)
        )
        return "\n".join(results)
    elif decision.action == "answer":
        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": decision.input
                }
            ]
        )
        return response["message"]["content"]
    return "Unknown action."