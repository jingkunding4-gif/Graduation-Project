import unittest
from src.service import RepairService
from src.models import RepairRequest, Status

class MockRepository:
    def __init__(self): self.data = []
    def get_all(self): return self.data
    def save(self, data): self.data = data

class TestRepairService(unittest.TestCase):
    def setUp(self):
        self.repo = MockRepository()
        self.service = RepairService(self.repo)

    def test_id_generation(self):
        self.service.create_request("Laptop", "Battery issue")
        req2 = self.service.create_request("Monitor", "No signal")
        self.assertEqual(req2.request_id, 2)

    def test_update_closed_request_fails(self):
        self.repo.data = [RepairRequest(1, "PC", "Broken", Status.CLOSED)]
        with self.assertRaises(ValueError):
            self.service.update_status(1, Status.FIXED)

if __name__ == '__main__':
    unittest.main()