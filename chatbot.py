import string
import sys

# Predefined responses mapped to normalized user inputs
RESPONSES = {
    "hello": "Hi! How can I help you?",
    "hi": "Hello!",
    "how are you": "I'm fine, thank you.",
    "your name": "I'm a Python Chatbot.",
    "help": "I can answer basic questions.",
    "bye": "Goodbye! Have a nice day."
}

# Commands that trigger the chatbot to exit
EXIT_COMMANDS = {"bye", "exit", "quit"}

def normalize_input(user_input: str) -> str:
    """
    Cleans user input by converting it to lowercase, stripping whitespace,
    and removing leading/trailing punctuation characters.
    """
    if not user_input:
        return ""
    # Lowercase and strip whitespace
    cleaned = user_input.lower().strip()
    # Strip leading and trailing punctuation (e.g. ?, !, ., ,, etc.)
    cleaned = cleaned.strip(string.punctuation)
    return cleaned

def get_bot_response(user_input: str) -> str:
    """
    Normalizes the input and matches it against predefined responses.
    Returns the appropriate response or a fallback message for unknown inputs.
    """
    normalized = normalize_input(user_input)
    if normalized in RESPONSES:
        return RESPONSES[normalized]
    return "Sorry, I don't understand that."

def main():
    """
    Runs the main interactive loop for the rule-based chatbot.
    """
    print("Welcome to the Python Rule-Based Chatbot!")
    print("Type 'help' to see what I can do, or 'exit'/'quit'/'bye' to leave.")
    print("-" * 50)
    
    while True:
        try:
            # Module 1: User Input
            user_input = input("You: ")
        except (KeyboardInterrupt, EOFError):
            # Graceful exit on Ctrl+C or EOF
            print("\nBot: Goodbye! Have a nice day.")
            break
            
        normalized = normalize_input(user_input)
        
        # Module 2 & 3: Intent Matching & Response Generation
        # Get response first (so we can print bye response if user says 'bye')
        response = get_bot_response(user_input)
        
        # Module 4: Exit Handler
        if normalized in EXIT_COMMANDS:
            # Print the goodbye response if the user said "bye" specifically,
            # otherwise just exit cleanly.
            if normalized == "bye":
                print(f"Bot: {response}")
            else:
                print("Bot: Goodbye! Have a nice day.")
            break
            
        print(f"Bot: {response}")
        print() # Add empty line for better readability

if __name__ == "__main__":
    main()
