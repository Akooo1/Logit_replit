from fastapi import HTTPException, status

from app.domains.vehicles.repository import VehiclesRepository


class VehiclesService:
    def __init__(self) -> None:
        self.repo = VehiclesRepository()

    def create_vehicle(self, current_user: dict, plate_number: str, truck_type: str, max_weight: float) -> dict:
        if current_user["role"] != "CARRIER":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only carriers can add vehicles")
        return self.repo.create_vehicle(current_user["id"], plate_number, truck_type, max_weight)

    def list_my_vehicles(self, current_user: dict) -> list[dict]:
        if current_user["role"] != "CARRIER":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only carriers can view vehicles")
        return self.repo.list_by_carrier(current_user["id"])
