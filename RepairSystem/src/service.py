from .models import RepairRequest, Status
from .interfaces import IRequestRepository

class RepairService:
    def __init__(self, repository: IRequestRepository):
        self.repository = repository

    def create_request(self, eq_name: str, desc: str):
        requests = self.repository.get_all()
        new_id = max([r.request_id for r in requests], default=0) + 1
        new_req = RepairRequest(new_id, eq_name, desc)
        requests.append(new_req)
        self.repository.save(requests)
        return new_req

    def update_status(self, request_id: int, new_status: Status):
        requests = self.repository.get_all()
        found = False
        for r in requests:
            if r.request_id == request_id:
                if r.status == Status.CLOSED:
                    raise ValueError("Cannot modify a closed request.")
                r.status = new_status
                found = True
                break
        
        if found:
            self.repository.save(requests)
            return True
        return False