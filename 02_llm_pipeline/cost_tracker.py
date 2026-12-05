import anthropic
from dotenv import load_dotenv

PRICE_IN = 0.10
PRICE_OUT = 0.50

def cost_usd(usage):
    return usage.input_tokens * PRICE_IN / 1_000_000 + usage.output_tokens * PRICE_OUT / 1_000_000


load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

total = 0 

for i in range(5):
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system="You are a concise assistant for an experimental economist.",
        messages=[{"role": "user", "content": "Explain statistical power in two sentences."}],
        output_config={"effort" : "low"}
    )

    text = "".join(block.text for block in response.content if block.type == "text")
    cost = cost_usd(response.usage)
    total += cost
    print(f"Cost: ${cost:.6f}")


print(f"Total for 5 calls: ${total:.6f}")
print(f"Estimated cost for 1000 calls: ${total/5*1000:.4f}")

