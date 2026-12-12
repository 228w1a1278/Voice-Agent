from test.dbfolder.database import init_db
from crud import add_todo

init_db()

todo = add_todo("Buy milk")

print(todo.id)
print(todo.task)
print(todo.status)