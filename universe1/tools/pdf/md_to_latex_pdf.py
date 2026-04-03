import os
import subprocess
from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import UserMessage

load_dotenv()


async def md_to_latex_pdf(markdown_text: str, output_name: str = "output"):
    """
    Markdown → LaTeX (via OpenRouter LLM) → PDF
    """

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return {"error": "Missing OPENROUTER_API_KEY"}

    model_client = OpenAIChatCompletionClient(
        model="nvidia/nemotron-3-super-120b-a12b:free",
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1",
        model_info={
            "vision": False,
            "function_calling": True,
            "json_output": False,
            "family": "unknown",
            "structured_output": False,
        },
    )

    # STEP 1: Markdown → LaTeX
    prompt = f"""
Convert the following Markdown into clean LaTeX.
Return ONLY valid LaTeX code.

Markdown:
{markdown_text}
"""

    response = await model_client.create(
        messages=[UserMessage(content=prompt, source="user")]
    )

    latex_code = response.content

    # STEP 2: Save .tex
    tex_file = f"{output_name}.tex"
    with open(tex_file, "w", encoding="utf-8") as f:
        f.write(latex_code)

    # STEP 3: Compile PDF
    try:
        subprocess.run(
            ["pdflatex", tex_file],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL
        )
    except Exception as e:
        return {"error": f"LaTeX compilation failed: {str(e)}"}

    return {
        "status": "success",
        "pdf_file": f"{output_name}.pdf"
    }