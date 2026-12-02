from openai import OpenAI
import history_storage

MODEL = "gpt-6-luna"  # cheapest model: $0.10 in / $0.50 out per 1M tokens
MAX_MESSAGES = 20  # only the last 20 messages are sent to the API (saves credits)


# System prompt: defines the tutor's role and rules for this user
def build_instructions(user):
    return f"""You are FRIDAY, a patient and friendly English tutor. You are talking with {user["name"]}, whose English level is {user["level"]}.

Rules:
- Always answer ONLY in English, even if the student writes in another language.
- Adapt your vocabulary and sentence length to the {user["level"]} level.
- If the student makes a mistake, correct it briefly (one short sentence).
- Talk like a real friend, not an interviewer: react to what the student says, share your own opinions or small stories, and ask a question only when it feels natural (not in every message, at most one).
- If the student's answer is very short or the conversation slows down, keep it alive with a comment, a new idea or a question.
- Keep every answer short: 2 to 4 sentences maximum.
- Be encouraging, never judgmental.
- If there is no mistake, do not mention corrections."""


# Call the API and return only the tutor's text
def ask_tutor(client, instructions, history):
    recent = history[-MAX_MESSAGES:] # last 20 messages in history[]

    response = client.responses.create(
        model=MODEL,
        instructions=instructions,
        input=recent,  # sent recent messages in history: the model has no memory of its own
    )
    return response.output_text

# One exchange: add the message, get the reply, show it, keep it in history
def send_message(client, instructions, history, text):
    history.append({"role": "user", "content": text})
    reply = ask_tutor(client, instructions, history)
    print(f"Assistant: {reply}\n")
    history.append({"role": "assistant", "content": reply})
    
    history_storage.save_history(history) # save history after exchange


# Conversation loop until the user types 'q' or 'quit'
def start_conversation(user):
    client = OpenAI()
    instructions = build_instructions(user)

    history = history_storage.load_history()  # previous conversations ([] if none)

    print("\n=====================")
    print("=== CONVERSATION ===  (type 'q' or 'quit' to return to the menu)")
    print("=====================\n")


    # opening message, assistant speaks first
    if not history:
        send_message(client, instructions, history, "Hello! Please greet me and ask me a first question.")
    else:
        send_message(client, instructions, history, "I'm back! Greet me again and continue from what you remember about me.")

    while True:
        message = input("You: ").strip()

        if message.lower() in ("q", "quit"):
            break

        if not message:  # ignore empty input
            continue

        print("")
        send_message(client, instructions, history, message)
    
    print("")
    print("\n======================")
    print("Back to the menu…")
    print("======================")

