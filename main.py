
import os
from dotenv import load_dotenv
from ollama import Client, ResponseError


# 1. LOAD ENVIRONMENT VARIABLES


load_dotenv()

MODEL = os.getenv("OLLAMA_MODEL", "llama3.2")



# 2. CREATE OLLAMA CLIENT


client = Client(host="http://localhost:11434")



# 3. DEFINE SYSTEM PROMPT


SYSTEM_PROMPT = """
You are a helpful AI terminal assistant.

Your responsibilities:
- Answer questions clearly.
- Explain technical concepts simply.
- Provide practical Python examples.
- Maintain context throughout the conversation.
- Be friendly, accurate, and concise.
"""



# 4. CREATE CONVERSATION HISTORY


conversation = [
    {
        "role": "system",
        "content": SYSTEM_PROMPT
    }
]


# 5. DEFINE CALL_AI FUNCTION


def call_ai(user_message):

    try:

        # Add user message to conversation history
        conversation.append({
            "role": "user",
            "content": user_message
        })

        # Send conversation to Ollama
        response = client.chat(
            model=MODEL,
            messages=conversation
        )

        # Extract assistant response
        assistant_message = response["message"]["content"]

        # Save assistant response to history
        conversation.append({
            "role": "assistant",
            "content": assistant_message
        })

        return assistant_message

    except ResponseError as error:

        # Remove unanswered user message
        if conversation[-1]["role"] == "user":
            conversation.pop()

        return f"Ollama API Error: {error}"

    except Exception as error:

        if conversation[-1]["role"] == "user":
            conversation.pop()

        return (
            f"Something went wrong: {error}\n"
            "Check whether Ollama is running."
        )


# 6. COMMAND FUNCTIONS


def show_help():

    print("""
========= TERMINAL AI ASSISTANT =========

Available Commands:

help      - Display available commands
clear     - Clear conversation history
quiz      - Generate a quiz question
quit      - Exit the assistant

You can also type any question to chat
with the AI assistant.

=========================================
""")


def clear_history():

    conversation.clear()

    conversation.append({
        "role": "system",
        "content": SYSTEM_PROMPT
    })

    os.system("cls" if os.name == "nt" else "clear")

    print("Conversation history cleared!\n")


def generate_quiz():

    prompt = """
    Generate one interesting Python programming
    quiz question.

    Give four multiple-choice options (A-D).
    Do not reveal the correct answer immediately.
    Wait for my response before evaluating it.
    """

    response = call_ai(prompt)

    print("\nAI:", response)



# 7. MAIN TERMINAL LOOP


def main():

    print("\n================================")
    print("       TERMINAL AI ASSISTANT")
    print("================================")

    print(f"Model: {MODEL}")

    print("\nType 'help' to see available commands.")
    print("Type 'quit' to exit.\n")

    while True:

        user_input = input("You: ").strip()

        # Ignore empty input
        if not user_input:
            continue

        # QUIT COMMAND
        if user_input.lower() == "quit":

            print("\nAI: Goodbye! Have a great day.")
            break

        # HELP COMMAND
        elif user_input.lower() == "help":

            show_help()

        # CLEAR COMMAND
        elif user_input.lower() == "clear":

            clear_history()

        # QUIZ COMMAND
        elif user_input.lower() == "quiz":

            generate_quiz()

        # NORMAL AI CONVERSATION
        else:

            response = call_ai(user_input)

            print("\nAI:", response)
            print()



# 8. RUN APPLICATION


if __name__ == "__main__":
    main()
