# Large Language Model (LLM)

An **LLM** is a machine-learning model trained on large amounts of data so it can process and generate language. Depending on the model, it may also work with code, images, audio, or other kinds of input.

## How does it work?

At a high level, text is split into tokens. The model processes those tokens and predicts a likely continuation based on patterns learned during training and the current input.

```text
Your message → tokens → model → generated tokens → response
```

This is a simplified picture; modern models can use more complex architectures and multimodal inputs.

## What can an LLM do?

- Explain topics and summarize text
- Draft, transform, or translate writing
- Help with code and reasoning tasks
- Extract information into a structured format
- Power applications through a chat interface or an API

## What should I remember?

- An LLM can produce incorrect or invented information.
- Fluent wording does not guarantee that an answer is true.
- Its knowledge and behavior depend on its training, design, tools, and current context.
- It does not automatically know live facts or have access to your computer; those capabilities require suitable tools or connected systems.

## Related concepts

- [Token](token.md)
- [Context Window](context-window.md)
- [AI API](ai-api.md)
- [AI Agent](ai-agent.md)

## Further reading

- [OpenAI API documentation](https://developers.openai.com/api/docs)
- [Hugging Face — LLM Course](https://huggingface.co/learn/llm-course)
