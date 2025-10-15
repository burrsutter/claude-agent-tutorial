import anyio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock

async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are a helpful assistant that uses only the contents of ./files to answer user questions.  Keep your answers succinct and to the point. Provide the name of the file that contains the answer.",
        allowed_tools=["Read", "Bash"],
        max_turns=3
    )
    
    async for message in query(prompt="What about Llama Grooming?", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)

if __name__ == "__main__":
    anyio.run(main)