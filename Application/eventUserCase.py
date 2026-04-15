from Domain.event import Evento
from Infrastructure.eventRepo import EventRepository

class EventUserCase:
     def __init__(self, repo: EventRepository):
        self.repo = repo

     def create_event(self, event: Evento):
         return self.repo.crea_evento(event)
     
     def get_evento(self, customer_id: str, device_id: str, event_type: str):
         return self.repo.get_eventos(customer_id, device_id, event_type)
     
     def get_eventos(self):
         return self.repo.get_all_eventos()