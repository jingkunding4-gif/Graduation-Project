from abc import ABC, abstractmethod
from typing import List
from .models import RepairRequest

class IRequestRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[RepairRequest]:
        pass

    @abstractmethod
    def save(self, requests: List[RepairRequest]):
        pass