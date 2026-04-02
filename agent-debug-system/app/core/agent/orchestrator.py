import json
from app.core.llm.provider import OllamaProvider
from app.core.registry.tool_registry import ToolRegistry

def extract_json(text: str):
    start = text.find('{')
    end = text.rfind('}')
    if start != -1 and end != -1 and end > start:
        try:
            return json.loads(text[start:end+1])
        except json.JSONDecodeError:
            return None
    return None

class AgentOrchestrator:
    def __init__(self, model: str = "gemma3:4b"):
        self.provider = OllamaProvider(model=model)
        self.registry = ToolRegistry()
        self.messages = []

    def run_task(self, prompt: str, resume: bool = False):
        print(f"Starting JSON-based agent task with model {self.provider.model}... Resume={resume}")
        
        tools = self.registry.get_tool_schemas()
        
        system_prompt = f"""You are an elite autonomous AI software engineer.

You have access to the following tools:
{json.dumps(tools, indent=2)}

CRITICAL INSTRUCTIONS:
1. You MUST accomplish the user's request by calling tools to write code.
2. DO NOT create stubs, placeholders, or empty files. 
3. You MUST write FULL, complete, functional code for every file you create. Ensure there is actual business logic, HTML, CSS, or JS depending on the file type.
4. Always give your files proper valid extensions (e.g., .py, .js, .html).
5. If you want to use a tool, you MUST reply with ONLY a JSON block like this:
```json
{{
  "tool_call": {{
    "name": "example_tool",
    "arguments": {{
      "arg1": "value1"
    }}
  }}
}}
```
6. Wait for the tool result before taking the next step. DO NOT output multiple JSON blocks.
7. Only when you have written ALL the necessary, fully-implemented code files and built the entire application end-to-end (or fixed the requested bugs), provide a final summary as plain text (do not use the JSON format).
"""

        if not resume:
            self.messages = [
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': prompt}
            ]
        else:
            self.messages.append({'role': 'user', 'content': prompt})
        
        MAX_TURNS = 20
        turns = 0
        no_tool_call_count = 0
        
        while turns < MAX_TURNS:
            turns += 1
            print(f"\\n--- Turn {turns} ---")
            
            message = self.provider.chat_with_tools(self.messages, tools)
            self.messages.append({'role': message.role, 'content': message.content})
            
            content = message.content or ""
            print(f"\\nAgent: {content}")
            
            parsed = extract_json(content)

            if parsed and isinstance(parsed, dict) and "tool_call" in parsed:
                no_tool_call_count = 0
                tool_name = parsed["tool_call"].get("name")
                tool_args = parsed["tool_call"].get("arguments", {})
                
                print(f"\\n-> Executing Tool: {tool_name}")
                print(f"-> Arguments: {str(tool_args)[:100]}...")
                
                result = self.registry.execute_tool(tool_name, tool_args)
                
                print(f"-> Tool Result (first 200 chars): {result[:200]}...")
                
                self.messages.append({
                    'role': 'user',
                    'content': f"Tool result for '{tool_name}':\\n{result}\\n\\nWhat is your next step? Continue writing full code files using a single JSON tool call, or provide plain text summary if fully complete."
                })
            else:
                no_tool_call_count += 1
                if no_tool_call_count >= 2:
                    print("\\n[Agent finished task (no valid tool call detected after retry)]")
                    break
                else:
                    print("\\n[No tool call found. Prompting agent to either use a tool or declare completion.]")
                    self.messages.append({
                        'role': 'user',
                        'content': "I didn't detect a valid JSON tool call. If you are finished building ALL parts of the application or fixing the requested issues, reply with a status summary. If you still need to use a tool, output exactly the JSON tool format."
                    })
                
        if turns >= MAX_TURNS:
            print("\\n[Max turns reached, terminating agent loop]")
