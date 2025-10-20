from fastapi import APIRouter, Path, HTTPException, status
from model import Todo, TodoItem, TodoItems
from typing import List, Dict, Any

todo_router = APIRouter()
todo_list: List[Todo] = []

@todo_router.get("/todo", response_model=TodoItems)
async def retrieve_todos() -> Dict[str, List[Dict[str, Any]]]:
    todos_data = [todo.dict() for todo in todo_list]
    return {"todos": todos_data}

@todo_router.post("/todo", status_code=201)
async def add_todo(todo: Todo) -> dict:
    todo_list.append(todo)
    return {"message": "Todo added successfully"}

@todo_router.get("/todo/{todo_id}")
async def get_single_todo(todo_id: int = Path(..., title="The ID of the todo to retrieve.")) -> Dict[str, Any]:
    for todo in todo_list:
        if todo.id == todo_id:
            return {"todo": todo.dict()}
    raise HTTPException( status_code=status.HTTP_404_NOT_FOUND,
    detail="Todo with supplied ID doesn't exist",
    )

@todo_router.put("/todo/{todo_id}")
async def update_todo(todo_data: Todo, todo_id: int = Path(..., title="The ID of the todo to update.")) -> dict:
    for index, todo in enumerate(todo_list):
        if todo.id == todo_id:
            todo_list[index] = todo_data
            return {"message": "Todo updated successfully"}
    raise HTTPException( status_code=status.HTTP_404_NOT_FOUND,
    detail="Todo with supplied ID doesn't exist",
    )

@todo_router.delete("/todo/{todo_id}")
async def delete_single_todo(todo_id: int = Path(..., title="The ID of the todo to delete.")) -> dict:
    for index, todo in enumerate(todo_list):
        if todo.id == todo_id:
            todo_list.pop(index)
            return {"message": "Todo deleted successfully"}
    raise HTTPException( status_code=status.HTTP_404_NOT_FOUND,
    detail="Todo with supplied ID doesn't exist",
    )
