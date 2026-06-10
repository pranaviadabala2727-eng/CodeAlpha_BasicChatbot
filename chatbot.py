def chatbot():
    print("Welcome to Basic Chatbot!")
    
    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("Bot: Hi!")
        elif user == "how are you":
            print("Bot: I'm fine, thanks!")
        elif user == "bye":
            print("Bot: Goodbye!")
            break
        else:
            print("Bot: Please use hello, how are you, or bye.")

chatbot()
