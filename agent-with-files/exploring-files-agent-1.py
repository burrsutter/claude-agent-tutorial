import anyio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock

async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are a helpful assistant that uses only the contents of ./files to answer user questions",
        allowed_tools=["Read", "Bash"],
        max_turns=3
    )
    
    async for message in query(prompt="how do I replace windows with linux?", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)

if __name__ == "__main__":
    anyio.run(main)