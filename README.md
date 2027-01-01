# MCP Secure Context Demo

A minimal, production-oriented Model Context Protocol (MCP) server that demonstrates **controlled context exposure** — giving an AI agent access to context without unrestricted access to the underlying system.

![How it works](images/how-it-works.jpg)

## The problem it solves

When you connect an LLM to tools, every tool is a potential attack surface. Prompt injection, data exfiltration, and unintended system access all start with a tool that returns too much or accepts too little scrutiny. This demo shows the defensive pattern: narrow scopes, validated input, sanitized output.

## Architecture flow

1. **Client** (Claude Desktop, Cursor, any MCP host) requests a tool
2. **Server** (`server.py`) exposes only `get_context_summary` — one tool, one purpose
3. **Validator** (`tools/context_tools.py`) rejects topics over 100 chars or containing control characters
4. **Tool** returns a high-level summary — never raw logs, credentials, or internal paths

## Demo

Short clips showing the full flow (server start → validated call → security scan → malicious input blocked).

| Step | Description | Video |
|------|-------------|-------|
| 1 | Start MCP server and accept connection | [01-start-mcp-server.mp4](demos/01-start-mcp-server.mp4) |
| 2 | Architecture flow (Client → Server → Validator) | [02-architecture-flow.mp4](demos/02-architecture-flow.mp4) |
| 3 | Validated tool call with length & character checks | [03-validated-tool-call.mp4](demos/03-validated-tool-call.mp4) |
| 4 | High-level security scan report | [04-security-scan.mp4](demos/04-security-scan.mp4) |
| 5 | Validation code (`validate_input_data`) | [05-validation-code.mp4](demos/05-validation-code.mp4) |
| 6 | Malicious input detected and blocked | [06-malicious-input-blocked.mp4](demos/06-malicious-input-blocked.mp4) |
| 7 | Title: Validation is the boundary | [07-demo-title.mp4](demos/07-demo-title.mp4) |

> **Validation is the boundary.**

## What this shows

- Tools with explicit, narrow scopes
- Input validation before any processing
- No leakage of internal architecture or sensitive data
- Clean separation between server and tool logic

## What happens if you skip validation

Remove `validate_input` and the tool accepts arbitrary strings: embedded null bytes, ANSI escape sequences for terminal injection, or a 10KB payload designed to bloat the context window and degrade the model's reasoning. In a real deployment that same gap becomes a prompt injection vector — the model echoes attacker-controlled text back into privileged tool calls. Validation is not decoration; it is the boundary.

## Quick start

```bash
pip install -r requirements.txt
python server.py
```

Connect with any MCP-compatible client.

## Security notes

- All tools enforce length and character restrictions on input
- Responses contain only high-level summaries
- No direct file system, network, or database access in this demo

Built as a portfolio example of safe AI agent integration.
