"""Minimal AI API example. Requires the OpenAI Python SDK and API access."""

import os
from openai import OpenAI


def main() -> None:
    model = os.environ.get("OPENAI_MODEL")
    if not model:
        raise SystemExit(
            "Set OPENAI_MODEL to a model available to your API account."
        )
    if not os.environ.get("OPENAI_API_KEY"):
        raise SystemExit("Set OPENAI_API_KEY in your environment first.")

    client = OpenAI()
    response = client.responses.create(
        model=model,
        input="Explain what an LLM is in one sentence.",
    )
    print(response.output_text)


if __name__ == "__main__":
    main()
