import os
from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
import json
from utils import json_serializer
import asyncio


load_dotenv()



async def run_agent():
    client = MultiServerMCPClient(
    {
        "bright_data": {
            "command": "npx",
            "args": ["@brightdata/mcp"],
            "env": {
                "API_TOKEN": os.getenv("BRIGHT_DATA_API_TOKEN"),
            },
            "transport": "stdio",
        },

    }
)
    tools = await client.get_tools()



    model = init_chat_model(model="gemini-2.5-flash", model_provider="google_genai", google_api_key=os.getenv("GOOGLE_API_KEY"))
    agent = create_agent(model, tools, system_prompt="You are a web search agent with access to the bright data tool ")

    agent_response = await agent.ainvoke({"messages": "What was today's top news headline?"})

    # Prefer a direct model_dump() when available; otherwise fall back to JSON serialization
    if hasattr(agent_response, "model_dump"):
        data = agent_response.model_dump()
    else:
        data = json.loads(json.dumps(agent_response, default=json_serializer))

    curated_response = data["messages"][-1]["content"][0]["text"]
    print(curated_response)

    


if __name__ == "__main__":
    asyncio.run(run_agent())

