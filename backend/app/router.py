from fastapi import APIRouter

from app.domains.auth.controller import router as auth_router
from app.domains.bids.controller import router as bids_router
from app.domains.loads.controller import router as loads_router
from app.domains.vehicles.controller import router as vehicles_router
from app.domains.webhooks.controller import router as webhooks_router

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(auth_router)
api_router.include_router(loads_router)
api_router.include_router(bids_router)
api_router.include_router(vehicles_router)
api_router.include_router(webhooks_router)
