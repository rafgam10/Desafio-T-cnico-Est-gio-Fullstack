from src.models.task_model import Task
from src.settings.database import session

import json

class TaskController:
    
    def create_task(self, task: dict):
        task = Task(
            title=task.title,
            description=task.description,
            completed=task.completed
        )
        session.add(task)
        session.commit()
    
    def lista_tasks(self):
        tasks = session.query(Task).all()
        return [task._format_respose() for task in tasks]
    
    def get_task(self, id: int):
        task = session.query(Task).filter(Task.id == id).first()
        return task._format_respose()
        
    def atualizar_task(self, id: int, data: dict):
        task = session.query(Task).filter(Task.id == id).first()
        task.title = data.get("title")
        task.description = data.get("description")
        task.completed = data.get("completed")
        session.commit()
    
    def atualizar_status_task(self, id: int):
        task = session.query(Task).filter(Task.id == id).first()
        if task.completed == False: task.completed = True
        session.commit()
        
    def deleta_task(self, id: int):
        task = session.query(Task).filter(Task.id == id).first()
        session.delete(task)
        session.commit()
        
