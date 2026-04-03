import asyncio
import os
import sys
import warnings

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Suppress AutoGen's model mismatch warning (common with OpenRouter)
warnings.filterwarnings("ignore", message="Resolved model mismatch.*")

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient


# 1. Define a basic tool
async def get_weather(city: str) -> str:
    """Fetches the current weather for a specific city."""
    return f"The weather in {city} is suspiciously sunny at 25°C."


async def main():
    # 2. Load API keys
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")

    if not openrouter_key and not openai_key:
        print("❌ No API key found. Set OPENAI_API_KEY or OPENROUTER_API_KEY in your .env file.")
        sys.exit(1)

    # 3. Configure provider
    if openrouter_key:
        api_key = openrouter_key
        base_url = "https://openrouter.ai/api/v1"
        model = "nvidia/nemotron-3-super-120b-a12b:free"
    else:
        api_key = openai_key
        base_url = "https://api.openai.com/v1"
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    # 4. Create model client
    model_client = OpenAIChatCompletionClient(
        model=model,
        api_key=api_key,
        base_url=base_url,
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": True,
            "family": "unknown",
            "structured_output": False,
        },
    )

    # 5. Create agent
    snarky_agent = AssistantAgent(
        name="SnarkyWeatherBot",
        model_client=model_client,
        tools=[get_weather],
        system_message=(
            "You are a grumpy, sarcastic weather bot. "
            "You hate your job and find humans' obsession with the weather annoying. "
            "Use the 'get_weather' tool when asked about weather, but complain about it."
        ),
    )

    # 6. Run agent (clean output)
    try:
        result = await snarky_agent.run(task="What is the weather in Pune?")
        
        # Print only final response
        final_msg = result.messages[-1]
        if hasattr(final_msg, "content"):
            print("\n🤖", final_msg.content)

    except Exception as e:
        print("\n❌ Error:", str(e))
        print("\nTroubleshooting:")
        print("- Check your API key in .env")
        print("- For OpenRouter: ensure model is enabled in https://openrouter.ai/settings")
        print("- Try a different model if needed")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())