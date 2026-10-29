# smolagents

**smolagents** is an open-source Python library from Hugging Face for building AI agents with a relatively small amount of code. It supports both agents that use structured tool calls and code-oriented agents that write code to use tools or perform work.

## When might it be useful?

- You want to experiment with agents in Python.
- You prefer a lightweight starting point.
- You want to connect a supported model to tools without building every part of the loop yourself.

## Safety considerations

A code-oriented agent may execute generated code. Use a suitable sandbox, restrict permissions, and avoid giving untrusted code access to private files or credentials. A library's security features do not remove the need to configure its execution environment carefully.

## Official resources

- [smolagents documentation](https://huggingface.co/docs/smolagents)
- [smolagents on GitHub](https://github.com/huggingface/smolagents)

## Related concepts

- [AI Agent](../concepts/ai-agent.md)
- [Tool Calling](../concepts/tool-calling.md)
- [Local LLM](../concepts/local-llm.md)
