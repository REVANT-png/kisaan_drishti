# from app.services.firebase import FirebaseService
# from typing import Dict, Any, Optional
# from datetime import datetime
# import pytz

# class DatabaseService:
#     def __init__(self):
#         self.db = FirebaseService.db()
#         self.farmers = self.db.collection("farmers")
#         self.calls = self.db.collection("calls")
#         self.advisories = self.db.collection("advisories")
        
#     async def get_farmer(self, phone_number: str) -> Optional[Dict[str, Any]]:
#         """Get farmer by phone number (document ID)"""
#         doc = self.farmers.document(phone_number).get()
#         return doc.to_dict() if doc.exists else None

#     async def create_or_update_farmer(self, phone_number: str, data: Dict[str, Any]):
#         """Create/Update farmer profile"""
#         # Ensure timestamp
#         data["updated_at"] = datetime.now(pytz.utc)
#         self.farmers.document(phone_number).set(data, merge=True)

#     async def log_call(self, call_sid: str, data: Dict[str, Any]):
#         """Log a call event"""
#         data["created_at"] = datetime.now(pytz.utc)
#         self.calls.document(call_sid).set(data)

#     async def save_advisory(self, advisory_id: str, data: Dict[str, Any]):
#         """Save advisory interaction"""
#         data["created_at"] = datetime.now(pytz.utc)
#         self.advisories.document(advisory_id).set(data)
from app.services.firebase import FirebaseService
from app.core.logging import log


class DatabaseService:
    def __init__(self):
        self.db = FirebaseService.db()

        if self.db is None:
            log.warning("DatabaseService running WITHOUT Firebase (local dev mode).")
            self.farmers = None
        else:
            self.farmers = self.db.collection("farmers")
