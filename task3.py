from nltk.chat.util import Chat, reflections

# Question-Answer Pairs
pairs = [
    ["hi", ["Hello!", "Hey there!"]],
    ["what is your name?", ["I'm a chatbot built using Python."]],
    ["how are you?", ["I'm good, thank you!", "Doing great, how can I help you?"]],
    ["bye", ["Goodbye!", "See you later!"]],
]

# Create chatbot
chatbot = Chat(pairs, reflections)

# Start chatting
print("Hi! I'm your chatbot. Type 'bye' to exit.")
chatbot.converse()