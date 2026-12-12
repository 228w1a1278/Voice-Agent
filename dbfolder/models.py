from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from test.dbfolder.database import Base 

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    task = Column(String, nullable=False)
    status = Column(String, default="Pending")
    created_at = Column(DateTime, default=datetime.utcnow)