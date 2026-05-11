def chatbot():

    print("Chatbot: Hello! Welcome 😊")
    print("Type 'bye' to exit")

    while True:

        user = input("You: ").lower()

        if user == "hello" or user == "hi":
            print("Chatbot: Hello! How can I help you?")

        elif user == "price":
            print("Chatbot: The product price is Rs.500")

        elif user == "order":
            print("Chatbot: Your order will be delivered in 3 days")

        elif user == "payment":
            print("Chatbot: We accept UPI, cards and cash")

        elif user == "bye":
            print("Chatbot: Thank you! Visit again 😊")
            break

        else:
            print("Chatbot: Sorry, I did not understand")


def main():
    chatbot()


if __name__ == "__main__":
    main()