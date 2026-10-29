# AI API

An **AI API** lets a program send data to an AI service and receive a result. The service exposes defined operations so developers can use a model without building or hosting the model themselves.

## How a request works

```text
Your program → API request → AI service/model → API response → Your program
```

A request might include a prompt, settings, and a selected model. A response may contain generated text, structured data, tool-call requests, or other supported output.

## API vs. chat website

| Chat website | API |
| --- | --- |
| Designed for people to interact with directly | Designed for software to call |
| Usually provides a ready-made interface | You build the interface and workflow |
| Access depends on the website's plan and features | Access, limits, and billing depend on the API provider and account |

A subscription to a chat product does not necessarily include API usage or credits. Check the provider's current pricing and terms.

## When would I use one?

- Add AI responses to a program or website
- Summarize files from a script
- Classify text or extract structured information
- Build an assistant that uses tools

## Related concepts

- [API Key](api-key.md)
- [LLM](llm.md)
- [Tool Calling](tool-calling.md)

## Further reading

- [OpenAI API quickstart](https://developers.openai.com/api/docs/quickstart)
