# Basic Chatbot

def chatbot():
    print("🤖 Chatbot: Hello! Type 'bye' to exit.")

    while True:
        user = input("You: ").lower()

        if user == "hello":
            print("🤖 Chatbot: Hi!")
        elif user == "how are you":
            print("🤖 Chatbot: I'm fine, thanks! How about you?")
        elif user == "i am fine":
            print("🤖 Chatbot: That's great to hear!")
        elif user == "what is your name":
            print("🤖 Chatbot: My name is Python Chatbot.")
        elif user == "who made you":
            print("🤖 Chatbot: I was created using Python.")
        elif user == "thank you":
            print("🤖 Chatbot: You're welcome!")
        elif user == "bye":
            print("🤖 Chatbot: Goodbye! Have a nice day.")
            break
        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")

# Start the chatbot
chatbot()

