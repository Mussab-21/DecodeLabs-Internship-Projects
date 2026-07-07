"""
Project 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training Kit - Batch 2026

Architecture: IPO Model (Input -> Process -> Output)
- Uses an if-elif-else ladder to evaluate user intents.
- This follows the explicit conditional logic requirements of the project.
"""

# ---------------------------------------------------------
# PHASE 2: KNOWLEDGE BASE (Process / Intent Matching)
# ---------------------------------------------------------
# Words that trigger the exit strategy (kill command)
exit_commands = {"bye", "exit", "quit", "goodbye"}

def sanitize(raw_input: str) -> str:
    """
    PHASE 1: INPUT & SANITIZATION
    Normalizes raw user input so 'Hello', 'hello ', and 'HELLO' all match
    the same logic conditions.
    """
    return raw_input.lower().strip()


def get_response(user_input: str) -> str:
    """
    PHASE 2: PROCESS
    Evaluates the sanitized input using an if-else logic ladder.
    """
    if user_input in ["hello", "hi"]:
        return "Hi there! I'm DecodeBot. How can I help you today?"
    elif user_input == "how are you":
        return "I'm just a bunch of if-else logic, but I'm running smoothly!"
    elif user_input == "what is your name":
        return "I'm DecodeBot, your friendly rule-based assistant."
    elif user_input == "help":
        return "I can chat about greetings, my name, how I work, or just say 'bye' to leave."
    elif user_input == "what can you do":
        return "Right now I only understand a fixed set of phrases — I'm rule-based, not a language model yet!"
    elif user_input in ["thank you", "thanks"]:
        return "You're welcome! Happy to help."
    else:
        # Default fallback response for unrecognized input
        return "I do not understand that yet. Try 'help' to see what I can do."


def run_chatbot():
    """
    PHASE 3: THE HEARTBEAT
    Continuous loop that keeps the chatbot 'alive' until an exit command
    is received (the kill command).
    """
    print("=" * 50)
    print(" DecodeBot - Rule-Based AI Chatbot (Project 1)")
    print(" Type 'help' to see what I can do, or 'bye' to exit.")
    print("=" * 50)

    while True:
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        # Exit strategy check happens before intent matching
        if clean_input in exit_commands:
            print("Bot: Goodbye! Have a great day. 👋")
            break

        reply = get_response(clean_input)
        print(f"Bot: {reply}")


if __name__ == "__main__":
    run_chatbot()
