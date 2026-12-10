import asyncio
import sys

from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from agent import get_response, convert_mcp_tools

SERVER_PATH = (
    Path(__file__).resolve().parent.parent
    / "calculator_server"
    / "server.py"
)

async def main():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=[str(SERVER_PATH)]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # DISCOVER TOOLS
            mcp_tools = await session.list_tools()

            groq_tools = convert_mcp_tools(mcp_tools)

            while True:

                question = input("\nUser: ")

                if question.lower().strip() == "exit":
                    break

                try:
                    answer = await get_response(
                        question,
                        session,
                        groq_tools
                    )

                    print(f"\nAssistant: {answer}")

                except Exception as e:
                    print(f"Error: {e}")

if __name__ == "__main__":
    asyncio.run(main())