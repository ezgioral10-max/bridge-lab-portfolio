from typing import Literal
from pydantic import BaseModel
import anthropic, pandas as pd
from dotenv import load_dotenv
from collections import Counter

load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"

class Coding(BaseModel):
    category: Literal["work", "family", "money", "health", "other"]
    reason: str


def classify(answer):
    result =client.messages.parse(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": f"Classify the main topic of this survey answer: '{answer}'"}],
        output_format=Coding,
        output_config={"effort": "low"},
    )
    return result.parsed_output



ANSWERS = [
    "I worry about rent every month.",
    "I love my wife and children but have some problems with my in laws.",
    "I'm scared that I won't be able to provide for my family if I lose my job because I don't have anough savings to cover for me while I look for a job.",
    "I stuggled for some time when my mother got diagnosed for a hearth condition, but she is doing better now, so I feel much better as well since she is very important to me.",
    "I find it difficult to get enough time for my hobbies.",
    "I think AI is going to take over the world.",
    "I get stressed out a bit when I think about my current residency situatuion.",
    "I recently started painting.",
]    

rows = []
for a in ANSWERS:
    c = classify(a)
    rows.append({"answer": a, "category": c.category, "reason": c.reason})

print(pd.DataFrame(rows).to_string())



N_RUNS = 4
rows = []
for a in ANSWERS:
    labels = [classify(a).category for _ in range(N_RUNS)]
    top_label, top_count = Counter(labels).most_common(1)[0]
    rows.append({"answer": a[:40], "labels": labels, "majority": top_label, "agree": top_count / N_RUNS})

df = pd.DataFrame(rows)
print(df.to_string())
print("Mean agreement:", df["agree"].mean())
print("Fully stable answers:", (df["agree"] ==1).sum(), "of", len(df))    
