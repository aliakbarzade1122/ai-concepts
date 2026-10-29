# Tool Calling

**Tool calling** lets a model request that an application run a specific function or tool, such as searching a database, performing a calculation, or looking up information through an API.

The model usually does not execute the function by itself. The surrounding application receives the tool request, validates it, runs the approved function, and sends the result back to the model.

## Typical flow

```text
User asks a question
        ↓
Model requests a tool
        ↓
Application validates the request
        ↓
Tool runs and returns a result
        ↓
Model uses the result to answer
```

## Why validation matters

A tool may access files, accounts, money, or external systems. The application should validate inputs, restrict permissions, handle errors, and ask a person to approve sensitive actions when appropriate.

A tool-call request is not proof that an action succeeded. The application must actually run the tool and inspect its result.

## Tool calling vs. an AI agent

Tool calling is one capability. An agent is a broader system that may repeatedly use tools, keep state, decide what to do next, and stop when a task is finished or needs human input.

## Related concepts

- [AI API](ai-api.md)
- [AI Agent](ai-agent.md)
- [Multi-Agent Systems](multi-agent.md)
