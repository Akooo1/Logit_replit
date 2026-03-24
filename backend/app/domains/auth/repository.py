from app.core.store import db, new_id, utcnow


class AuthRepository:
    def create_user(self, role: str, verification_status: str) -> dict:
        user = {
            "id": new_id(),
            "role": role,
            "verification_status": verification_status,
            "created_at": utcnow(),
            "updated_at": utcnow(),
        }
        db["users"].append(user)
        return user

    def create_profile(
        self, user_id: str, tax_id: str, company_name: str, legal_address: str, license_no: str, phone_number: str
    ) -> dict:
        profile = {
            "id": new_id(),
            "user_id": user_id,
            "tax_id": tax_id,
            "company_name": company_name,
            "legal_address": legal_address,
            "license_no": license_no,
            "phone_number": phone_number,
            "created_at": utcnow(),
            "updated_at": utcnow(),
        }
        db["profiles"].append(profile)
        return profile

    def get_user_by_id(self, user_id: str) -> dict | None:
        return next((u for u in db["users"] if u["id"] == user_id), None)

    def get_user_by_tax_id(self, tax_id: str) -> dict | None:
        profile = next((p for p in db["profiles"] if p["tax_id"] == tax_id), None)
        if not profile:
            return None
        return self.get_user_by_id(profile["user_id"])
