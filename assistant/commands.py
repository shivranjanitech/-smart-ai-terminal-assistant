import typer
import asyncio

from assistant.agent import choose_action, execute_action
from assistant.ai_service import generate_response
from tools.task_manager import add_task, list_tasks, complete_task, delete_task
from assistant.core import Assistant
from assistant.models import UserQuery
from tools.research import research_topic

app = typer.Typer()

assistant = Assistant("Smart Assistant")


@app.callback()
def main():
    pass


@app.command()
def ask(question: str):
    response = generate_response(question)
    print(response)



@app.command()
def research(topic: str):
    results = asyncio.run(research_topic(topic))

    print("\nResearch Results:")

    for result in results:
        print(result)

@app.command()
def add(title: str):
    task = add_task(title)
    print(f"Task added: {task.title} (ID: {task.id})")


@app.command()
def list():
    tasks = list_tasks()

    if not tasks:
        print("No tasks found.")
        return

    print("\nYour Tasks:")

    for task in tasks:
        status = "Completed" if task["completed"] else "Pending"
        print(f'{task["id"]}. {task["title"]} - {status}')


@app.command()
def complete(task_id: int):
    task = complete_task(task_id)

    if task is None:
        print("Task not found.")
    else:
        print(f"Task completed: {task['title']}")

@app.command()
def delete(task_id: int):
    result = delete_task(task_id)

    if result:
        print(f"Task {task_id} deleted successfully.")
    else:
        print("Task not found.")


@app.command()
def run(request: str):
    print("\nThinking...")

    decision = choose_action(request)

    print(f"\nSelected action: {decision.action}")

    result = execute_action(decision)

    print("\nResult:")
    print(result)