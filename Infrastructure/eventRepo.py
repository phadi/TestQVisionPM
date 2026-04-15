from Domain.event import Evento
from Infrastructure.databaseSQLite import *
import logging

class EventRepository:
    def __init__():
        databaseService.crea_tablas()

    async def crea_evento( evento: Evento) -> Evento:
        try:
            eventos = await databaseService.consulta_evento(evento.customer_id, evento.device_id, evento.event_type)
            if eventos is None or len(eventos) == 0:
                await databaseService.insert_evento(evento)
                
            return evento
        except:
            logging.error("error al insertar evento")
            raise
    
    async def get_eventos(customer_id: str, device_id: str, event_type: str):
        eventos = await databaseService.consulta_evento(customer_id, device_id, event_type)
        return eventos
    
    async def get_all_eventos():
        eventos = await databaseService.get_eventos()
        return eventos
    
