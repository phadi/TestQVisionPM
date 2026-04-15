import sqlite3
from datetime import datetime, timedelta
from Infrastructure.consulta import *
from Domain.event import *

class databaseService:

    async def conectar():
        # Conexion a la base de datos
        conn = await sqlite3.connect('dbHTQA_SQLite')
        cursor = conn.cursor
        return conn,cursor
    
    async def crea_tablas():
        conn,cursor = await databaseService.conectar()
        await cursor.execute(Consulta.CREATE_METADATA)
        await cursor.execute(Consulta.CREATE_EVENTOS)
        conn.commit()

    async def insert_metadata(metadata: Metadata):
        conn,cursor = databaseService.conectar()
        await cursor.execute(Consulta.INSERT_METADATA, (metadata.site, metadata.ip))
        conn.commit()
        
    async def insert_evento(evento: Evento):
        conn,cursor = await databaseService.conectar()
        await cursor.execute(Consulta.INSERT_EVENTO, (evento.source, evento.customer_id, evento.device_id, evento.event_type, evento.occurred_at, evento.metric_value, evento.metadata.id))
        conn.commit()

    async def consulta_evento(customer_id: str, device_id: str, event_type: str):
        conn,cursor = await databaseService.conectar()
        five_min_ago = datetime.utcnow() - timedelta(minutes=5)
        await cursor.execute(Consulta.BUSCA_EVENTOS, (customer_id, device_id, event_type, five_min_ago))
        return conn.fetchall()
    
    async def get_eventos():
        conn,cursor = await databaseService.conectar()
        await cursor.execute(Consulta.BUSCA_EVENTOS_TOTAL)
        return conn.fetchall()
        



    
    

