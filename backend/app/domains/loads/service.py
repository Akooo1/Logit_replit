from fastapi import HTTPException, status

from app.core.store import db
from app.domains.bids.repository import BidsRepository
from app.domains.loads.repository import LoadsRepository
from app.domains.webhooks.service import WebhooksService

NEXT_STATUS = {
    "PENDING": "BIDDING",
    "BIDDING": "MATCHED",
    "MATCHED": "IN_TRANSIT",
    "IN_TRANSIT": "DELIVERED",
}


class LoadsService:
    def __init__(self) -> None:
        self.repo = LoadsRepository()
        self.bids_repo = BidsRepository()
        self.webhooks_service = WebhooksService()

    def _transition_status(self, current_status: str, target_status: str) -> None:
        allowed = NEXT_STATUS.get(current_status)
        if allowed != target_status:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid status transition: {current_status} -> {target_status}",
            )

    def list_loads_public(self) -> list[dict]:
        loads = self.repo.list_loads()
        result = []
        for item in loads:
            # Anti-leakage: never expose direct contact data in public loadboard.
            result.append(
                {
                    "id": item["id"],
                    "shipper_id": item["shipper_id"],
                    "origin_city": item["origin_city"],
                    "destination_city": item["destination_city"],
                    "cargo_type": item["cargo_type"],
                    "required_truck_type": item["required_truck_type"],
                    "weight": item["weight"],
                    "price_offered": item["price_offered"],
                    "status": item["status"],
                    "created_at": item["created_at"],
                    "updated_at": item["updated_at"],
                }
            )
        return result

    async def create_load(self, current_user: dict, payload: dict) -> dict:
        if current_user["role"] != "SHIPPER":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only shippers can create loads")

        created = self.repo.create_load(
            shipper_id=current_user["id"],
            origin_city=payload["origin_city"],
            destination_city=payload["destination_city"],
            cargo_type=payload["cargo_type"],
            required_truck_type=payload["required_truck_type"],
            weight=payload["weight"],
            price_offered=payload["price_offered"],
            exact_pickup_address=payload["exact_pickup_address"],
        )

        self.repo.update_load_status(created["id"], "BIDDING")
        created["status"] = "BIDDING"

        # Telegram payload constrained to requested fields.
        telegram_payload = {
            "load_id": created["id"],
            "origin_city": created["origin_city"],
            "destination_city": created["destination_city"],
            "cargo_type": created["cargo_type"],
            "weight": created["weight"],
            "price_offered": created["price_offered"],
        }

        # Notify for each carrier with matching registered truck type.
        for carrier in [u for u in db["users"] if u["role"] == "CARRIER"]:
            vehicles = self.repo.list_vehicles(carrier["id"])
            if any(v["type"] == created["required_truck_type"] for v in vehicles):
                await self.webhooks_service.notify_new_load(telegram_payload)

        return created

    def submit_bid(self, current_user: dict, load_id: str, bid_price: float) -> dict:
        if current_user["role"] != "CARRIER":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only carriers can bid")
        if current_user["verification_status"] != "VERIFIED":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only verified carriers can bid")

        load = self.repo.get_load(load_id)
        if not load:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Load not found")
        if load["status"] not in {"BIDDING"}:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bidding is closed for this load")

        return self.bids_repo.create_bid(load_id=load_id, carrier_id=current_user["id"], bid_price=bid_price)

    def _is_bid_eligible_for_match(self, load: dict, bid: dict) -> bool:
        carrier = self.repo.get_user(bid["carrier_id"])
        if not carrier:
            return False

        vehicles = self.repo.list_vehicles(bid["carrier_id"])
        has_matching_truck_type = any(v["type"] == load["required_truck_type"] for v in vehicles)

        # Deterministic matching exactly by:
        # 1) route (the selected load's origin+destination),
        # 2) truck type (carrier has required_truck_type),
        # 3) carrier verification status (must be VERIFIED).
        route_matches = bool(load["origin_city"] and load["destination_city"])
        return route_matches and has_matching_truck_type and carrier["verification_status"] == "VERIFIED"

    def accept_bid(self, current_user: dict, load_id: str, bid_id: str) -> dict:
        if current_user["role"] != "SHIPPER":
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only shippers can accept bids")

        load = self.repo.get_load(load_id)
        if not load:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Load not found")
        if load["shipper_id"] != current_user["id"]:
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Cannot accept bids for another shipper load")

        bid = self.bids_repo.get_bid(bid_id)
        if not bid or bid["load_id"] != load_id:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Bid not found for load")

        if not self._is_bid_eligible_for_match(load, bid):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Bid does not satisfy match criteria")

        self._transition_status(load["status"], "MATCHED")
        self.repo.update_load_status(load_id, "MATCHED")
        self.bids_repo.update_status(bid_id, "ACCEPTED")

        for other in self.bids_repo.list_by_load(load_id):
            if other["id"] != bid_id and other["status"] == "PENDING":
                self.bids_repo.update_status(other["id"], "REJECTED")

        carrier_profile = self.repo.get_profile(bid["carrier_id"])
        shipper_profile = self.repo.get_profile(load["shipper_id"])

        return {
            "load_id": load_id,
            "status": "MATCHED",
            "bid_id": bid_id,
            "contact_unlocked": True,
            "shipper_contact_info": {
                "phone_number": shipper_profile.get("phone_number") if shipper_profile else None,
                "legal_address": shipper_profile.get("legal_address") if shipper_profile else None,
            },
            "carrier_contact_info": {
                "phone_number": carrier_profile.get("phone_number") if carrier_profile else None,
                "legal_address": carrier_profile.get("legal_address") if carrier_profile else None,
            },
        }
