beyonder.py is outside of agents folder. because ofcourse he's beyonder. he detects how everyone should play...


earth-616 is main.py where you land by default.


so kaven sees the user query,

Prompt: You are A orchestrator agent.
You can command following agents to work: (listofagents)
and following tools to assign to them. (listoftools)
 Look at the following query from the user. 
 (userquery)
 analyse the query and return your decision in the exact json strcture as below.

(give the flow.json)




 this json strcuture is the current-flow. you- the EDITH user can decide the flow...

 current json file is fixed.


import os
from deepeval.metrics import GEval
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.models.base_model import DeepEvalBaseLLM
from openai import OpenAI

# 1. Create a custom wrapper for OpenRouter
class OpenRouterJudge(DeepEvalBaseLLM):
    def __init__(self, model_name):
        self.model_name = model_name
        self.client = OpenAI(
            base_url="https://openrouter.ai",
            api_key="YOUR_OPENROUTER_API_KEY", # Replace with your key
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

# 2. Initialize the free model judge
# Example free model: "google/gemini-2.0-flash-exp:free"
my_free_judge = OpenRouterJudge(model_name="google/gemini-2.0-flash-exp:free")

# 3. Define the Coherence Metric using G-Eval
coherence_metric = GEval(
    name="Coherence",
    criteria="Check if the sentences flow logically and stay on topic.",
    evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT],
    model=my_free_judge # Injecting the OpenRouter judge here
)

# 4. Run the evaluation
test_case = LLMTestCase(
    input="What is the capital of France?",
    actual_output="Paris is the capital of France. It is famous for the Eiffel Tower. Also, I like cheese."
)

coherence_metric.measure(test_case)

print(f"Score (0-1): {coherence_metric.score}")
print(f"Reason: {coherence_metric.reason}")
