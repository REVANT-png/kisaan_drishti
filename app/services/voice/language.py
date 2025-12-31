from typing import Dict, Optional

class LanguageService:
    """Service to handle language detection and mapping"""
    
    SUPPORTED_LANGUAGES = {
        "hi": "Hindi",
        "pa": "Punjabi",
        "mr": "Marathi",
        "te": "Telugu",
        "ta": "Tamil",
        "kn": "Kannada",
        "bn": "Bengali",
        "gu": "Gujarati",
        "or": "Odia",
        "ml": "Malayalam",
        "en": "English"
    }

    @staticmethod
    def detect_language_from_text(text: str) -> str:
        """
        Simple heuristic or LLM-based detection.
        For voice, we rely on STT provider usually.
        If user says 'English mein bolo', we switch.
        """
        text_lower = text.lower()
        if "english" in text_lower:
            return "en"
        if "hindi" in text_lower:
            return "hi"
        # In production: Use a localized classifier or CLD3
        return "hi" # Default fallthrough

    @staticmethod
    def get_name(code: str) -> str:
        return LanguageService.SUPPORTED_LANGUAGES.get(code, "Hindi")
