from fastapi import APIRouter

from app.domains.webhooks.service import WebhooksService

router = APIRouter(prefix="/webhooks", tags=["webhooks"])
service = WebhooksService()


@router.post("/telegram")
async def telegram_webhook(payload: dict) -> dict:
    return await service.handle_telegram_webhook(payload)
