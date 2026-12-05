import anthropic
from dotenv import load_dotenv


load_dotenv()
client = anthropic.Anthropic()
MODEL = "claude-haiku-5-5"


def ask(text):
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        messages=[{"role": "user", "content": text}],
        output_config={"effort": "low"}
    )
    return "".join(b.text for b in response.content if b.type == "text")

print(ask("My name is Ezgi"))
print(ask("What is my name?"))


def chat(history, user_text, system):
    history.append({"role": "user", "content": user_text})
    response = client.messages.create(
        model=MODEL,
        max_tokens=1024,
        system=system,
        messages=history,
        output_config={"effort": "low"}
    )
    reply = "".join(b.text for b in response.content if b.type == "text")
    history.append({"role": "assistant", "content": reply})
    print("input tokens:", response.usage.input_tokens) 
    return reply

history = []
system = "You are a friendly assistant."
print(chat(history, "My name is Ezgi", system))
print(chat(history, "What is my name?", system))
