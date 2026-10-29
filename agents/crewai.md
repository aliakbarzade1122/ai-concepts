# CrewAI

**CrewAI** is a framework for coordinating AI agents around roles, tasks, and workflows. A project can assign distinct responsibilities to agents and define how their work is organized or handed off.

## When might it be useful?

- A project benefits from separating work into clear specialist roles.
- You want to describe a workflow in terms of agents and tasks.
- You want a framework rather than implementing every coordination detail yourself.

## Design tips

Start with a small team of agents and test each task independently. Give every role a clear scope, and verify shared output. If several agents simply repeat the same work, the extra orchestration may not be worthwhile.

As with other agent frameworks, tool permissions, costs, failures, and human approval need to be handled in the application design.

## Official resources

- [CrewAI documentation](https://docs.crewai.com/)
- [CrewAI on GitHub](https://github.com/crewAIInc/crewAI)

## Related concepts

- [AI Agent](../concepts/ai-agent.md)
- [Multi-Agent Systems](../concepts/multi-agent.md)
