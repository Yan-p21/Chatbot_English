from openai import OpenAI, APIError, APIConnectionError  # APIError: any API failure (no internet, no credit, outage)
import history_storage
import voice
import microphone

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
# Returns True if FRIDAY answered, False if the API failed
def send_message(client, instructions, history, text, use_voice=False):
    history.append({"role": "user", "content": text})

    try:
        reply = ask_tutor(client, instructions, history)
    except APIConnectionError:
        print("No internet connection: FRIDAY can't answer right now. Check your Wi-Fi.")
        history.pop()  # remove the unanswered message
        return False
    except APIError:
        print("FRIDAY is not available right now.")
        history.pop()  # remove the unanswered message
        return False

    # Voice mode: FRIDAY reads her answer aloud
    if use_voice:
        voice.speak(reply)

    print(f"FRIDAY: {reply}\n")

    history.append({"role": "assistant", "content": reply})
    
    history_storage.save_history(history) # save history after exchange
    return True


# Conversation loop until the user types 'q' or 'quit'
def start_conversation(user, use_voice=False):
    client = OpenAI()
    instructions = build_instructions(user)

    history = history_storage.load_history()  # previous conversations ([] if none)

    print("\n=====================")
    print("=== CONVERSATION ===  (type 'q' or 'quit' to return to the menu)")
    print("=====================\n")


    # opening message, assistant speaks first
    if not history:
        opening = "Hello! Please greet me and ask me a first question."
    else:
        opening = "I'm back! Greet me again and continue from what you remember about me."

    if not send_message(client, instructions, history, opening, use_voice=use_voice):
        return  # FRIDAY unavailable: back to the menu without starting

    prompt = "YOU (Enter = speak): " if use_voice else "YOU: "
    
    while True:
        message = input(prompt).strip()

        if message.lower() in ("q", "quit"):
            break

        if not message and use_voice:  # voice mode: empty Enter = speak
            path = microphone.record_audio()  
            if path is None:
                continue

            try:
                message = microphone.transcribe(client, path)
            except APIConnectionError:
                print("No internet connection: your voice could not be sent. Check your Wi-Fi and try again.")
                continue
            except APIError:
                print("Could not understand the audio.")
                continue
            
            print(f"YOU (voice): {message}")
        elif not message: # ignore empty input
            continue


        print("")

        if not send_message(client, instructions, history, message, use_voice=use_voice):
            break  # API failed: stop the conversation

    print("")
    print("\n===================")
    print("Back to the menu…")
    print("===================")

