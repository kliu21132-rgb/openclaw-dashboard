---
name: summarize
description: Summarize URLs, PDFs, images, audio, and YouTube videos using the summarize CLI. Use when the user wants to summarize web pages, documents, or video content.
metadata:
---

# Summarize

Fast CLI to summarize URLs, local files, and YouTube links.

## Quick start

```bash
summarize "https://example.com" --length short
summarize "/path/to/file.pdf"
summarize "https://youtu.be/dQw4w9WgXcQ" --youtube auto
```

## Model + keys

Set the API key for your chosen provider:

- OpenAI: `OPENAI_API_KEY`
- Anthropic: `ANTHROPIC_API_KEY`
- xAI: `XAI_API_KEY`
- Google: `GEMINI_API_KEY`

Default model is configured in `~/.summarize/config.json`.

## Useful flags

- `--length short|medium|long|xl|xxl|<chars>` - Control summary length
- `--max-output-tokens <count>` - Limit output tokens
- `--extract-only` - Extract content without summarizing (URLs only)
- `--json` - Machine readable output
- `--firecrawl auto|off|always` - Fallback extraction for blocked sites
- `--youtube auto` - YouTube transcript extraction

## Config

Optional config file: `~/.summarize/config.json`

```json
{ "model": "openai/gpt-4o-mini" }
```
