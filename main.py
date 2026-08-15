from typing import Annotated

from fastapi import FastAPI, Path, Query, status
from fastapi.responses import JSONResponse

from models import (
	CreateTodoRequestBody,
	CreateTodoResponse,
	ErrorResponse,
	GetAllTodoResponse,
	GetOneTodoResponse,
	Meta,
	Tags,
	Todo,
	UpdateTodoRequestBody,
	UpdateTodoResponse,
)

app = FastAPI()

todos: list[Todo] = []
next_id: int = 1

@app.get("/", tags=[Tags.todos], summary="Получение всех задач", status_code=status.HTTP_200_OK, response_model=GetAllTodoResponse)
def get_all(
	limit: Annotated[int, Query(title="Limit", ge=0)],
	offset: Annotated[int, Query(title="Offset", ge=0)],
):
	total = len(todos)
	start = min(offset, total)
	end = min(start + limit, total)

	meta = Meta(total=total, limit=limit, offset=offset)
	data = todos[start:end]

	return GetAllTodoResponse(meta=meta, data=data)

@app.get("/{id}", tags=[Tags.todos], summary="Получение задачи по id", status_code=status.HTTP_200_OK, response_model=GetOneTodoResponse, responses={status.HTTP_404_NOT_FOUND: {"model": ErrorResponse}})
def get_one(id: Annotated[int, Path(title="Id", ge=1)]):
	for todo in todos:
		if todo.id == id:
			return GetOneTodoResponse(data=todo)

	return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"message": "Задача не найдена"})

@app.post("/", tags=[Tags.todos], summary="Создание новой задачи", status_code=status.HTTP_201_CREATED, response_model=CreateTodoResponse)
def create(body: CreateTodoRequestBody):
	global next_id

	todo = Todo(id=next_id, title=body.title)
	todos.append(todo)
	next_id += 1

	return CreateTodoResponse(data=todo)

@app.put("/{id}", tags=[Tags.todos], summary="Обновление задачи по id", status_code=status.HTTP_200_OK, response_model=UpdateTodoResponse, responses={status.HTTP_404_NOT_FOUND: {"model": ErrorResponse}})
def update(id: Annotated[int, Path(title="Id", ge=1)], body: UpdateTodoRequestBody):
	for todo in todos:
		if todo.id == id:
			todo.completed = body.completed
			return UpdateTodoResponse(data=todo)

	return JSONResponse(status_code=status.HTTP_404_NOT_FOUND, content={"message": "Задача не найдена"})

@app.delete("/{id}", tags=[Tags.todos], summary="Удаление задачи по id", status_code=status.HTTP_204_NO_CONTENT)
def delete(id: Annotated[int, Path(title="Id", ge=1)]):
	for todo in todos:
		if todo.id == id:
			todos.remove(todo)
			break
