# Local LLM

A **local LLM** is a language model run on a computer or another device that you control, rather than having every prompt processed by a remote model service.

Local models are commonly run with tools such as [Ollama](https://ollama.com/) or [llama.cpp](https://github.com/ggml-org/llama.cpp).

## Potential advantages

- Prompts can stay on your device, depending on your setup and connected services.
- You may be able to work without an internet connection after downloading the model.
- You can experiment without paying for each remote API request.
- You get more control over model files and runtime settings.

## Trade-offs

- Downloading models can require substantial storage and bandwidth.
- Memory, processor speed, and graphics hardware affect performance.
- A smaller local model may be less capable than a larger hosted model for some tasks.
- Setup, updates, and security become your responsibility.
- Local execution is not automatically private if the app sends telemetry or uses remote tools; review the software and its settings.

## Quick Ollama example

After installing Ollama and downloading a model that your computer can run, the general command is:

```bash
ollama run MODEL_NAME
```

Replace `MODEL_NAME` with a model name available in your Ollama library. The right choice depends on your hardware and goals.

## Related concepts

- [LLM](llm.md)
- [AI API](ai-api.md)
- [Tool Calling](tool-calling.md)

## Further reading

- [Ollama documentation](https://docs.ollama.com/)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
