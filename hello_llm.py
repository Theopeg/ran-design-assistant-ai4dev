"""First test call to an LLM through LiteLLM: ask one question, print the answer and its cost."""

from dotenv import load_dotenv
from litellm import completion, completion_cost

load_dotenv()

# MODEL = "ollama/gemma3:4b"
MODEL = "anthropic/claude-haiku-5-5"

response = completion(
    model=MODEL,
    messages=[{"role": "user", "content": "What is an antenna tilt? Answer in one sentence."}],
)

print(response.choices[0].message.content)
print("Tokens in:", response.usage.prompt_tokens)
print("Tokens out:", response.usage.completion_tokens)
print(f"Cost: ${completion_cost(response):.6f}")