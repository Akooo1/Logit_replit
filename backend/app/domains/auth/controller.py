from pydantic import BaseModel
from fastapi import APIRouter

from app.domains.auth.service import AuthService

router = APIRouter(tags=["auth"])
service = AuthService()


class TaxIdVerifyIn(BaseModel):
    tax_id: str


class RegisterIn(BaseModel):
    role: str
    tax_id: str
    company_name: str
    legal_address: str
    license_no: str
    phone_number: str


class LoginIn(BaseModel):
    tax_id: str


@router.post("/verify-tax-id")
def verify_tax_id(payload: TaxIdVerifyIn) -> dict:
    return service.verify_tax_id(payload.tax_id)


@router.post("/auth/register")
def register(payload: RegisterIn) -> dict:
    return service.register(
        role=payload.role,
        tax_id=payload.tax_id,
        company_name=payload.company_name,
        legal_address=payload.legal_address,
        license_no=payload.license_no,
        phone_number=payload.phone_number,
    )


@router.post("/auth/login")
def login(payload: LoginIn) -> dict:
    return service.login_with_tax_id(payload.tax_id)
