from fastapi import APIRouter, Request, HTTPException, BackgroundTasks
from app.services.telephony.twilio import TwilioProvider
from app.services.farmer import FarmerService
from app.core.logging import log

router = APIRouter()
telephony_provider = TwilioProvider()
farmer_service = FarmerService()

async def handle_callback_logic(call_sid: str, from_number: str):
    """
    Background logic to process the call.
    Check farmer -> Initiate Callback
    """
    log.info(f"Processing call from {from_number} (SID: {call_sid})")
    
    # Check/Create Farmer Profile
    await farmer_service.get_or_create_by_phone(from_number)
    
    # Initiate Callback (if this was a missed call logic, usually handled by checking duration=0)
    # For now, we assume simple echo behavior for demo
    # await telephony_provider.initiate_call(to_number=from_number)

@router.post("/webhook/voice")
async def voice_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Twilio Voice Webhook.
    Twilio hits this URL when a call creates/updates.
    """
    form_data = await request.form()
    data = dict(form_data)
    
    parsed = telephony_provider.parse_missed_call(data)
    if not parsed:
        # Twilio fallback
        return {"response": "ok"} # XML/TwiML response strictly required here usually

    # Add background task
    background_tasks.add_task(
        handle_callback_logic, 
        call_sid=parsed["sid"], 
        from_number=parsed["from_number"]
    )
    
    # Return TwiML to hangup or play message
    # Minimal TwiML
    return Response(content="<Response><Say>Thanks for calling KisanDrishti. We will call you back.</Say><Hangup/></Response>", media_type="application/xml")

from fastapi import Response
