from pydantic import BaseModel
from typing import Optional
from datetime import date

class Metadata(BaseModel):
    id: int
    site: str
    ip: str

    #constructor
    def __init__(self, site, ip):
        self.site = site
        self.ip = ip

class Evento(BaseModel):
    id: int
    source: str
    customer_id: str
    device_id: str
    event_type: str
    occurred_at: date
    metric_value: Optional[int] = 0
    metadata: Metadata

    #constructor
    def __init__(self, id, source, customer_id, event_type, occurred_at, metric_value, metadata):
        self.id = id
        self.source = source
        self.customer_id = customer_id
        self.event_type = event_type
        self.occurred_at = occurred_at
        self.metric_value = metric_value
        self.metadata = metadata