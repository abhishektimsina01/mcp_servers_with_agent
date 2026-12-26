# from langchain_groq import ChatGroq
# from langgraph.graph import START, END, StateGraph
# from langchain_core.prompts import PromptTemplate
# from typing import TypedDict, Literal, Annotated
# from pydantic import BaseModel, Field
# from langchain_core.output_parsers import PydanticOutputParser
# from langchain_core.messages import HumanMessage, BaseMessage, AIMessage
# import operator
# from langchain_core.tools import tool
from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
from pathlib import Path
import os

db_url = str(
    Path(__file__).resolve().parent.parent / "mcp_servers" / "db.py"
)

async def get_tools():
    client = MultiServerMCPClient({
        'expense': {
            'command' : 'python',
            'args' : [db_url],
            'transport': 'stdio'
        }
    })
    tools = await client.get_tools()
    
asyncio.run(get_tools())