# Asyntai for Directus: endpoint

Server side companion for the [Asyntai](https://asyntai.com) panel (`directus-extension-asyntai`). The panel sends each question here, and this endpoint forwards it to the Asyntai chat API.

![Asyntai panel in Directus](https://raw.githubusercontent.com/asyntai/directus-chatbot/main/marketplace/1-ask-panel.png)

## Install

Install both extensions from the Marketplace:

1. `directus-extension-asyntai` (the panel)
2. `directus-extension-asyntai-api` (this endpoint)

## Security

- Runs in the Directus extension sandbox.
- It can only send requests to `https://asyntai.com/*`.
- It stores nothing. The panel sends your API key with each question.

## Compatibility

Directus 10.10 and later, including Directus 11 and Directus 12.

## Support

hello@asyntai.com
