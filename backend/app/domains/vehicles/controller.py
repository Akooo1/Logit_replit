from fastapi import APIRouter, Depends
from pydantic import BaseModel

from app.core.security import get_current_user
from app.domains.vehicles.service import VehiclesService

router = APIRouter(prefix="/vehicles", tags=["vehicles"])
service = VehiclesService()


class VehicleIn(BaseModel):
    plate_number: str
    type: str
    max_weight: float


@router.post("")
def create_vehicle(payload: VehicleIn, current_user: dict = Depends(get_current_user)) -> dict:
    return service.create_vehicle(
        current_user=current_user,
        plate_number=payload.plate_number,
        truck_type=payload.type,
        max_weight=payload.max_weight,
    )


@router.get("/me")
def list_my_vehicles(current_user: dict = Depends(get_current_user)) -> list[dict]:
    return service.list_my_vehicles(current_user)
