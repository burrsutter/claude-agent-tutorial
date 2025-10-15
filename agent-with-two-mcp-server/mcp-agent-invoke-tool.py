#!/usr/bin/env python3
import anyio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock

async def main():
    # Configure the agent with MCP server connection
    options = ClaudeAgentOptions(
        system_prompt="You are a helpful assistant with access to MCP server tools.",
        max_turns=5,
        allowed_tools=["mcp__customer-mcp-server__search_customers", "mcp__orders-mcp-server-2__fetch_order_history",],
        mcp_servers={
            "customer-mcp-server": {
                "type": "http",
                "url": "http://localhost:9001/mcp"
            },
            "orders-mcp-server-2": {
                "type": "http",
                "url": "http://localhost:9002/mcp"
            }
        }
    )

    # Example query that could use MCP server tools
    prompt = "what are the orders for customer thomashardy@example.com?"

    
    print(f"Sending query: {prompt}\n")

    async for message in query(prompt=prompt, options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)

if __name__ == "__main__":
    anyio.run(main)
