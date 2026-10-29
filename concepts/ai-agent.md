# AI Agent

An **AI agent** is a system that uses an AI model to work toward a goal, often by choosing actions, calling tools, observing results, and deciding what to do next.

The exact meaning varies across projects. Some products use “agent” for a model with tools; others use it for a longer-running workflow with state, planning, retries, and approvals.

## A simple agent loop

```text
Goal → decide next step → use a tool or respond → inspect result
                 ↑                                  ↓
                 └──── continue if needed ──────────┘
```

A well-designed agent also has clear stopping rules and handles errors.

## Chatbot vs. agent

A traditional chatbot mainly responds to messages. An agent may also interact with external systems to complete a task. In practice, the distinction is a spectrum, not a strict dividing line.

## Good design practices

- Give the agent a narrow goal and clear instructions.
- Grant only the permissions it needs.
- Validate tool inputs and outputs.
- Add limits on time, steps, and cost.
- Require human approval for consequential actions.
- Log enough information to debug failures without leaking secrets.

## Related concepts

- [Tool Calling](tool-calling.md)
- [Multi-Agent Systems](multi-agent.md)
- [Context Window](context-window.md)
