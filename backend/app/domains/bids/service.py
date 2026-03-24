from app.domains.bids.repository import BidsRepository


class BidsService:
    def __init__(self) -> None:
        self.repo = BidsRepository()
