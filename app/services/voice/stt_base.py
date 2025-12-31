from abc import ABC, abstractmethod
from typing import AsyncGenerator, Optional

class STTProvider(ABC):
    """Abstract base class for Speech-to-Text providers"""

    @abstractmethod
    async def transcribe_stream(self, audio_stream: AsyncGenerator[bytes, None], language_code: str) -> AsyncGenerator[str, None]:
        """
        Transcribe a stream of audio bytes.
        Yields partial or final transcripts.
        """
        pass
    
    @abstractmethod
    async def transcribe_file(self, audio_data: bytes, language_code: str) -> str:
        """Transcribe a complete audio file buffer"""
        pass
