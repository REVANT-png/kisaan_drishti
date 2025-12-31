from typing import Optional
import redis.asyncio as redis
from app.core.config import settings
from app.models.call import CallStatus

class CallStateManager:
    """
    Manages the state of active calls using Redis.
    This is critical for the conversation engine to know where it is.
    """
    
    def __init__(self):
        self.redis = redis.from_url(settings.REDIS_URL, decode_responses=True)
        self.ttl = 3600 # 1 hour TTL for call state

    def _key(self, call_sid: str) -> str:
        return f"call:{call_sid}:state"

    async def set_state(self, call_sid: str, state: CallStatus, metadata: Optional[dict] = None):
        """Update call state"""
        key = self._key(call_sid)
        await self.redis.hset(key, mapping={"status": state.value})
        if metadata:
            # Flatten metadata for hash storage if needed, or store as separate JSON key
            # For simplicity, we just update status here mostly.
            pass
        await self.redis.expire(key, self.ttl)

    async def get_state(self, call_sid: str) -> Optional[str]:
        """Get current call status"""
        return await self.redis.hget(self._key(call_sid), "status")

    async def clear_state(self, call_sid: str):
        """Cleanup after call ends"""
        await self.redis.delete(self._key(call_sid))
