# Token

A **token** is a small piece of data that a language model processes. For text models, a token can represent a whole short word, part of a word, punctuation, or another text fragment.

Tokens are not the same thing as words or characters. For example, a long word may be split into several tokens, while a short word may be one token.

## Why do tokens matter?

Tokens are important because:

- Models usually have limits on how many input and output tokens they can process in a request.
- Some API prices are calculated using token counts.
- A long prompt or conversation can use more tokens than a short one.
- Different languages and writing systems can use different numbers of tokens for similar-looking text.

## Example

```text
Text: "AI is useful."
Tokens: [an illustrative split; the actual tokenizer may differ]
```

The exact tokenization depends on the model and tokenizer. Do not assume a fixed number of tokens per word.

## Related concepts

- [LLM](llm.md)
- [Context Window](context-window.md)
- [AI API](ai-api.md)

## Further reading

- [OpenAI — Counting tokens](https://developers.openai.com/api/docs/guides/tokenization)
