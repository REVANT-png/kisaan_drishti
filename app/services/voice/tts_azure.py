import azure.cognitiveservices.speech as speechsdk
from app.services.voice.tts_base import TTSProvider
from app.core.config import settings
from app.core.logging import log

class AzureTTS(TTSProvider):
    def __init__(self):
        self.speech_config = speechsdk.SpeechConfig(
            subscription=settings.AZURE_SPEECH_KEY, 
            region=settings.AZURE_SPEECH_REGION
        )
        # Set output format to MP3
        self.speech_config.set_speech_synthesis_output_format(
            speechsdk.SpeechSynthesisOutputFormat.Audio16Khz32KBitRateMonoMp3
        )
        
        # Mapping for Indian voices
        self.voices = {
            "hi": "hi-IN-SwaraNeural",
            "en": "en-IN-NeerjaNeural",
            "pa": "pa-IN-OjasNeural",
            "mr": "mr-IN-AarohiNeural",
            "ta": "ta-IN-PallaviNeural",
            "te": "te-IN-MohanNeural",
            "kn": "kn-IN-GaganNeural",
            "bn": "bn-IN-TanishaaNeural",
            "gu": "gu-IN-DhwaniNeural",
            "ml": "ml-IN-MidhunNeural",
        }

    async def synthesize(self, text: str, language_code: str = "hi") -> bytes:
        """Synthesize speech using Azure SDK"""
        voice_name = self.voices.get(language_code, "hi-IN-SwaraNeural")
        self.speech_config.speech_synthesis_voice_name = voice_name
        
        # Use a PullAudioOutputStream to get bytes in memory
        # Note: Azure SDK for Python is tricky with async. 
        # Usually it blocks, so we might need to run in a threadpool if load is high.
        # utilizing a synthesizer with no audio config implies memory stream usually,
        # but let's be explicit.
        
        synthesizer = speechsdk.SpeechSynthesizer(speech_config=self.speech_config, audio_config=None)
        
        result = synthesizer.speak_text_async(text).get()
        
        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            return result.audio_data
        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation_details = result.cancellation_details
            log.error(f"Speech synthesis canceled: {cancellation_details.reason}")
            if cancellation_details.reason == speechsdk.CancellationReason.Error:
                 log.error(f"Error details: {cancellation_details.error_details}")
            raise Exception("TTS Synthesis failed")
            
        return b""
