import asyncio
import json
from app.core.agent.researcher import ResearcherAgent
from app.core.agent.validator import ValidatorAgent
from app.core.agent.orchestrator import AgentOrchestrator

class MultiOrchestrator:
    def __init__(self, websocket):
        self.ws = websocket
        self.researcher = ResearcherAgent()
        self.validator = ValidatorAgent()
        self.builder = AgentOrchestrator()

    async def emit(self, agent: str, message: str):
        await self.ws.send_text(json.dumps({
            "type": "message",
            "agent": agent,
            "content": message
        }))
        await asyncio.sleep(0.05)

    async def run_pipeline(self, user_prompt: str):
        try:
            # 1. Research
            await self.emit("Researcher", f"Starting research for: {user_prompt}...")
            research_doc = await asyncio.to_thread(self.researcher.research, user_prompt)
            await self.emit("Researcher", f"Research complete. Summary of Plan:\\n\\n{research_doc[:300]}...")

            # 2. Build Initial
            await self.emit("Builder", "Starting build based on research plan...")
            build_prompt = f"Goal: {user_prompt}\\n\\nArchitecture Plan:\\n{research_doc}\\n\\nCRITICAL RULE: You must write full, robust implementations of the code for every file... "
            
            await asyncio.to_thread(self.builder.run_task, build_prompt)
            
            # Validation Feedback Loop
            MAX_VALIDATION_LOOPS = 2
            loop_count = 0
            
            while loop_count < MAX_VALIDATION_LOOPS:
                loop_count += 1
                builder_history = "\\n".join([m.get("content", "") for m in self.builder.messages if m.get("content")])
                await self.emit("Builder", f"Build phase {loop_count} completed. Sending to validation.")

                # 3. Validate
                await self.emit("Validator", "Evaluating codebase against validation_rules.txt...")
                val_result = await asyncio.to_thread(self.validator.validate, builder_history)
                
                if val_result.get("passed"):
                    await self.emit("Validator", "✅ Validation Passed!\\nFeedback: " + val_result.get("feedback", ""))
                    await self.ws.send_text(json.dumps({
                        "type": "finish",
                        "message": "The application has been successfully built and validated!"
                    }))
                    return
                else:
                    await self.emit("Validator", "❌ Validation Failed!\\nFeedback: " + val_result.get("feedback", ""))
                    
                    if loop_count < MAX_VALIDATION_LOOPS:
                        await self.emit("System", "Sending issues back to Builder for Automated Repair...")
                        repair_prompt = f"The QA Validator rejected your code. You MUST fix these issues now:\\n\\n{val_result.get('feedback')}"
                        # Resume builder agent with the feedback
                        await asyncio.to_thread(self.builder.run_task, repair_prompt, True)
                    else:
                        await self.emit("System", "Max validation loops reached. Returning unresolved code.")
                        await self.ws.send_text(json.dumps({
                            "type": "finish",
                            "message": "Process ended with unresolved validation failures after repair attempts."
                        }))
                        return

        except Exception as e:
            await self.emit("System", f"Critical Orchestration Error: {str(e)}")
            await self.ws.send_text(json.dumps({
                "type": "finish",
                "message": "Pipeline aborted due to technical error."
            }))
