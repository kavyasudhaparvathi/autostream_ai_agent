from intent import detect_intent
from rag import get_pricing_info
from lead_capture import mock_lead_capture

def chatbot():
    print("🤖 Welcome to AutoStream AI Agent!")

    user_data = {"name": None, "email": None, "platform": None}
    collecting = False

    while True:
        user_input = input("You: ")

        intent = detect_intent(user_input)

        if intent == "greeting":
            print("Bot: Hello! How can I help you today?")

        elif intent == "query":
            print("Bot:", get_pricing_info())

        elif intent == "high_intent":
            print("Bot: Great! Let's get you started.")
            print("Bot: What is your name?")
            collecting = True

        elif collecting:
            if not user_data["name"]:
                user_data["name"] = user_input
                print("Bot: Please enter your email:")

            elif not user_data["email"]:
                user_data["email"] = user_input
                print("Bot: Which platform do you create on?")

            elif not user_data["platform"]:
                user_data["platform"] = user_input

                mock_lead_capture(
                    user_data["name"],
                    user_data["email"],
                    user_data["platform"]
                )

                print("Bot: Thank you! Our team will contact you.")
                collecting = False

        else:
            print("Bot: Sorry, I didn't understand that.")

if __name__ == "__main__":
    chatbot()
