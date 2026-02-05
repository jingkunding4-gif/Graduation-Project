from dataclasses import dataclass
from enum import Enum

class Status(Enum):
    NEW = "New"
    IN_PROGRESS = "In Progress"
    FIXED = "Fixed"
    CLOSED = "Closed"

@dataclass
class RepairRequest:
    request_id: int
    equipment_name: str
    description: str
    status: Status = Status.NEW