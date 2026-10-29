#!/usr/bin/env python3
"""Example MCP Client connecting to the local SQLite Knowledge Base MCP Server over stdio."""

import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def run_client() -> None:
    server_params = StdioServerParameters(
        command="python3", args=["mcp_sqlite_server.py"]
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print(f"Available MCP tools: {[t.name for t in tools.tools]}")
            result = await session.call_tool(
                "query_knowledge",
                {"sql": "SELECT * FROM knowledge WHERE tags LIKE '%agent%'"},
            )
            print(result.content[0].text)

if __name__ == "__main__":
    asyncio.run(run_client())
