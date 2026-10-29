# API Key

An **API key** is a secret credential that a program uses to authenticate with an API provider. The provider can use it to identify the project or account making a request and apply its access rules and usage limits.

## Keep it private

Treat an API key like a password:

- Do not publish it in a GitHub repository.
- Do not place it in client-side JavaScript or an app distributed to other people.
- Prefer environment variables or a proper secret manager.
- If it is exposed, revoke it and create a replacement.
- Check usage and spending limits in the provider's dashboard.

## Example on Linux

Set a variable in the current terminal session:

```bash
export AI_API_KEY="paste-your-key-here"
```

This is only an example variable. Your chosen SDK may expect a provider-specific name such as `OPENAI_API_KEY`. Do not commit a real key or a file containing one to Git.

## API key vs. model

The API key proves that a request is allowed to access a service. It is not the model itself, and it does not automatically grant unlimited or free usage.

## Further reading

- [OpenAI API authentication and security](https://developers.openai.com/api/reference/overview#authentication)
