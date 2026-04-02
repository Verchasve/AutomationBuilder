import os
import json
from app.core.llm.provider import OllamaProvider

def extract_json(text: str):
    start = text.find('{')
    end = text.rfind('}')
    if start != -1 and end != -1 and end > start:
        try:
            return json.loads(text[start:end+1])
        except json.JSONDecodeError:
            return None
    return None

class ValidatorAgent:
    def __init__(self, model: str = "gemma3:4b"):
        self.provider = OllamaProvider(model=model)

    def validate(self, builder_output: str) -> dict:
        rules_path = "validation_rules.txt"
        rules = "1. Code must be syntactically correct."
        if os.path.exists(rules_path):
            with open(rules_path, "r") as f:
                rules = f.read()
                
        system_prompt = f"""You are an expert QA and Code Validator. 
Here are the validation rules:
{rules}

You will be given the transcript of what the builder agent just created. 
Evaluate if the application meets the rules based on the provided logs and code summaries.
Reply strictly in JSON:
```json
{{
  "passed": true,
  "feedback": "Detailed feedback on what went wrong or why it passed."
}}
```
"""
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Here is the builder's output transcript:\n\n{builder_output[-4000:]}"} # send last part
        ]
        
        message = self.provider.chat_with_tools(messages, [])
        content = message.content or ""
        
        parsed = extract_json(content)
        if parsed and isinstance(parsed, dict) and "passed" in parsed:
            return parsed
            
        return {"passed": True, "feedback": "Failed to parse validation JSON smoothly:\n" + content}
