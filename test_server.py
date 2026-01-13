#!/usr/bin/env python3
"""
Simple test script to verify the MCP server tools are correctly defined.
"""

import asyncio
from demo_mcp_server import list_tools


async def test_tools():
    """Test that all tools are properly defined."""
    print("Testing MCP Server Tools...\n")

    tools = await list_tools()

    print(f"Found {len(tools)} tools:\n")

    for tool in tools:
        print(f"📦 Tool: {tool.name}")
        print(f"   Description: {tool.description}")
        print(f"   Required params: {', '.join(tool.inputSchema.get('required', []))}")
        print(f"   Properties:")
        for prop_name, prop_details in tool.inputSchema.get('properties', {}).items():
            prop_type = prop_details.get('type', 'unknown')
            prop_desc = prop_details.get('description', 'No description')
            print(f"      - {prop_name} ({prop_type}): {prop_desc}")
        print()

    # Example calls
    print("\n" + "="*60)
    print("Example Usage:")
    print("="*60)

    print("\n1. Calculate 123 × 456:")
    print("   Tool: calculate")
    print("   Arguments: {\"operation\": \"multiply\", \"a\": 123, \"b\": 456}")

    print("\n2. Get current time:")
    print("   Tool: get_current_time")
    print("   Arguments: {\"format\": \"full\"}")

    print("\n3. Analyze text:")
    print('   Tool: analyze_text')
    print('   Arguments: {\"text\": \"Hello, this is a test!\"}')


if __name__ == "__main__":
    asyncio.run(test_tools())
