import os
import subprocess
from typing import Dict, Any

class ToolRegistry:
    def __init__(self):
        self.cwd = os.getcwd()

    def get_tool_schemas(self) -> list:
        return [
            {
                'type': 'function',
                'function': {
                    'name': 'write_file',
                    'description': 'Writes or overwrites content to a specific file path. Creates nested directories if they do not exist.',
                    'parameters': {
                        'type': 'object',
                        'properties': {
                            'filepath': {
                                'type': 'string',
                                'description': 'Absolute or relative path to the file. Relative to the current workspace.'
                            },
                            'content': {
                                'type': 'string',
                                'description': 'The complete code or text to write into the file.'
                            }
                        },
                        'required': ['filepath', 'content']
                    }
                }
            },
            {
                'type': 'function',
                'function': {
                    'name': 'read_file',
                    'description': 'Reads the content of a file.',
                    'parameters': {
                        'type': 'object',
                        'properties': {
                            'filepath': {
                                'type': 'string',
                                'description': 'Absolute or relative path to the file'
                            }
                        },
                        'required': ['filepath']
                    }
                }
            },
            {
                'type': 'function',
                'function': {
                    'name': 'run_command',
                    'description': 'Runs a bash command in the terminal and returns the output.',
                    'parameters': {
                        'type': 'object',
                        'properties': {
                            'command': {
                                'type': 'string',
                                'description': 'The bash command to run (e.g., "npm install", "mkdir build")'
                            }
                        },
                        'required': ['command']
                    }
                }
            }
        ]

    def execute_tool(self, name: str, args: Dict[str, Any]) -> str:
        try:
            if name == 'write_file':
                return self._write_file(args.get('filepath'), args.get('content'))
            elif name == 'read_file':
                return self._read_file(args.get('filepath'))
            elif name == 'run_command':
                return self._run_command(args.get('command'))
            else:
                return f"Error: Tool {name} not found."
        except Exception as e:
            return f"Error executing {name}: {str(e)}"

    def _write_file(self, filepath: str, content: str) -> str:
        if not filepath:
            return "Error: filepath is required."
        
        full_path = os.path.abspath(filepath)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return f"Successfully wrote to {filepath}"

    def _read_file(self, filepath: str) -> str:
        if not filepath:
            return "Error: filepath is required."
            
        full_path = os.path.abspath(filepath)
        if not os.path.exists(full_path):
            return f"Error: File {filepath} does not exist."
            
        with open(full_path, 'r', encoding='utf-8') as f:
            return f.read()

    def _run_command(self, command: str) -> str:
        if not command:
            return "Error: command is required."
            
        print(f"\n[TOOL] Running command: {command}")
        result = subprocess.run(
            command, 
            shell=True, 
            cwd=self.cwd,
            capture_output=True, 
            text=True
        )
        
        output = result.stdout
        if result.stderr:
            output += "\n[STDERR]:\n" + result.stderr
            
        if not output.strip():
            output = "Command executed successfully with no output."
            
        return output
