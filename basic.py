def chatbot():
    print("=================================")
    print("      Welcome to Basic Chatbot")
    print("Type 'bye' to exit the chatbot.")
    print("=================================")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")
        elif user == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user == "what is your name":
            print("Bot: I am a Basic Python Chatbot.")
        elif user == "who created you":
            print("Bot: I was created using Python.")
        elif user == "help":
            print("Bot: You can say 'hello', 'how are you', 'what is your name', or 'bye'.")
        elif user == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Sorry, I don't understand that.")

chatbot()