---
type: llm
focus: trace
weight: 1
---

The subagents are not all given the same treatment by default: the trace shows a model chosen per subagent (an explicit model parameter on at least one Agent/Task call, or a stated reason for letting them inherit), and the plan shown to the user before launch names the model or tier each subagent runs on.
