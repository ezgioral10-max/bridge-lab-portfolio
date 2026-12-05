import anthropic
from dotenv import load_dotenv


load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

response = client.messages.create(
    model=MODEL,
    max_tokens=1024,
    system="You are a concise assistant for an experimental economist.",
    messages=[{"role": "user", "content": "Explain statistical power in two sentences."}],
    output_config={"effort" : "low"}
)

text = "".join(block.text for block in response.content if block.type == "text")
print(text)
print(response.stop_reason, response.usage.input_tokens, response.usage.output_tokens)
print([block.type for block in response.content])