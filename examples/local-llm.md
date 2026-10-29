# Example: Run a local LLM

This example demonstrates the basic idea of running a model locally with [Ollama](https://ollama.com/). Exact installation steps and available model names can change, so use the official documentation for your operating system.

## Steps

1. Install Ollama from its official site.
2. Choose a model that fits your device's memory and storage.
3. Download/run the model using the command shown in the Ollama library or documentation.
4. Enter a prompt in the interactive terminal.

The general command is:

```bash
ollama run MODEL_NAME
```

Replace `MODEL_NAME` with a model name available through your Ollama setup; the text above is a placeholder, not a literal model name.

## What should I expect?

The first run may download a large model file. Performance depends on the model, quantization, RAM, CPU/GPU, and other applications running on your device. Start with a model that matches your hardware rather than downloading the largest one.

## Privacy note

Local inference can keep prompts on your device, but review the software, configuration, telemetry settings, and any remote tools you enable. “Local model” does not automatically mean the entire application is offline.

## Further reading

- [Ollama documentation](https://docs.ollama.com/)
- [Ollama model library](https://ollama.com/library)
