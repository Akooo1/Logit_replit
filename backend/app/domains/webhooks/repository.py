from app.core.store import db


class WebhooksRepository:
    def list_carriers(self) -> list[dict]:
        return [u for u in db["users"] if u["role"] == "CARRIER"]
