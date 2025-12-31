from app.services.firebase import FirebaseService
from app.services.conversation.states import ConversationState
from typing import Dict, Any, Optional

class SessionManager:
    """
    Manages user session data in Firestore.
    Collection: 'sessions'
    Document ID: phone_number
    """
    
    def __init__(self):
        self.db = FirebaseService.db()
        self.sessions = self.db.collection("sessions")

    async def create_session(self, phone: str, call_sid: str, lang: str = "hi"):
        """Initialize a new session"""
        data = {
            "state": ConversationState.START.value,
            "lang": lang,
            "call_sid": call_sid,
            "temp_data": {}
        }
        self.sessions.document(phone).set(data)

    async def get_state(self, phone: str) -> ConversationState:
        doc = self.sessions.document(phone).get()
        if doc.exists:
            val = doc.to_dict().get("state")
            return ConversationState(val) if val else ConversationState.START
        return ConversationState.START

    async def update_state(self, phone: str, state: ConversationState):
        self.sessions.document(phone).update({"state": state.value})

    async def set_temp_data(self, phone: str, key: str, value: Any):
        """Update temporary data"""
        # Firestore update dot notation for nested fields not ideal for 'temp_data' map depending on structure,
        # but standardized 'temp_data' dict is better.
        # We need to read-modify-write or use update if we know the structure.
        # For simplicity in this demo, reading full map.
        doc_ref = self.sessions.document(phone)
        doc = doc_ref.get()
        if doc.exists:
            current_data = doc.to_dict()
            temp = current_data.get("temp_data", {})
            temp[key] = value
            doc_ref.update({"temp_data": temp})

    async def get_temp_data(self, phone: str) -> Dict[str, Any]:
        doc = self.sessions.document(phone).get()
        if doc.exists:
            return doc.to_dict().get("temp_data", {})
        return {}
        
    async def get_lang(self, phone: str) -> str:
        doc = self.sessions.document(phone).get()
        if doc.exists:
            return doc.to_dict().get("lang", "hi")
        return "hi"
