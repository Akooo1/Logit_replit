from fastapi import HTTPException, status

from app.core.security import create_access_token
from app.domains.auth.repository import AuthRepository


class AuthService:
    def __init__(self) -> None:
        self.repo = AuthRepository()

    def verify_tax_id(self, tax_id: str) -> dict:
        if tax_id.startswith("UZ"):
            return {"status": "VERIFIED"}
        return {"status": "FAILED", "reason": "Tax ID not found"}

    def register(
        self, role: str, tax_id: str, company_name: str, legal_address: str, license_no: str, phone_number: str
    ) -> dict:
        if role == "CARRIER" and not tax_id:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="tax_id is required for carriers")

        if self.repo.get_user_by_tax_id(tax_id):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="tax_id already registered")

        verification_status = "VERIFIED" if self.verify_tax_id(tax_id)["status"] == "VERIFIED" else "UNVERIFIED"
        user = self.repo.create_user(role=role, verification_status=verification_status)
        profile = self.repo.create_profile(
            user_id=user["id"],
            tax_id=tax_id,
            company_name=company_name,
            legal_address=legal_address,
            license_no=license_no,
            phone_number=phone_number,
        )
        token = create_access_token(subject=user["id"], role=user["role"])
        return {"access_token": token, "token_type": "bearer", "user": user, "profile": profile}

    def login_with_tax_id(self, tax_id: str) -> dict:
        user = self.repo.get_user_by_tax_id(tax_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        token = create_access_token(subject=user["id"], role=user["role"])
        return {"access_token": token, "token_type": "bearer"}
