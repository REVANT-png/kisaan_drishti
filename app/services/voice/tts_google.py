from app.services.voice.tts_base import TTSProvider
from google.cloud import texttospeech

class GoogleTTS(TTSProvider):
    def __init__(self):
        self.client = texttospeech.TextToSpeechClient()
        
    async def synthesize(self, text: str, language_code: str = "hi") -> bytes:
        """Synthesize speech using Google Cloud TTS"""
        
        # 1. Select Voice based on Language
        # Google Codes: hi-IN, en-IN, etc.
        lang_map = {
            "hi": "hi-IN",
            "en": "en-IN",
        }
        lang = lang_map.get(language_code, "hi-IN")
        
        input_text = texttospeech.SynthesisInput(text=text)
        
        voice = texttospeech.VoiceSelectionParams(
            language_code=lang,
            ssml_gender=texttospeech.SsmlVoiceGender.FEMALE # Or NEUTRAL
        )
        
        audio_config = texttospeech.AudioConfig(
            audio_encoding=texttospeech.AudioEncoding.MP3
        )

        response = self.client.synthesize_speech(
            input=input_text, voice=voice, audio_config=audio_config
        )

        return response.audio_content
