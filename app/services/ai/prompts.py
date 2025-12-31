from pathlib import Path

class PromptManager:
    def __init__(self):
        self.prompts_dir = Path("data/prompts/v1")
        self._cache = {}

    def get_prompt(self, name: str) -> str:
        if name in self._cache:
            return self._cache[name]
        
        try:
            with open(self.prompts_dir / f"{name}.txt", "r", encoding="utf-8") as f:
                content = f.read()
                self._cache[name] = content
                return content
        except FileNotFoundError:
            return "You are a helpful assistant."

prompt_manager = PromptManager()
