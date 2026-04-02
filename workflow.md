agent-debug-system/
│
├── app/
│   ├── main.py
│   │
│   ├── api/
│   │   └── chat.py
│   │
│   ├── core/
│   │   ├── agent/
│   │   │   ├── orchestrator.py
│   │   │   ├── planner.py
│   │   │   ├── executor.py
│   │   │   └── memory.py
│   │   │
│   │   ├── llm/
│   │   │   └── provider.py
│   │   │
│   │   └── registry/
│   │       └── tool_registry.py
│   │
│   ├── skills/
│   │   ├── base.py
│   │   │
│   │   ├── jira/
│   │   │   └── jira_fetch_ticket.py
│   │   │
│   │   ├── github/
│   │   │   ├── github_fetch_commits.py
│   │   │   └── github_diff_analyzer.py
│   │   │
│   │   └── debug/
│   │       └── root_cause_analyzer.py
│   │
│   ├── integrations/
│   │   ├── jira_client.py
│   │   └── github_client.py
│   │
│   └── utils/
│
├── .env
├── requirements.txt
└── README.md