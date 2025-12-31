from app.services.ai.llm_base import LLMProvider
from app.core.config import settings
from tenacity import retry, stop_after_attempt, wait_exponential
import google.generativeai as genai
from typing import List, Dict, Any

class GeminiProvider(LLMProvider):
    def __init__(self):
        genai.configure(api_key=settings.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-pro')
        self.embedding_model = 'models/embedding-001'

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    async def generate_response(
        self, 
        prompt: str, 
        system_prompt: str = None, 
        context: dict = None
    ) -> str:
        
        # Construct full prompt (Gemini Pro doesn't strictly separate system prompt in API 1.0 same way as OpenAI Chat)
        # We prepend system prompt.
        full_content = ""
        if system_prompt:
            full_content += f"SYSTEM: {system_prompt}\n\n"
        
        if context:
            full_content += f"CONTEXT: {context}\n\n"
            
        full_content += f"USER: {prompt}\n\nASSISTANT:"

        # Generate
        response = await self.model.generate_content_async(full_content)
        
        # Output handling
        return response.text

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    async def get_embedding(self, text: str) -> List[float]:
        result = genai.embed_content(
            model=self.embedding_model,
            content=text,
            task_type="retrieval_document"
        )
        return result['embedding']
