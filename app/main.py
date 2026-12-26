from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
from langchain_groq import ChatGroq
from pathlib import Path
from dotenv import load_dotenv
import os
load_dotenv()

db_url = str(
    Path(__file__).resolve().parent.parent / "mcp_servers" / "db.py"
)

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=os.getenv('api_key'))

client = MultiServerMCPClient({
    'expense': {
        'command' : 'python',
        'args' : [db_url],
        'transport': 'stdio'
    }
})
async def get_tools():
    tools = await client.get_tools()
    return tools

if __name__ == "__main__":

    tools = asyncio.run(get_tools())
    tool_mapping = {tool.name : tool for tool in tools}
    llm_with_tools = llm.bind_tools(tools)
    while(True):
        message = input("enter your message: ")
        response = llm_with_tools.invoke(message)
        if len(response.tool_calls) == 0:
            print("reply:", response.content)
        else:
            tool_calls_response = []
            print("reply: ", response.tool_calls)
            for tool in response.tool_calls:
                actual_tool = tool_mapping[tool["name"]]
                tool_calls_response.append(asyncio.run(actual_tool.ainvoke(tool)))
            print("tool_reply: ", tool_calls_response)
            print("reply: ", llm_with_tools.invoke(f"{[message, response, tool_calls_response]}"))
        print("\n", "="*100, "\n")
        if(message == "exit"):
            break