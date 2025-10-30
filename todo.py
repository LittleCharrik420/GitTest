from fastapi import APIRouter, Path, HTTPException, status, Request, Depends
from model import Todo, TodoItem, TodoItems
from typing import List, Dict, Any
from fastapi.templating import Jinja2Templates

todo_router = APIRouter()
todo_list: List[Todo] = []

templates = Jinja2Templates(directory="templates/")


@todo_router.get("/todo")
async def retrieve_todos(request: Request):
    return templates.TemplateResponse("todo.html", {
        "request": request,
        "todos": todo_list
    })


@todo_router.post("/todo")
async def add_todo(request: Request):
    form_data = await request.form()
    item = form_data.get("item")
    
    if not item:
        return templates.TemplateResponse("todo.html", {
            "request": request,
            "todos": todo_list,
            "error": "Поле задачи не может быть пустым"
        })
    

    todo_id = len(todo_list) + 1  
    new_todo = Todo(id=todo_id, item=item)
    todo_list.append(new_todo)
    
    return templates.TemplateResponse("todo.html", {
        "request": request,
        "todos": todo_list
    })

@todo_router.get("/todo/{todo_id}")
async def get_single_todo(request: Request, todo_id: int = Path(..., title="The ID of the todo to retrieve.")):
    for todo in todo_list:
        if todo.id == todo_id:
            return templates.TemplateResponse("todo.html", {
                "request": request,
                "todo": todo
            })
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo with supplied ID doesn't exist",
    )

@todo_router.get("/api/todo", response_model=TodoItems)
async def retrieve_todos_api() -> Dict[str, List[Dict[str, Any]]]:
    todos_data = [{"item": todo.item} for todo in todo_list]
    return {"todos": todos_data}

@todo_router.post("/api/todo", status_code=201)
async def add_todo_api(todo: Todo) -> dict:
    if not todo.id:
        todo.id = len(todo_list) + 1
    todo_list.append(todo)
    return {"message": "Todo added successfully"}

@todo_router.put("/todo/{todo_id}")
async def update_todo(todo_data: TodoItem, todo_id: int = Path(..., title="The ID of the todo to update.")) -> dict:
    for index, todo in enumerate(todo_list):
        if todo.id == todo_id:
            todo_list[index].item = todo_data.item
            return {"message": "Todo updated successfully"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo with supplied ID doesn't exist",
    )

@todo_router.delete("/todo/{todo_id}")
async def delete_single_todo(todo_id: int = Path(..., title="The ID of the todo to delete.")) -> dict:
    for index, todo in enumerate(todo_list):
        if todo.id == todo_id:
            todo_list.pop(index)
            for i, remaining_todo in enumerate(todo_list, 1):
                remaining_todo.id = i
            return {"message": "Todo deleted successfully"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Todo with supplied ID doesn't exist",
    )
