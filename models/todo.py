from pydantic import BaseModel, Field


class Todo(BaseModel):
	id: int = Field(title="Id", ge=1)
	title: str = Field(title="Title", min_length=1, max_length=256)
	completed: bool = Field(title="Completed", default=False)

class Meta(BaseModel):
	total: int = Field(title="Total")
	limit: int = Field(title="Limit")
	offset: int = Field(title="Offset")

class GetAllTodoResponse(BaseModel):
	meta: Meta = Field(title="Meta")
	data: list[Todo] = Field(title="Data")

class GetOneTodoResponse(BaseModel):
	data: Todo = Field(title="Data")

class CreateTodoRequestBody(BaseModel):
	title: str

class CreateTodoResponse(BaseModel):
	data: Todo = Field(title="Data")

class UpdateTodoRequestBody(BaseModel):
	completed: bool

class UpdateTodoResponse(BaseModel):
	data: Todo = Field(title="Data")
