import json
from openai import OpenAI

from config import API_KEY, BASE_URL, MODEL, SYSTEM_PROMPT

client = OpenAI(
    api_key=API_KEY,
    base_url=BASE_URL
)

def convert_mcp_tools(mcp_tools):

    groq_tools = []

    for tool in mcp_tools.tools:

        groq_tools.append({
            "type": "function",
            "name": tool.name,
            "description": tool.description or "",
            "parameters": tool.input_schema,
            "strict": False
        })

    return groq_tools

async def get_response(question, session, groq_tools):

    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_PROMPT,
        input=question,
        tools=groq_tools,
        tool_choice="auto",
        max_output_tokens=300
    )

    conversation = [
        {"role": "user", "content": question}
    ]

    while True:

        function_calls = [
            item for item in response.output
            if item.type == "function_call"
        ]

        if not function_calls:
            return response.output_text

        conversation.extend(response.output)

        for call in function_calls:

            arguments = json.loads(call.arguments)

            print(f"\n[MCP] Calling: {call.name}")

            result = await session.call_tool(
                call.name,
                arguments=arguments
            )

            result_text = json.dumps([
                content.model_dump()
                for content in result.content
            ])

            conversation.append({
                "type": "function_call_output",
                "call_id": call.call_id,
                "output": result_text
            })

        response = client.responses.create(
            model=MODEL,
            instructions=SYSTEM_PROMPT,
            input=conversation,
            tools=groq_tools,
            tool_choice="auto",
            max_output_tokens=300
        )