# Example: Make a request to an AI API

This small Python example shows the shape of a request to an AI API using the OpenAI Python library. You need an API account with access to a supported model; chat-product access does not automatically mean API calls are free.

## 1. Install the library

```bash
python -m pip install openai
```

## 2. Set your credentials and model

In a Linux terminal, set the environment variables for the current shell session. Use a real key only on your own trusted machine; never paste it into this repository.

```bash
export OPENAI_API_KEY="your-api-key"
export OPENAI_MODEL="your-supported-model-name"
```

Replace the placeholders with your own values. You can find supported model names in the provider's current documentation.

## 3. Run the example

Save the following as `simple_api.py` or use the accompanying [script](simple_api.py):

```python
import os
from openai import OpenAI

model = os.environ.get("OPENAI_MODEL")
if not model:
    raise SystemExit("Set OPENAI_MODEL to a model available to your API account.")

client = OpenAI()  # Reads OPENAI_API_KEY from the environment.
response = client.responses.create(
    model=model,
    input="Explain what an LLM is in one sentence.",
)
print(response.output_text)
```

## What is happening?

1. The SDK reads your API key from an environment variable.
2. Your program sends input to the selected model.
3. The API returns a response object.
4. The script prints the generated text.

## Troubleshooting

- Check that the API key is set correctly and has not been revoked.
- Confirm the model name is available to your account.
- Check provider billing, usage limits, and network access if the request fails.

## Further reading

- [Official API quickstart](https://developers.openai.com/api/docs/quickstart)
- [API authentication and security](https://developers.openai.com/api/reference/overview#authentication)
