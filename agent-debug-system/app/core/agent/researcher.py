from app.core.llm.provider import OllamaProvider

class ResearcherAgent:
    def __init__(self, model: str = "gemma3:4b"):
        self.provider = OllamaProvider(model=model)

    def research(self, prompt: str) -> str:
        messages = [
            {"role": "system", "content": "You are an expert software architect and researcher. The user will give you a high-level application idea. Your job is to output a comprehensive markdown 'Research Document' detailing the application architecture, directory structure, tech stack, and step-by-step implementation plan. Do not write the code yourself, just output the detailed plan."},
            {"role": "user", "content": f"Please research and plan this application: {prompt}"}
        ]
        
        message = self.provider.chat_with_tools(messages, [])
        return message.content or ""
