from abc import ABC, abstractmethod

class TTSProvider(ABC):
    """Abstract base class for Text-to-Speech providers"""

    @abstractmethod
    async def synthesize(self, text: str, language_code: str) -> bytes:
        """Convert text to speech audio bytes (MP3/WAV)"""
        pass
