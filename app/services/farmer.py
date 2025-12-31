from app.services.db_service import DatabaseService
from typing import Dict, Any

class FarmerService:
    def __init__(self):
        self.db = DatabaseService()

    async def get_or_create_by_phone(self, phone_number: str) -> Dict[str, Any]:
        """
        Fetch farmer by phone number. If not exists, create a new profile.
        """
        farmer = await self.db.get_farmer(phone_number)
        
        if not farmer:
            farmer = {
                "phone_number": phone_number,
                "language_preference": "hi", # Default to Hindi
                "is_registered": False,
                "created_at": None # Set by db_service
            }
            await self.db.create_or_update_farmer(phone_number, farmer)
            
        return farmer

    async def update_language(self, phone_number: str, language: str):
        await self.db.create_or_update_farmer(phone_number, {"language_preference": language})
