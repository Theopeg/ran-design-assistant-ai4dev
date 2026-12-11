
from litellm import completion

#MODEL = "ollama/llama3.2:1b"
MODEL = "ollama/gemma3:4b"

response = completion(
    model=MODEL,
    messages=[{"role": "user", "content": "What is an antenna tilt? Answer in one sentence."}],
)
print(response.choices[0].message.content)