from fastapi import APIRouter
from fastapi.responses import JSONResponse
from src.schemas.task_schema import Task
from src.controllers.task_controller import TaskController
import json

task_route = APIRouter(prefix="/tasks", tags=["tasks"])
controller = TaskController()

@task_route.post("/")
async def create_task(task: Task):
    
    controller.create_task(task)
    return JSONResponse("Task crianda com sucesso", status_code=201)

@task_route.get("/")
async def lista_task():
    
    lista = controller.lista_tasks()
    return JSONResponse(lista, 200)
    
@task_route.get("/{id}")
async def get_task_by_id(id:int):
    task = controller.get_task(id)
    return JSONResponse(task, status_code=200)

@task_route.put("/{id}")
async def atualizar_task(id: int, data:dict):
    controller.atualizar_task(id, data)
    return JSONResponse("Atualizado com sucesso.", 200)

@task_route.patch("/{id}")
async def atualizar_status_task(id:int):
    controller.atualizar_status_task(id)
    return JSONResponse("Tarefa concluida...", 200)

@task_route.delete("/{id}")
async def deleta_task(id: int):
    controller.deleta_task(id)
    return JSONResponse("Tarefa deletada...", 200)