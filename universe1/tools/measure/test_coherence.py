import asyncio
from coherence import measure_coherence


async def fake_llm_call():
    input_text = "Who is the current Prime Minister of India?"
    output_text = "Paris is the capital of France. It is famous for the Eiffel Tower. Also, I like cheese."

    result = await measure_coherence(input_text, output_text)

    print("\nLLM TOOL RESPONSE:\n")

    print(f"Score: {result['score']}")
    print(f"Reason: {result['reason']}")


if __name__ == "__main__":
    asyncio.run(fake_llm_call())