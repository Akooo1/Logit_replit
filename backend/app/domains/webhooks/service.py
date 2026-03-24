import httpx

from app.core.config import settings
from app.domains.webhooks.repository import WebhooksRepository


class WebhooksService:
    def __init__(self) -> None:
        self.repo = WebhooksRepository()

    async def notify_new_load(self, load_payload: dict) -> None:
        if not settings.telegram_bot_webhook_url:
            return

        async with httpx.AsyncClient(timeout=5.0) as client:
            await client.post(settings.telegram_bot_webhook_url, json=load_payload)

    async def handle_telegram_webhook(self, payload: dict) -> dict:
        return {"ok": True, "received": payload}
