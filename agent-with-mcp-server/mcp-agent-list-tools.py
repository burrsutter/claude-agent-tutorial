#!/usr/bin/env python3
import anyio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock

async def main():
    # Configure the agent with MCP server connection
    options = ClaudeAgentOptions(
        system_prompt="You are a helpful assistant with access to MCP server tools.",
        max_turns=5,
        mcp_servers={
            "local-mcp-server": {
                "type": "http",
                "url": "http://localhost:9001/mcp"
            }
        }
    )

    # Example query that could use MCP server tools
    prompt = "Hello! Can you tell me what tools are available from the MCP server?"

    print("Connecting to MCP server at http://localhost:9001/mcp...")
    print(f"Sending query: {prompt}\n")

    async for message in query(prompt=prompt, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)

if __name__ == "__main__":
    anyio.run(main)
