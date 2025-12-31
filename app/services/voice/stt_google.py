from app.services.voice.stt_base import STTProvider
from google.cloud import speech
from typing import AsyncGenerator

class GoogleSTT(STTProvider):
    def __init__(self):
        self.client = speech.SpeechClient()

    async def transcribe_file(self, audio_data: bytes, language_code: str = "hi") -> str:
        """Transcribe audio bytes using Google Cloud STT"""
        # Map codes to Google BCP-47
        lang_map = {
            "hi": "hi-IN",
            "en": "en-IN",
            "pa": "pa-IN",
            "ta": "ta-IN",
            "te": "te-IN",
             # Add others
        }
        lang = lang_map.get(language_code, "hi-IN")
        
        audio = speech.RecognitionAudio(content=audio_data)
        config = speech.RecognitionConfig(
            encoding=speech.RecognitionConfig.AudioEncoding.MP3, # Or LINEAR16 depending on telephony
            sample_rate_hertz=16000,
            language_code=lang,
             enable_automatic_punctuation=True
        )

        # Synchronous for now (Async client exists but wrapping synchronous is easier for snippet)
        response = self.client.recognize(config=config, audio=audio)
        
        if not response.results:
            return ""
            
        return response.results[0].alternatives[0].transcript

    async def transcribe_stream(self, audio_stream: AsyncGenerator[bytes, None], language_code: str) -> AsyncGenerator[str, None]:
        # Implementation for streaming (requires generator plumbing)
        yield ""
