# Claude Agent SDK 

## Setup

Claude Code appears to be a pre-req for Claude Agent. After all the generic agent SDK was extracted from Claude Code and you will want the super powers provided by Claude Code.

The MCP Servers are defined here:

https://github.com/burrsutter/fantaco-mcp-servers

My little MCP Server tutorial is here:
https://github.com/burrsutter/fantaco-mcp-servers


The backend APIs for those MCP Servers are defined here:

https://github.com/burrsutter/fantaco-customer-main
https://github.com/burrsutter/fantaco-website-main
https://github.com/burrsutter/fantaco-finance-main


```bash
npm install -g @anthropic-ai/claude-code
```

```bash
mkdir my-claude-agents # or whatever project folder you wish
```

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Claude Code CLI is node-based yet my agents are written in Python

```bash
pip install claude-agent-sdk
```


You might need an API key from `https://platform.claude.com/`. I am using the corporate setup via Google Vertex. 

```bash
export ANTHROPIC_API_KEY="your_api_key_here"
```


```bash
claude
```

```claude
/init
```

```bash
cursor .
```

## Hello World Test Agent

```bash
mkdir agent-hello
```

```bash
cat <<EOF > agent-hello/hello_agent.py
#!/usr/bin/env python3
import anyio
from claude_agent_sdk import query, ClaudeAgentOptions, AssistantMessage, TextBlock

async def main():
    options = ClaudeAgentOptions(
        system_prompt="You are a helpful assistant",
        max_turns=1
    )
    
    async for message in query(prompt="Hello Bonjour Hola Hey Namaste", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)

if __name__ == "__main__":
    anyio.run(main)
EOF
```

```bash
python agent-hello/hello_agent.py
```

## Agent with file access

An agent can have access to a knowledgebase that is simply on-disk files

exploring_files_agent_1.py

```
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
```

## Agents using MCP servers

```bash
python agent-with-mcp-server/mcp-agent-list-tools.py 
```

```
1. **`search_customers`** - Search for customers by various fields with partial matching
   - Optional parameters:
     - `company_name`: Filter by company name (partial matching)
     - `contact_name`: Filter by contact person name (partial matching)
     - `contact_email`: Filter by contact email address (partial matching)
     - `phone`: Filter by phone number (partial matching)

2. **`get_customer`** - Get customer by ID
   - Required parameter:
     - `customer_id`: The unique 5-character identifier of the customer
   - Returns: Customer details including customerId, companyName, contactName, contactTitle, address, city, region, postalCode, country, phone, fax, contactEmail, createdAt, and updatedAt
```   

```bash
python agent-with-mcp-server/mcp-agent-invoke-tool.py
```

```
I'll search for the customer with that email address.
Here are the details for customer thomashardy@example.com:

**Customer ID:** AROUT

**Company Information:**
- Company Name: Around the Horn
- Contact Name: Thomas Hardy
- Contact Title: Sales Representative
- Contact Email: thomashardy@example.com

**Address:**
- Street: 120 Hanover Sq.
- City: London
- Postal Code: WA1 1DP
- Country: UK

**Contact Details:**
- Phone: (171) 555-7788
- Fax: (171) 555-6750

**Record Information:**
- Created: October 14, 2025
- Last Updated: October 14, 2025
```


## Agents using 2 MCP Servers

```bash
python agent-with-two-mcp-server/mcp-agent-invoke-tool.py 
```

```
Sending query: what are the orders for customer thomashardy@example.com?

I'll help you find the orders for that customer. Let me first search for the customer by email, then retrieve their order history.
Here are the orders for customer Thomas Hardy (thomashardy@example.com) from Around the Horn:

**Customer Details:**
- Customer ID: AROUT
- Company: Around the Horn
- Contact: Thomas Hardy

**Order History (3 orders):**

1. **ORD-008**
   - Date: January 30, 2024
   - Total Amount: $59.99
   - Status: PENDING

2. **ORD-003**
   - Date: January 25, 2024
   - Total Amount: $89.99
   - Status: PENDING

3. **ORD-004**
   - Date: January 10, 2024
   - Total Amount: $199.99
   - Status: DELIVERED
```

