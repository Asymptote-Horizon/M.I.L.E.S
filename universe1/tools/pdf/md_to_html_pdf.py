import os
import pdfkit
from dotenv import load_dotenv
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_core.models import UserMessage

load_dotenv()


async def md_to_html_pdf(markdown_text: str, output_name: str = "output"):
    """
    Markdown → HTML (via OpenRouter LLM) → PDF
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

    # STEP 1: Markdown → HTML
    prompt = f"""
Convert the following Markdown into clean HTML.
Return ONLY valid HTML code.

Markdown:
{markdown_text}
"""

    response = await model_client.create(
        messages=[UserMessage(content=prompt, source="user")]
    )

    html_code = response.content

    html_file = f"{output_name}.html"
    pdf_file = f"{output_name}.pdf"

    # STEP 2: Save HTML
    with open(html_file, "w", encoding="utf-8") as f:
        f.write(html_code)

    # STEP 3: Convert to PDF
    try:
        pdfkit.from_file(html_file, pdf_file)
    except Exception as e:
        return {"error": f"HTML to PDF failed: {str(e)}"}

    return {
        "status": "success",
        "pdf_file": pdf_file
    }