from test.dbfolder.database import SessionLocal
from test.dbfolder.models import Todo


# ---------------- CREATE ---------------- #

def add_todo(task: str):
    db = SessionLocal()

    try:
        todo = Todo(task=task)

        db.add(todo)
        db.commit()
        db.refresh(todo)

        return todo

    finally:
        db.close()


# ---------------- READ ---------------- #

def get_all_todos():
    db = SessionLocal()

    try:
        return db.query(Todo).all()

    finally:
        db.close()


def get_pending_todos():
    db = SessionLocal()

    try:
        return (
            db.query(Todo)
            .filter(Todo.status == "Pending")
            .all()
        )

    finally:
        db.close()


# ---------------- UPDATE ---------------- #

def update_todo(todo_id: int, status: str):

    db = SessionLocal()

    try:
        todo = db.query(Todo).filter(Todo.id == todo_id).first()

        if not todo:
            return None

        todo.status = status

        db.commit()
        db.refresh(todo)

        return todo

    finally:
        db.close()


# ---------------- DELETE ---------------- #

def delete_todo(todo_id: int):

    db = SessionLocal()

    try:

        todo = db.query(Todo).filter(Todo.id == todo_id).first()

        if not todo:
            return False

        db.delete(todo)

        db.commit()

        return True

    finally:
        db.close()