import typer
from rich.console import Console
from rich.table import Table
from database import read_todos, write_todos

app = typer.Typer()
console = Console()

@app.command()
def add(task: str):
    """Add a new to-do item."""
    todos = read_todos()
    todos.append({"task": task, "completed": False})
    write_todos(todos)
    console.print(f"Added new to-do: '{task}'")

@app.command()
def ls():
    """List all to-do items."""
    todos = read_todos()
    if not todos:
        console.print("No to-do items yet!")
        return

    table = Table(title="To-Do List")
    table.add_column("ID", style="cyan")
    table.add_column("Task", style="magenta")
    table.add_column("Status", style="green")

    for i, todo in enumerate(todos):
        status = "✅" if todo["completed"] else "❌"
        table.add_row(str(i + 1), todo["task"], status)

    console.print(table)

@app.command()
def update(todo_id: int, new_task: str):
    """Update a to-do item."""
    todos = read_todos()
    if 0 < todo_id <= len(todos):
        todos[todo_id - 1]["task"] = new_task
        write_todos(todos)
        console.print(f"Updated to-do #{todo_id} to: '{new_task}'")
    else:
        console.print(f"Invalid to-do ID: {todo_id}")

@app.command()
def complete(todo_id: int):
    """Mark a to-do item as complete."""
    todos = read_todos()
    if 0 < todo_id <= len(todos):
        todos[todo_id - 1]["completed"] = True
        write_todos(todos)
        console.print(f"Completed to-do #{todo_id}: '{todos[todo_id - 1]['task']}'")
    else:
        console.print(f"Invalid to-do ID: {todo_id}")

@app.command()
def remove(todo_id: int):
    """Remove a to-do item."""
    todos = read_todos()
    if 0 < todo_id <= len(todos):
        removed_todo = todos.pop(todo_id - 1)
        write_todos(todos)
        console.print(f"Removed to-do #{todo_id}: '{removed_todo['task']}'")
    else:
        console.print(f"Invalid to-do ID: {todo_id}")

if __name__ == "__main__":
    app()
