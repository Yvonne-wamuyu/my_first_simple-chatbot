print("bot: hello! i am a simple chatbot, type 'quit' to exit.")

while True:
    user_input = input("you: ").lower()

    if "quit" in user_input or "exit" in user_input:
        print("bot: Goodbye!")
        break

    elif "hello" in user_input or "hi" in user_input or "hey" in user_input:
        print("bot: hello there! how can i help you today?")

    elif "name" in user_input:
        print("bot: i am pybot, a simple rule-based chatbot.")

    elif "how are you" in user_input:
        print("bot: i am just code, but i am running perfectly!")

    elif "weather" in user_input:
        print("bot: i can't check real weather yet, but i hope it's nice!")

    else:
        print("bot: sorry, i don't understand that yet.")

