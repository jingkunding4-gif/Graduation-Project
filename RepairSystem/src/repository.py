import os
from .interfaces import IRequestRepository
from .models import RepairRequest, Status

class FileRequestRepository(IRequestRepository):
    def __init__(self, filepath: str):
        self.filepath = filepath
        # Ensure directory exists
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

    def get_all(self):
        if not os.path.exists(self.filepath):
            return []
        requests = []
        with open(self.filepath, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip(): continue
                rid, name, desc, status = line.strip().split('|')
                requests.append(RepairRequest(int(rid), name, desc, Status(status)))
        return requests

    def save(self, requests):
        with open(self.filepath, 'w', encoding='utf-8') as f:
            for r in requests:
                f.write(f"{r.request_id}|{r.equipment_name}|{r.description}|{r.status.value}\n")