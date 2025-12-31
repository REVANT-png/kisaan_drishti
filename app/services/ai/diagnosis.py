from app.services.ai.llm_gemini import GeminiProvider
from app.services.ai.prompts import prompt_manager
from typing import Dict, Any

# Switch to Gemini
llm = GeminiProvider()

class DiagnosisService:
    @staticmethod
    async def get_advice(
        query: str, 
        language: str,
        context: Dict[str, Any] = None
    ) -> str:
        """
        Get agricultural advice based on query and context.
        """
        system_prompt = prompt_manager.get_prompt("system_prompt")
        
        # Add language instruction to system prompt dynamically
        lang_instruction = f"\nIMPORTANT: Respond in {language} language script."
        full_system_prompt = system_prompt + lang_instruction
        
        # Context building
        context_str = ""
        if context:
            if "weather" in context:
                context_str += f"\nWeather: {context['weather']}"
            if "location" in context:
                context_str += f"\nLocation: {context['location']}"
            if "crop" in context:
                context_str += f"\nCrop: {context['crop']}"
                
        # Call LLM
        response = await llm.generate_response(
            prompt=query,
            system_prompt=full_system_prompt,
            context={"details": context_str} if context_str else None
        )
        
        return response

    @staticmethod
    async def analyze_query_intent(query: str) -> str:
        return "disease"
