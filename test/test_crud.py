from test.dbfolder.database import init_db
from crud import (
    add_todo,
    get_all_todos,
    get_pending_todos,
    update_todo,
    delete_todo,
)

init_db()

print("CREATE")
todo = add_todo("Study LiveKit")
print(todo.id, todo.task, todo.status)

print("\nREAD")
todos = get_all_todos()

for t in todos:
    print(t.id, t.task, t.status)

print("\nUPDATE")

update_todo(todo.id, "Completed")

todos = get_all_todos()

for t in todos:
    print(t.id, t.task, t.status)

print("\nPENDING")

pending = get_pending_todos()

for t in pending:
    print(t.id, t.task)

print("\nDELETE")

delete_todo(todo.id)

todos = get_all_todos()

for t in todos:
    print(t.id, t.task)