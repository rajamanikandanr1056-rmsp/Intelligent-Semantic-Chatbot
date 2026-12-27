import re

synonyms = {
    "hi": "hello",
    "hey": "hello",
    "price": "fee",
    "cost": "fee",
    "fees": "fee",
    "register": "enroll"
}

rules = {
    "hello": "Hello! How can I help you?",
    "fee": "Course fees vary by course.",
    "enroll": "Fill out the enrollment form.",
    "bye": "Goodbye!"
}

def chatbot(message):
    message = message.lower()
    words = re.findall(r"\b\w+\b", message)
    for word in words:
        word = synonyms.get(word, word)
        if word in rules:
            return rules[word]
    return "Sorry, I don't understand."

while True:
    user = input("You: ")
    if user.lower() == "exit":
        break
    print("Bot:", chatbot(user))