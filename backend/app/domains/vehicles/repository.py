from app.core.store import db, new_id, utcnow


class VehiclesRepository:
    def create_vehicle(self, carrier_id: str, plate_number: str, truck_type: str, max_weight: float) -> dict:
        vehicle = {
            "id": new_id(),
            "carrier_id": carrier_id,
            "plate_number": plate_number,
            "type": truck_type,
            "max_weight": max_weight,
            "created_at": utcnow(),
            "updated_at": utcnow(),
        }
        db["vehicles"].append(vehicle)
        return vehicle

    def list_by_carrier(self, carrier_id: str) -> list[dict]:
        return [v for v in db["vehicles"] if v["carrier_id"] == carrier_id]
