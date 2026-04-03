import os

# Kill telemetry + noisy logs
os.environ["DEEPEVAL_TELEMETRY_OPT_OUT"] = "YES"
os.environ["CONFIDENT_AI_IMP_VERBOSE"] = "OFF"
os.environ["RICH_DISABLE"] = "1"  # 👈 IMPORTANT: disables spinner rendering

from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.models.base_model import DeepEvalBaseLLM
from openai import OpenAI


class OpenRouterJudge(DeepEvalBaseLLM):
    def __init__(self, model_name):
        self.model_name = model_name
        self.client = OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=os.getenv("OPENROUTER_API_KEY")
        )

    def load_model(self):
        return self.client

    def generate(self, prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    async def a_generate(self, prompt: str) -> str:
        return self.generate(prompt)

    def get_model_name(self):
        return self.model_name


async def measure_coherence(input_text: str, output_text: str):
    """
    Measures coherence of an LLM output.
    Returns score + reasoning.
    """

    judge = OpenRouterJudge(
        model_name="liquid/lfm-2.5-1.2b-thinking:free"
    )

    metric = GEval(
        name="Coherence",
        criteria="Check if the sentences flow logically and stay on topic.",
        evaluation_params=[
            LLMTestCaseParams.INPUT,
            LLMTestCaseParams.ACTUAL_OUTPUT
        ],
        model=judge,
        async_mode=False,   # 👈 CRITICAL: disables spinner spam
        verbose_mode=False  # 👈 reduces logs
    )

    test_case = LLMTestCase(
        input=input_text,
        actual_output=output_text
    )

    metric.measure(test_case)

    return {
        "score": metric.score,
        "reason": metric.reason
    }