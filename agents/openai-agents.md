# OpenAI Agents SDK

The **OpenAI Agents SDK** is a code library for building agent workflows in Python or TypeScript. It provides building blocks such as agent definitions, tools, handoffs between agents, and tracing for inspecting runs.

## When might it be useful?

- You want to build an agent inside your own application.
- You need custom tools and control over your workflow.
- You want to route a task from one specialist agent to another.
- You need ways to inspect runs and add safeguards or human review.

## Important distinction

The SDK is a library that runs as part of your application. It is different from the hosted services and APIs that may also be offered by a provider. Check the current documentation to choose the runtime and API that fit your design.

## Official resources

- [Agents guide](https://developers.openai.com/api/docs/guides/agents)
- [Agents SDK documentation](https://developers.openai.com/api/docs/guides/agents/sdk)
- [Python SDK on GitHub](https://github.com/openai/openai-agents-python)
- [TypeScript SDK on GitHub](https://github.com/openai/openai-agents-js)

## Related concepts

- [AI Agent](../concepts/ai-agent.md)
- [Tool Calling](../concepts/tool-calling.md)
- [Multi-Agent Systems](../concepts/multi-agent.md)
