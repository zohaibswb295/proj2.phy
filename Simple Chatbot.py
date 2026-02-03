bot = {
   # greetings
    "hi": "Hello 😊",
    "hello": "Hi there!",
    "hey": "Hey! How can I help you?",
    "good morning": "Good morning ☀️",
    "good afternoon": "Good afternoon!",
    "good evening": "Good evening 🌆",

    # how are you
    "how are you": "I am fine, thanks for asking 😊",
    "how are you doing": "I'm doing great! What about you?",
    "are you fine": "Yes, I'm absolutely fine!",

    # identity
    "who are you": "I am a simple Python chatbot 🤖",
    "what is your name": "My name is Python Bot",
    "are you human": "No, I am a chatbot but I try to talk like a human 😄",

    # help
    "help": "Sure! Tell me what you need help with.",
    "can you help me": "Yes of course, I'm here to help!",
    "what can you do": "I can chat, answer simple questions and help you learn Python.",

    # feelings
    "i am sad": "I'm sorry to hear that 😔. Stay strong.",
    "i am happy": "That's great to hear 😄",
    "i am tired": "You should take some rest 💙",

    # general talk
    "thank you": "You're welcome 😊",
    "thanks": "No problem!",
    "ok": "Alright 👍",
    "nice": "Glad you liked it!",
    "bye": "Goodbye 👋",
    "goodbye": "See you again!",
    "exit": "Bye! Take care 💖"
}

while True:
    user = input("You: ").lower()

    if user == "exit":
        break

    print("Bot:", bot.get(user, "Sorry I don't understand"))