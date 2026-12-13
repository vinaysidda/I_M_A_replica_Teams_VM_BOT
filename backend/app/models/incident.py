
from pydantic import BaseModel
from enum import Enum

class IncidentSeverity(str, Enum):
    CRITICAL = "CRITICAL"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"

class IncidentCreate(BaseModel):
    title: str
    description: str
    severity: IncidentSeverity


