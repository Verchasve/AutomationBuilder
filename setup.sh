#!/bin/bash
mkdir -p agent-debug-system/app/api
mkdir -p agent-debug-system/app/core/agent
mkdir -p agent-debug-system/app/core/llm
mkdir -p agent-debug-system/app/core/registry
mkdir -p agent-debug-system/app/skills/jira
mkdir -p agent-debug-system/app/skills/github
mkdir -p agent-debug-system/app/skills/debug
mkdir -p agent-debug-system/app/integrations
mkdir -p agent-debug-system/app/utils
touch agent-debug-system/app/main.py
touch agent-debug-system/app/api/chat.py
touch agent-debug-system/app/core/agent/orchestrator.py
touch agent-debug-system/app/core/agent/planner.py
touch agent-debug-system/app/core/agent/executor.py
touch agent-debug-system/app/core/agent/memory.py
touch agent-debug-system/app/core/llm/provider.py
touch agent-debug-system/app/core/registry/tool_registry.py
touch agent-debug-system/app/skills/base.py
touch agent-debug-system/app/skills/jira/jira_fetch_ticket.py
touch agent-debug-system/app/skills/github/github_fetch_commits.py
touch agent-debug-system/app/skills/github/github_diff_analyzer.py
touch agent-debug-system/app/skills/debug/root_cause_analyzer.py
touch agent-debug-system/app/integrations/jira_client.py
touch agent-debug-system/app/integrations/github_client.py
touch agent-debug-system/.env
touch agent-debug-system/requirements.txt
touch agent-debug-system/README.md
echo "Setup complete"
