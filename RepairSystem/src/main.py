from .repository import FileRequestRepository
from .service import RepairService
from .models import Status

def start_app():
    repo = FileRequestRepository("data/requests.txt")
    service = RepairService(repo)

    while True:
        print("\n=== Equipment Repair Information System ===")
        print("1. Create New Repair Request")
        print("2. View All Requests")
        print("3. Update Request Status")
        print("0. Exit")
        
        choice = input("Select an option: ")

        if choice == '1':
            name = input("Equipment Name: ")
            desc = input("Fault Description: ")
            service.create_request(name, desc)
            print(">> [SUCCESS] Request registered.")
        
        elif choice == '2':
            items = repo.get_all()
            if not items:
                print(">> No records found.")
            else:
                print(f"{'ID':<5} | {'Equipment':<15} | {'Status':<12} | {'Description'}")
                print("-" * 50)
                for r in items:
                    print(f"{r.request_id:<5} | {r.equipment_name:<15} | {r.status.value:<12} | {r.description}")
        
        elif choice == '3':
            try:
                rid = int(input("Enter Request ID to update: "))
                print("New Status: 1.New  2.In Progress  3.Fixed  4.Closed")
                s_map = {"1": Status.NEW, "2": Status.IN_PROGRESS, "3": Status.FIXED, "4": Status.CLOSED}
                s_choice = input("Choice: ")
                if s_choice in s_map:
                    service.update_status(rid, s_map[s_choice])
                    print(">> [SUCCESS] Status updated.")
                else:
                    print(">> Invalid choice.")
            except Exception as e:
                print(f">> [ERROR] {e}")

        elif choice == '0':
            print("Exiting system. Goodbye!")
            break