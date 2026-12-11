
from litellm import completion

response = completion(
    model="ollama/llama3.2:1b",
    messages=[{"role": "user", "content": "What is an antenna tilt? Answer in one sentence."}],
)
print(response.choices[0].message.content)