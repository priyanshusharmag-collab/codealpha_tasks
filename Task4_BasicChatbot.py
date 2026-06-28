def chatbot_response(user_input):
    user_input = user_input.lower()
    
    if user_input == "hello":
        return "Hi!"
    elif user_input == "how are you":
        return "I'm fine, thanks!"
    elif user_input == "bye":
        return "Goodbye!"
    else:
        return "I don't understand that."

print("Basic Chatbot")
print("Type 'hello', 'how are you', or 'bye' to interact.")

user_input = input("You: ")    
      
response = chatbot_response(user_input)
print("Chatbot:", response)
