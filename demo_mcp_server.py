#!/usr/bin/env python3
"""
Demo MCP Server - A simple Model Context Protocol server for learning purposes.

This server demonstrates the basic structure of an MCP server by providing
simple tools that Claude can interact with.
"""

import asyncio
from datetime import datetime
from mcp.server import Server
from mcp.types import Tool, TextContent
import mcp.server.stdio

# Create the MCP server instance
app = Server("demo-mcp-server")


@app.list_tools()
async def list_tools() -> list[Tool]:
    """
    List all available tools provided by this server.

    This function is called by MCP to discover what tools are available.
    Each tool has a name, description, and input schema.
    """
    return [
        Tool(
            name="calculate",
            description="Perform basic arithmetic calculations (add, subtract, multiply, divide)",
            inputSchema={
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide"],
                        "description": "The arithmetic operation to perform",
                    },
                    "a": {
                        "type": "number",
                        "description": "First number",
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number",
                    },
                },
                "required": ["operation", "a", "b"],
            },
        ),
        Tool(
            name="get_current_time",
            description="Get the current date and time",
            inputSchema={
                "type": "object",
                "properties": {
                    "timezone": {
                        "type": "string",
                        "description": "Timezone (e.g., 'UTC', 'Asia/Shanghai'). Defaults to local time.",
                        "default": "local",
                    },
                    "format": {
                        "type": "string",
                        "enum": ["full", "date", "time"],
                        "description": "Format of the output",
                        "default": "full",
                    },
                },
                "required": [],
            },
        ),
        Tool(
            name="analyze_text",
            description="Analyze text and return statistics (word count, character count, etc.)",
            inputSchema={
                "type": "object",
                "properties": {
                    "text": {
                        "type": "string",
                        "description": "The text to analyze",
                    },
                },
                "required": ["text"],
            },
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Handle tool calls from Claude.

    This function is called when Claude invokes one of our tools.
    We route the call to the appropriate handler based on the tool name.
    """
    if name == "calculate":
        return await handle_calculate(arguments)
    elif name == "get_current_time":
        return await handle_get_current_time(arguments)
    elif name == "analyze_text":
        return await handle_analyze_text(arguments)
    else:
        raise ValueError(f"Unknown tool: {name}")


async def handle_calculate(arguments: dict) -> list[TextContent]:
    """Handle calculator tool calls."""
    operation = arguments["operation"]
    a = arguments["a"]
    b = arguments["b"]

    try:
        if operation == "add":
            result = a + b
        elif operation == "subtract":
            result = a - b
        elif operation == "multiply":
            result = a * b
        elif operation == "divide":
            if b == 0:
                return [TextContent(type="text", text="Error: Division by zero")]
            result = a / b
        else:
            return [TextContent(type="text", text=f"Unknown operation: {operation}")]

        return [
            TextContent(
                type="text",
                text=f"Calculation result: {a} {operation_symbol(operation)} {b} = {result}",
            )
        ]
    except Exception as e:
        return [TextContent(type="text", text=f"Error in calculation: {str(e)}")]


def operation_symbol(operation: str) -> str:
    """Get the symbol for an operation."""
    symbols = {
        "add": "+",
        "subtract": "-",
        "multiply": "×",
        "divide": "÷",
    }
    return symbols.get(operation, operation)


async def handle_get_current_time(arguments: dict) -> list[TextContent]:
    """Handle get current time tool calls."""
    timezone = arguments.get("timezone", "local")
    format_type = arguments.get("format", "full")

    try:
        if timezone == "local":
            now = datetime.now()
        else:
            # For simplicity, we'll just use UTC if specified
            # In a real app, you'd use pytz or zoneinfo
            now = datetime.utcnow()

        if format_type == "full":
            time_str = now.strftime("%Y-%m-%d %H:%M:%S")
        elif format_type == "date":
            time_str = now.strftime("%Y-%m-%d")
        elif format_type == "time":
            time_str = now.strftime("%H:%M:%S")
        else:
            time_str = str(now)

        return [
            TextContent(
                type="text",
                text=f"Current time ({timezone}): {time_str}",
            )
        ]
    except Exception as e:
        return [TextContent(type="text", text=f"Error getting time: {str(e)}")]


async def handle_analyze_text(arguments: dict) -> list[TextContent]:
    """Handle text analysis tool calls."""
    text = arguments["text"]

    words = text.split()
    chars = len(text)
    chars_no_spaces = len(text.replace(" ", ""))
    lines = text.count("\n") + 1

    analysis = f"""Text Analysis:
- Word count: {len(words)}
- Character count: {chars}
- Characters (no spaces): {chars_no_spaces}
- Line count: {lines}
- Average word length: {chars_no_spaces / len(words):.2f} characters" if words else "N/A"
"""

    return [TextContent(type="text", text=analysis)]


async def main():
    """Main entry point for the MCP server."""
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options(),
        )


def run():
    """Synchronous entry point for MCP server."""
    asyncio.run(main())


if __name__ == "__main__":
    run()
