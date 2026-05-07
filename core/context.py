conversation_history = []


def add_to_context(user_input, assistant_reply):
    conversation_history.append({
        "user": user_input,
        "assistant": assistant_reply
    })

    # Keep last 5 interactions
    if len(conversation_history) > 5:
        conversation_history.pop(0)


def get_context():
    context_str = ""

    for item in conversation_history:
        context_str += f"User: {item['user']}\n"
        context_str += f"Assistant: {item['assistant']}\n"

    return context_str.strip()