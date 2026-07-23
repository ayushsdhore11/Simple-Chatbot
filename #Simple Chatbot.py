#Simple Chatbot
def chatbot_response(user_choice):
    user_choice = user_choice.lower()

    if "hello" in user_choice or "hi" in user_choice:
        return "hello! How can I help you today?"

    elif "how are you" in user_choice:
        return "I am amazing. Thanks for asking"

    elif "your name" in user_choice:
        return "I'm a chatbot Ayu created by you"

    elif "bye" in user_choice:
        return "Goodbye! Have a good day."

    else:
        return "sorry, I didn't un derstand that."

print("welcome to our chatbot Ayu")
print("chatbot : Hello! Type something (type 'bye' to exit)")

while(True):
    user = input("You : ")

    response = chatbot_response(user)

    print("chatbot: ", response)

    if "bye" in user.lower():
        break