from app.services.voice.stt_base import STTProvider
from app.core.config import settings
from deepgram import DeepgramClient, PrerecordedOptions, LiveOptions, LiveTranscriptionEvents
from typing import AsyncGenerator
import json

class DeepgramSTT(STTProvider):
    def __init__(self):
        self.client = DeepgramClient(settings.DEEPGRAM_API_KEY)

    async def transcribe_file(self, audio_data: bytes, language_code: str = "hi") -> str:
        """Transcribe pre-recorded audio"""
        # Map simple language codes to Deepgram codes
        model_map = {
            "hi": "hi",
            "en": "en-IN", 
        }
        lang = model_map.get(language_code, "hi")
        
        options = PrerecordedOptions(
            model="nova-2",
            language=lang,
        )
        
        response = self.client.listen.prerecorded.v("1").transcribe_file(audio_data, options)
        return response.results.channels[0].alternatives[0].transcript

    async def transcribe_stream(self, audio_stream: AsyncGenerator[bytes, None], language_code: str) -> AsyncGenerator[str, None]:
        """
        Handle streaming transcription. 
        Note: This is complex to implement fully in this snippet without a real WebSocket setup,
        so we provide the logic structure mainly.
        """
        # In a real implementation:
        # 1. Establish websocket to Deepgram
        # 2. Forward chunks from audio_stream to Deepgram
        # 3. Yield results from Deepgram
        pass
