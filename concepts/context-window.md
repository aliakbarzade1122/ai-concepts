# Context Window

A model's **context window** is the amount of information it can consider in a single interaction or model run. It is commonly measured in tokens.

Depending on the system, the context can include the current prompt, earlier conversation messages, tool results, and other supplied content. Output tokens may also count toward the model's context limit.

## Why does it matter?

If a conversation or document is too large, the application may need to shorten it, summarize it, retrieve only relevant parts, or split the job into multiple steps.

A larger context window can help with long documents, but it does not guarantee that the model will notice every detail or reason perfectly about all of the content.

## Simple analogy

Think of the context window as the work surface available during a task. A larger surface lets you lay out more notes at once, but it does not guarantee that you will use every note correctly.

## Related concepts

- [Token](token.md)
- [LLM](llm.md)
- [AI Agent](ai-agent.md)
