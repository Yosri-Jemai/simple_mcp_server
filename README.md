# 🧮 Calculator Agent — MCP + Groq

A project demonstrating how to connect an AI agent to external tools using the **Model Context Protocol (MCP)**.

The project combines a Python MCP server with a Groq-powered LLM (`openai/gpt-oss-120b`). The agent can answer general questions directly or use calculator tools when mathematical operations are required.

---

## 🎯 Project Overview

An LLM can understand questions and generate responses, but it cannot automatically execute Python functions or interact with external systems.

This is where **tools** become useful.

In this project, we build a simple calculator MCP server that exposes four tools:

- `add`
- `substract`
- `multiply`
- `devide`

A Python agent connects to this server, discovers its available tools, and makes them available to the Groq model.

The model decides whether a tool is needed based on the user's question.

### 💡 Example

**User:** What is RAG?

The agent sends the question to the model, which answers directly without using a calculator.

**User:** Calculate 25 × 4.

The model decides to call the `multiply` tool. The agent executes that tool through MCP and sends the result back to the model.

**Assistant:** 25 × 4 = 100.

---

## 🏗️ Architecture

The project has three main components:

| Component | Responsibility |
|---|---|
| **Groq LLM** | Understands the question and decides whether to use a tool. |
| **Python Agent (MCP Client)** | Connects to the MCP server, discovers tools, and executes requested tool calls. |
| **Calculator MCP Server** | Exposes calculator functions and executes them. |

### Communication flow

```mermaid
flowchart TD
    A["👤 User"] --> B["Python Agent"]
    B --> C["Groq LLM"]
    C --> D{"Tool needed?"}
    D -->|No| E["Generate direct answer"]
    D -->|Yes| F["Request tool call"]
    F --> B
    B --> G["MCP Client"]
    G <-->|MCP over stdio| H["Calculator MCP Server"]
    H --> I["Execute add() or multiply()"]
    I --> G
    G --> B
    B --> C
    C --> J["Final response"]
    E --> J
    J --> A
```

### 🔄 How it works step by step

1. **Start the MCP server:** The Python agent launches the calculator server as a subprocess.
2. **Establish a connection:** The MCP client connects to the server using standard input/output (`stdio`).
3. **Initialize the session:** The client and server perform the MCP initialization handshake.
4. **Discover tools:** The client requests the available tools using `list_tools()`.
5. **Convert tool definitions:** The agent converts MCP tool descriptions and input schemas into the function-tool format expected by Groq.
6. **Send the question:** The agent sends the user's question and available tool definitions to the LLM.
7. **Make a decision:** The LLM either answers directly or requests a tool call.
8. **Execute the tool:** If a tool is requested, the agent calls it through the MCP client using `call_tool()`.
9. **Return the result:** The tool output is sent back to the LLM.
10. **Generate the answer:** The LLM uses the result to produce a natural-language response.

---

## 📁 Project Structure

```text
calculator-agent/
│
├── app/
│   ├── main.py          # Application entry point
│   ├── agent.py         # LLM interaction and MCP tool execution
│   └── config.py        # Model and application configuration
│
├── calculator_server/
│   └── server.py        # Calculator MCP server and its tools
│
├── .env                 # API key (not committed to Git)
├── .env.example         # Example environment variables
├── .gitignore           # Files excluded from Git
├── requirements.txt     # Python dependencies
└── README.md
```

### File responsibilities

- **`main.py`**: Starts the MCP server connection, initializes the session, discovers tools, and manages the user interaction loop.
- **`agent.py`**: Communicates with Groq, converts MCP tools into function definitions, handles tool calls, and returns the final answer.
- **`config.py`**: Stores configuration such as the API key, model name, base URL, and system prompt.
- **`server.py`**: Defines the calculator tools using FastMCP and exposes them through the MCP protocol.


## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| MCP | Standardized communication between the agent and external tools |
| FastMCP | Simplifies the creation of MCP servers |
| Groq API | Provides access to the language model |
| GPT-OSS-120B | Model used for understanding questions and deciding on tool calls |
| OpenAI Python SDK | Communicates with Groq through its OpenAI-compatible API |
| python-dotenv | Loads environment variables from `.env` |
| asyncio | Manages asynchronous MCP communication |


## 🧠 Key Concepts Learned

This project demonstrates several important concepts:

- **MCP Server:** Exposes tools that other applications can use.
- **MCP Client:** Connects to an MCP server and communicates with it.
- **MCP Host:** The application that manages the MCP client connection. Here, the Python agent application acts as the host.
- **Tool Discovery:** Allows the client to retrieve available tools and their input schemas.
- **Function Calling:** Allows an LLM to request the execution of a function.
- **Tool Execution:** The agent receives the LLM's request and invokes the corresponding MCP tool.
- **Tool Results:** The result is returned to the LLM so it can generate a final response.

### MCP vs. Function Calling

These concepts work together, but they are not the same:

- **Function Calling** is how the LLM requests that a function be executed.
- **MCP** is the protocol used by the application to discover and communicate with external tools.

In this project, Groq handles the model's function-calling decisions, while MCP handles communication with the calculator server.
