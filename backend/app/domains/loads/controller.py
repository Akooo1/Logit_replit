from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.core.security import get_current_user
from app.domains.loads.service import LoadsService

router = APIRouter(prefix="/loads", tags=["loads"])
service = LoadsService()


class CreateLoadIn(BaseModel):
    origin_city: str
    destination_city: str
    cargo_type: str
    required_truck_type: str
    weight: float
    price_offered: float
    exact_pickup_address: str


class BidIn(BaseModel):
    load_id: str
    bid_price: float


class AcceptBidIn(BaseModel):
    load_id: str
    bid_id: str


@router.get("")
def get_loads_public() -> list[dict]:
    return service.list_loads_public()


@router.post("")
async def create_load(payload: CreateLoadIn, current_user: dict = Depends(get_current_user)) -> dict:
    return await service.create_load(current_user=current_user, payload=payload.model_dump())


@router.post("/bid")
def bid_on_load(payload: BidIn, current_user: dict = Depends(get_current_user)) -> dict:
    return service.submit_bid(current_user=current_user, load_id=payload.load_id, bid_price=payload.bid_price)


@router.patch("/accept-bid")
def accept_bid(payload: AcceptBidIn, current_user: dict = Depends(get_current_user)) -> dict:
    return service.accept_bid(current_user=current_user, load_id=payload.load_id, bid_id=payload.bid_id)
