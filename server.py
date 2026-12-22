"""
MCP Server – Controlled Context Demo
Demonstrates safe tool scoping and input validation.
"""

import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from tools.context_tools import get_context_summary, validate_input

app = Server("secure-context-demo")

@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="get_context_summary",
            description="Returns a controlled, non-sensitive summary of the current working context. Does not expose raw internal data.",
            inputSchema={
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "Topic to summarize (max 100 chars)"}
                },
                "required": ["topic"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "get_context_summary":
        topic = arguments.get("topic", "")
        if not validate_input(topic):
            return [TextContent(type="text", text="Invalid input: topic too long or contains disallowed characters.")]
        
        summary = get_context_summary(topic)
        return [TextContent(type="text", text=summary)]
    
    return [TextContent(type="text", text=f"Unknown tool: {name}")]

async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())
