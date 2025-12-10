from fastapi import APIRouter, HTTPException, status
from beanie import PydanticObjectId
from database.connection import Database
from models.events import Event
from typing import List

event_router = APIRouter()
event_database = Database(Event)

@event_router.get("/", response_model=List[Event])
async def get_all_events():
    return await event_database.get_all()

@event_router.post("/")
async def create_event(event: Event):
    await event_database.save(event)
    return {"message": "Event created successfully"}

@event_router.put("/{id}")
async def update_event(id: PydanticObjectId, event: Event):
    updated = await event_database.update(id, event)
    if not updated:
        raise HTTPException(status_code=404, detail="Event not found")
    return updated

@event_router.delete("/{id}")
async def delete_event(id: PydanticObjectId):
    success = await event_database.delete(id)
    if not success:
        raise HTTPException(status_code=404, detail="Event not found")
    return {"message": "Event deleted successfully"}
