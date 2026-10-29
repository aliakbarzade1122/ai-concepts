# Multi-Agent Systems

A **multi-agent system** uses two or more agents that coordinate on a task. Each agent may have a different role, set of tools, instructions, or access to information.

For example, a research workflow might use one agent to gather sources, another to check claims, and a coordinator to assemble the report.

## Common coordination patterns

- **Coordinator and specialists:** one agent assigns work to other agents.
- **Sequential handoff:** one agent passes its result to the next.
- **Parallel work:** several agents investigate separate parts at the same time.
- **Review loop:** a reviewer checks a draft and requests revisions when needed.

## Benefits and costs

Multiple agents can separate responsibilities and make some workflows easier to organize. They can also increase latency, API cost, complexity, and the number of ways a workflow can fail. More agents do not automatically mean better results.

## Start simple

First check whether one agent and a few well-defined tools are sufficient. Add more agents only when there is a concrete benefit, such as genuinely separate responsibilities or independent parallel work.

## Related concepts

- [AI Agent](ai-agent.md)
- [Tool Calling](tool-calling.md)
- [OpenAI Agents SDK](../agents/openai-agents.md)
- [LangGraph](../agents/langgraph.md)
