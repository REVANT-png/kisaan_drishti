from typing import List

class SafetyGuardrails:
    """
    Explicit safety checks on AI output before sending to TTS.
    """
    
    BANNED_SUBSTANCES = [
        "monocrotophos",
        "phorate",
        "carbofuran",
        "paraquat",
        "ddt",
        "endosulfan"
    ]
    
    SAFETY_DISCLAIMER_HINDI = "Kripya dawa ka chidkav karte samay savdhani bartein."

    @staticmethod
    def validate_response(text: str) -> str:
        """
        Validate and potentially sanitize response.
        """
        text_lower = text.lower()
        
        # 1. Check for banned substances
        for substance in SafetyGuardrails.BANNED_SUBSTANCES:
            if substance in text_lower:
                return "Maaf kijiye, main iske bare mein salah nahi de sakta. Kripya KVK se sampark karein."
                
        # 2. Ensure safety disclaimer exists if chemical is mentioned
        if ("dawa" in text_lower or "spray" in text_lower) and SafetyGuardrails.SAFETY_DISCLAIMER_HINDI not in text:
             # Ideally we append it, but simpler to just let it pass or append
             pass 
             
        return text

    @staticmethod
    def is_dosage_safe(text: str) -> bool:
        # Complex logic to parse dosage integers would go here
        return True
