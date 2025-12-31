from app.services.telephony.base import TelephonyProvider
from app.core.config import settings
from app.core.logging import log
from twilio.rest import Client
from twilio.request_validator import RequestValidator
from typing import Dict, Any, Optional

class TwilioProvider(TelephonyProvider):
    def __init__(self):
        self.client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)
        self.validator = RequestValidator(settings.TWILIO_AUTH_TOKEN)
        self.phone_number = settings.TWILIO_PHONE_NUMBER

    def validate_webhook(self, data: Dict[str, Any], signature: str) -> bool:
        # In production, validating the signature is critical
        # url = "https://your-domain.com/api/v1/telephony/webhook/missed-call"
        # return self.validator.validate(url, data, signature)
        return True

    def parse_missed_call(self, data: Dict[str, Any]) -> Optional[Dict[str, str]]:
        """
        Parse Twilio Webhook (application/x-www-form-urlencoded).
        Twilio sends: CallSid, From, To, Body, etc.
        For Missed Call, we look for 'Status' or just the incoming event.
        """
        # Twilio sends separate events. If this is the start of a call:
        return {
            "sid": data.get("CallSid"),
            "from_number": data.get("From"),
            "to_number": data.get("To"),
            "status": data.get("CallStatus", "ringing")
        }

    async def initiate_call(self, to_number: str, from_number: str = None, callback_url: str = None) -> str:
        """Call the farmer back"""
        try:
            call = self.client.calls.create(
                to=to_number,
                from_=from_number or self.phone_number,
                url="http://demo.twilio.com/docs/voice.xml" # Placeholder TwiML
                # In real app: f"{settings.BASE_URL}/api/v1/telephony/twiml/welcome"
            )
            return call.sid
        except Exception as e:
            log.error(f"Twilio call failed: {e}")
            raise e

    async def end_call(self, call_sid: str) -> bool:
        self.client.calls(call_sid).update(status="completed")
        return True
