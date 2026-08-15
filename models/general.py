from enum import Enum

from pydantic import BaseModel


class Tags(Enum):
	todos = "todos"

class ErrorResponse(BaseModel):
	message: str
