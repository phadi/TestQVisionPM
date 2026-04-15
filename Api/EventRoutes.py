from fastapi import APIRouter
from Domain.event import Evento
from Infrastructure.eventRepo import EventRepository
from Application.eventUserCase import EventUserCase

router = APIRouter()
event_repo = EventRepository()
event_use_case = EventUserCase(event_repo)

@router.post("/", response_model=Evento)
def create_event(event: Evento):
    return event_use_case.create_event(event)

@router.get("/{customer_id, device_id, event_type}")
def get_events(customer_id: str, device_id: str, event_type: str):
    return event_use_case.get_evento(customer_id, device_id, event_type)

@router.get("/")
def get_all_events():
    return event_use_case.get_eventos()