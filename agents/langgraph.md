# LangGraph

**LangGraph** is a framework for designing stateful, multi-step agent workflows as graphs. A graph is made of steps (often called nodes) and transitions that determine what happens next.

A workflow can store state, choose different paths, retry certain steps, and pause for human input. This can be useful when a simple one-shot model call is not enough and you need more explicit control over the process.

## When might it be useful?

- A task has several steps and branches.
- You need to keep track of state across steps.
- You want to inspect, pause, resume, or recover a workflow.
- A human needs to review a result before the next action.

## Trade-offs

Graph-based workflows require design and debugging. For a straightforward prompt and response, using a full orchestration framework may add unnecessary complexity.

## Official resources

- [LangGraph documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [Thinking in LangGraph](https://docs.langchain.com/oss/javascript/langgraph/thinking-in-langgraph)
- [LangGraph on GitHub](https://github.com/langchain-ai/langgraph)

## Related concepts

- [AI Agent](../concepts/ai-agent.md)
- [Multi-Agent Systems](../concepts/multi-agent.md)
