---
tags: [to-me-my-agents, non-code, documents]
max_turns: 40
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, Agent]
---

to me my agents: our new employee handbook is in handbook/ and goes out to all 400 staff on Monday. Before it does, find every place where the policies contradict each other. Write CONTRADICTIONS.md with the exact conflicting quotes (file and section for each), how much each one matters, and a suggested fix. Don't flag things that only look different but actually agree.

Input files: handbook/leave-policy.md, handbook/remote-work.md, handbook/expenses.md, handbook/it-security.md
