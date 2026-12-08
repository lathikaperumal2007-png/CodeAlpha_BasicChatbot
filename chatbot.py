
import datetime

def chatbot():
    print("=" * 50)
    print("             WELCOME TO CHATBOT")
    print("=" * 50)

    print("Bot: Hello! Welcome to Python Chatbot.")
    print("Bot: I am here to chat with you.")
    print("Bot: Type 'help' to see available commands.")
    print("Bot: Type 'bye' to exit the chatbot.")

    while True:
        user_input = input("\nYou: ").lower().strip()

        if user_input in ["hello", "hi", "hey"]:
            print("Bot: Hi! Nice to meet you.")

        elif user_input == "how are you":
            print("Bot: I'm fine, thanks!")
            print("Bot: How can I help you today?")

        elif user_input == "what is your name":
            print("Bot: My name is Python Chatbot.")

        elif user_input == "who are you":
            print("Bot: I am a simple rule-based chatbot.")

        elif user_input == "what is python":
            print("Bot: Python is a popular programming language.")

        elif user_input == "what can you do":
            print("Bot: I can answer simple predefined questions.")

        elif user_input == "time":
            current_time = datetime.datetime.now()
            print("Bot: Current time is:",
                  current_time.strftime("%H:%M:%S"))

        elif user_input == "date":
            current_date = datetime.datetime.now()
            print("Bot: Today's date is:",
                  current_date.strftime("%d-%m-%Y"))

        elif user_input == "help":
            print("\nBot: Available Commands")
            print("1. hello")
            print("2. how are you")
            print("3. what is your name")
            print("4. who are you")
            print("5. what is python")
            print("6. what can you do")
            print("7. time")
            print("8. date")
            print("9. bye")

        elif user_input == "thank you":
            print("Bot: You're welcome!")

        elif user_input == "bye":
            print("Bot: Goodbye!")
            print("Bot: Have a nice day!")
            print("=" * 50)
            break

        elif user_input == "":
            print("Bot: Please enter something.")

        else:
            print("Bot: Sorry, I don't understand.")
            print("Bot: Type 'help' to see available commands.")


if __name__ == "__main__":
    chatbot()
