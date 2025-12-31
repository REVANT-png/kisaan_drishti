from app.services.conversation.states import ConversationState
from app.services.conversation.session import SessionManager
from app.services.ai.diagnosis import DiagnosisService
from app.services.voice.language import LanguageService
from app.models.farmer import Farmer
from typing import Tuple

session_manager = SessionManager()

class ConversationEngine:
    async def process_input(self, phone_number: str, input_text: str, call_sid: str) -> Tuple[str, str]:
        """
        Process user input (STT text) and return (response_text, response_audio_url_placeholder).
        Updates state machine.
        """
        # 1. Get current state and context
        state = await session_manager.get_state(phone_number)
        lang = await session_manager.get_lang(phone_number)
        
        # 2. Language Override Check
        detected_lang_code = LanguageService.detect_language_from_text(input_text)
        if detected_lang_code != lang and "english" in input_text.lower():
            # If user explicitly asks to switch, or we detect strong signal
            # For now, simplistic switch
            if "english" in input_text.lower():
                lang = "en"
                await session_manager.create_session(phone_number, call_sid, lang="en")
                return "Okay, I will speak in English now. How can I help you?", None

        response_text = ""
        next_state = state

        # 3. State Machine Logic (Simplified for this file)
        if state == ConversationState.START:
             # This is usually triggered by system start, not user input, but handling just in case
             response_text = "Namaste! KisanDrishti mein swagat hai. Kahiye, aaj main aapki kya madad kar sakta hoon?"
             next_state = ConversationState.ADVISORY_LISTEN
             
        elif state == ConversationState.ADVISORY_LISTEN:
            # User has spoken their query
            response_text = await DiagnosisService.get_advice(input_text, LanguageService.get_name(lang))
            # In a real flow, we might move to FEEDBACK or loop content
            next_state = ConversationState.FEEDBACK
            
        elif state == ConversationState.FEEDBACK:
            if "haa" in input_text.lower() or "yes" in input_text.lower():
                response_text = "Dhanyavaad. Aur koi sawaal?"
                next_state = ConversationState.ADVISORY_LISTEN
            else:
                response_text = "Maaf kijiye. Kya aap vistaar mein bata sakenge?"
                next_state = ConversationState.ADVISORY_LISTEN

        # 4. Update State
        await session_manager.update_state(phone_number, next_state)
        
        return response_text, None 
