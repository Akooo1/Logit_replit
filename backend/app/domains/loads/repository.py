from app.core.store import db, new_id, utcnow


class LoadsRepository:
    def list_loads(self) -> list[dict]:
        return db["loads"]

    def create_load(
        self,
        shipper_id: str,
        origin_city: str,
        destination_city: str,
        cargo_type: str,
        required_truck_type: str,
        weight: float,
        price_offered: float,
        exact_pickup_address: str,
    ) -> dict:
        load = {
            "id": new_id(),
            "shipper_id": shipper_id,
            "origin_city": origin_city,
            "destination_city": destination_city,
            "cargo_type": cargo_type,
            "required_truck_type": required_truck_type,
            "weight": weight,
            "price_offered": price_offered,
            "exact_pickup_address": exact_pickup_address,
            "status": "PENDING",
            "created_at": utcnow(),
            "updated_at": utcnow(),
        }
        db["loads"].append(load)
        return load

    def get_load(self, load_id: str) -> dict | None:
        return next((l for l in db["loads"] if l["id"] == load_id), None)

    def update_load_status(self, load_id: str, new_status: str) -> dict:
        load = self.get_load(load_id)
        load["status"] = new_status
        load["updated_at"] = utcnow()
        return load

    def get_profile(self, user_id: str) -> dict | None:
        return next((p for p in db["profiles"] if p["user_id"] == user_id), None)

    def get_user(self, user_id: str) -> dict | None:
        return next((u for u in db["users"] if u["id"] == user_id), None)

    def list_vehicles(self, carrier_id: str) -> list[dict]:
        return [v for v in db["vehicles"] if v["carrier_id"] == carrier_id]
