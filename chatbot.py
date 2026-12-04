


# Rule-Based Chatbot using Python

def greet():
    print("=" * 40)
    print("       WELCOME TO MY CHATBOT")
    print("=" * 40)

    name = input("Enter your name: ")

    print("\nHello", name, "!")
    print("I am your Python Chatbot.")
    print("You can ask me basic questions.")
    print("Type 'bye' to exit.")


def chatbot_response(user):

    if "hello" in user or "hi" in user:
        return "Hi! Nice to meet you."

    elif "how are you" in user:
        return "I am doing great! How about you?"

    elif "your name" in user:
        return "I am a Rule-Based Python Chatbot."

    elif "what can you do" in user:
        return "I can answer basic questions."

    elif "created you" in user:
        return "I was created using Python."

    elif "thank" in user:
        return "You are welcome!"

    elif "good morning" in user:
        return "Good morning! Have a nice day."

    elif "good night" in user:
        return "Good night! Take care."

    elif "help" in user:
        return "Sure! Ask me a question."

    elif "bye" in user:
        return "Goodbye! Have a nice day."

    else:
        return "Sorry, I don't understand your question."


def main():

    greet()

    while True:

        user = input("\nYou: ").lower().strip()

        response = chatbot_response(user)

        print("Bot:", response)

        if "bye" in user:
            break


# Start the chatbot
main()

