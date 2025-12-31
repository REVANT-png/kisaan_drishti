from abc import ABC, abstractmethod
from typing import Dict, Any, Optional

class TelephonyProvider(ABC):
    """Abstract base class for telephony providers (Exotel, Twilio, etc.)"""

    @abstractmethod
    def validate_webhook(self, data: Dict[str, Any], signature: str) -> bool:
        """Validate if the webhook request is genuinely from the provider."""
        pass

    @abstractmethod
    def parse_missed_call(self, data: Dict[str, Any]) -> Optional[Dict[str, str]]:
        """
        Parse missed call webhook data.
        Returns dict with 'from_number', 'to_number', 'sid' or None if invalid.
        """
        pass

    @abstractmethod
    async def initiate_call(self, to_number: str, from_number: str, callback_url: str) -> str:
        """
        Initiate an outbound call.
        Returns the Call SID.
        """
        pass

    @abstractmethod
    async def end_call(self, call_sid: str) -> bool:
        """End an active call."""
        pass
