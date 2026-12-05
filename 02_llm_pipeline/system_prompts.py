import json, os
import anthropic
from dotenv import load_dotenv


load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"


QUESTION = "How do you feel about your job?"
SYSTEMS = {
    "neutral": "You are a neutral survey interviewer.",
    "leading": "You are an interviewer who assumes the participant is unhappy with their job and asks questions that lead them to confirm this assumption without being supoer obvious about it.",
    "norwegian": "You are a Norwegian survey interviewer.",
}

results = {}
for name, system in SYSTEMS.items():
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=system,
        messages=[{"role": "user", "content": QUESTION}],
        output_config={"effort": "low"}
    )
    text = "".join(block.text for block in response.content if block.type == "text")
    results[name] = text

os.makedirs("outputs", exist_ok=True)
with open("outputs/system_prompts.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)    
print(json.dumps(results, indent=2, ensure_ascii=False))