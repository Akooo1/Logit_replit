from app.core.store import db, new_id, utcnow


class BidsRepository:
    def create_bid(self, load_id: str, carrier_id: str, bid_price: float) -> dict:
        bid = {
            "id": new_id(),
            "load_id": load_id,
            "carrier_id": carrier_id,
            "bid_price": bid_price,
            "status": "PENDING",
            "created_at": utcnow(),
            "updated_at": utcnow(),
        }
        db["bids"].append(bid)
        return bid

    def get_bid(self, bid_id: str) -> dict | None:
        return next((b for b in db["bids"] if b["id"] == bid_id), None)

    def list_by_load(self, load_id: str) -> list[dict]:
        return [b for b in db["bids"] if b["load_id"] == load_id]

    def update_status(self, bid_id: str, status_value: str) -> dict:
        bid = self.get_bid(bid_id)
        bid["status"] = status_value
        bid["updated_at"] = utcnow()
        return bid
