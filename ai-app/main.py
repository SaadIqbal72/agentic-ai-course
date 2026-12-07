import sys
from chatbot import ask_ai

# Let the Windows terminal print emojis and Urdu characters
sys.stdout.reconfigure(encoding="utf-8")


def main():
    while True:
        customer_question = input("You: ")

        if customer_question.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        try:
            answer = ask_ai(customer_question)
            print("\nChatbot:", answer)

        except Exception as error:
            print("Something went wrong", error)


if __name__ == "__main__":
    main()
