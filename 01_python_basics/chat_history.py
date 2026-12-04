
def add_message(conversation, role, content):
    """Add one message (a dict with role and content) to the conversation."""
    conversation.append({"role": role, "content": content})


def print_transcript(conversation):
    """Print the conversation with readable speaker labels."""
    for message in conversation:
        if message["role"] == "assistant":
            label = "INTERVIEWER"
        else:
            label = "PARTICIPANT"
        print(f"{label}: {message['content']}")


conversation = []

add_message(conversation, "assistant", "Hello, thanks for joining. How do you use AI tools in your work, if at all?")
add_message(conversation, "user", "Mostly for drafting emails and summarising reports.")
add_message(conversation, "assistant", "Could you give an example of a report you summarised recently?")
add_message(conversation, "user", "Last week I used it to summarise a 40-page policy document for my team.")

print_transcript(conversation)
print(len(conversation), "messages")