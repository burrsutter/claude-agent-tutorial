# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a tutorial project for learning the Claude Agent SDK (`claude-agent-sdk`). The repository contains example agents demonstrating how to build interactive applications that communicate with Claude Code programmatically.

**Project Structure:**
- `agent-hello/`: Contains example agents demonstrating SDK usage patterns
  - `hello_agent.py`: Simple example using the `query()` function for one-shot interactions

## Environment Setup

The project uses a Python virtual environment:

```bash
# Activate the virtual environment
source .venv/bin/activate

# Install/update the Claude Agent SDK
pip install claude-agent-sdk
```

**Prerequisites:**
- Claude Code CLI must be installed: `npm install -g @anthropic-ai/claude-code`
- API key may be required (export `ANTHROPIC_API_KEY` or use Google Vertex setup)

## Running Example Agents

```bash
# Run the hello world example agent
python agent-hello/hello_agent.py
```

## Claude Agent SDK Basics

The SDK provides two main approaches for interacting with Claude Code:

1. **ClaudeSDKClient**: For bidirectional, stateful conversations
   - Use for chat interfaces, interactive debugging, multi-turn conversations
   - Supports streaming, interrupts, and dynamic message sending
   - Maintains conversation context across messages

2. **query() function**: For simple one-shot queries
   - Use for batch processing, fire-and-forget scripts
   - Suitable when all inputs are known upfront
   - Stateless operations

Key SDK components:
- `ClaudeSDKClient`: Main client for interactive sessions
- `AgentDefinition`: Configuration for custom agents
- `ClaudeAgentOptions`: Configuration options including hooks, MCP servers, tool permissions
- Hook events: `user-prompt-submit`, `pre-tool-use`, `post-tool-use`, `pre-compact`, `stop`, `subagent-stop`

## Development Notes

- The SDK client maintains a persistent async task group from `connect()` to `disconnect()`
- Cannot use a single client instance across different async runtime contexts
- Complete all client operations within the same async context where connected
- When using `can_use_tool` callback, must use streaming mode (AsyncIterable prompt)
- `can_use_tool` and `permission_prompt_tool_name` are mutually exclusive
