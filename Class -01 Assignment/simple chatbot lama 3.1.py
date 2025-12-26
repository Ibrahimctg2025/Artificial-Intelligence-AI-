import ollama

messages = []

print("🤖 Gemma 3 (1B) Chatbot with Memory (type 'exit' to quit)\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Bot: Goodbye 👋")
        break

    messages.append({"role": "user", "content": user_input})

    response = ollama.chat(
        model="gemma3:1b",   # ✅ EXACT model name
        messages=messages
    )

    bot_reply = response["message"]["content"]
    messages.append({"role": "assistant", "content": bot_reply})

    print("Bot:", bot_reply)
