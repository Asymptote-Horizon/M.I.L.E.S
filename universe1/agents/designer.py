import asyncio
import os
import sys
import warnings

from dotenv import load_dotenv

# Add the workspace root to sys.path so we can import universe1
workspace_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
if workspace_root not in sys.path:
    sys.path.append(workspace_root)

from universe1.tools.web.extract_webpage import extract_webpage
from universe1.tools.web.get_top_results import get_top_results
# Load environment variables from .env
load_dotenv()

# Suppress AutoGen's model mismatch warning (common with OpenRouter)
warnings.filterwarnings("ignore", message="Resolved model mismatch.*")

from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from rich.console import Console
from rich.markdown import Markdown

# Initialize Rich Console
console = Console()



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
    r1 = AssistantAgent(
        name="ResearcherBot",
        model_client=model_client,
        tools=[get_top_results, extract_webpage],
        system_message=(
            "Act as an Expert Investigative Journalist. Gather a broad overview of the topic from reputable news sources, official reports, and high-authority forums. "
            "Focus on the 'Who, What, Where, and Why' of the query. "
            "Write the final response naturally without including any URLs, links, or references to the websites you visited."
        )
    )

    # 6. Run agent (clean output)
    try:
        # We can stream or just print formatted output at the end
        console.print("[bold cyan]🤖 ResearcherBot is investigating: 'is dhurandhar a propaganda film?'...[/bold cyan]")
        result = await r1.run(task="is dhurandhar a propaganda film?")
        
        console.rule("[bold green]Final Verdict[/bold green]")
        
        # Iterate backwards to find the last actual text message from the Assistant
        final_text = None
        for msg in reversed(result.messages):
            # Check for a string response that isn't just stringified JSON/Lists from tool outputs
            if msg.source == r1.name and hasattr(msg, "content") and isinstance(msg.content, str):
                if msg.content.strip().startswith("[{") and "'title':" in msg.content:
                    continue
                final_text = msg.content
                break
                
        if final_text:
            md = Markdown(final_text)
            console.print(md)
        else:
            # If the agent only performed a tool call and didn't synthesize the answer, we prompt it again
            summary_result = await r1.run(task="Now that you have the search results, synthesize them into a well-formatted journalistic summary without printing any raw lists, json, or website links.")
            
            for msg in reversed(summary_result.messages):
                if msg.source == r1.name and hasattr(msg, "content") and isinstance(msg.content, str):
                    console.print(Markdown(msg.content))
                    break
                
        console.rule()

    except Exception as e:
        print("\n❌ Error:", str(e))
        print("\nTroubleshooting:")
        print("- Check your API key in .env")
        print("- For OpenRouter: ensure model is enabled in https://openrouter.ai/settings")
        print("- Try a different model if needed")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())