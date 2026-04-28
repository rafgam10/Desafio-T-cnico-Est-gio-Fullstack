from fastapi import FastAPI

def create_app():
    
    app = FastAPI()

    
    #Importação dos Models:
    from src.settings.database import Base, engine
    from src.models.task_model import Task
    Base.metadata.create_all(bind=engine)

    #Importação dos Routes:
    from src.routes.tasks_route import task_route
    app.include_router(task_route)    
    
    return app