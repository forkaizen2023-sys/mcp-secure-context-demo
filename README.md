# MCP Secure Context Demo

A minimal, production-oriented Model Context Protocol (MCP) server that demonstrates **controlled context exposure**.

![How it works](images/how-it-works.jpg)

## What this shows

- Tools with explicit, narrow scopes
- Input validation before any processing
- No leakage of internal architecture or sensitive data
- Clean separation between server and tool logic

## What a client gets

A working example of how to give an AI agent access to context **without** giving it unrestricted access to the underlying system.

## Quick start

```bash
pip install -r requirements.txt
python server.py
```

Connect with any MCP-compatible client (Claude Desktop, Cursor, etc.).

## Security notes

- All tools enforce length and character restrictions on input
- Responses contain only high-level summaries
- No direct file system, network, or database access in this demo

Built as a portfolio example of safe AI agent integration.
