
# Terminal AI Assistant

A simple terminal-based AI assistant built with Python
and Ollama.

## Features

- Local AI conversations using Ollama.
- Conversation history and context retention.
- Help command.
- Clear conversation command.
- Quiz generation command.
- Quit command.
- API error handling.

## Requirements

- Python 3.10+
- Ollama installed and running.
- Llama 3.2 model.

## Installation

1. Clone the repository.

2. Navigate into the project directory.

3. Install dependencies:

   pip install -r requirements.txt

4. Download the Ollama model:

   ollama pull llama3.2

5. Create a .env file:

   OLLAMA_MODEL=llama3.2



## Available Commands

| Command | Description |
|---------|-------------|
| help | Show available commands |
| clear | Clear conversation history |
| quiz | Generate a Python quiz |
| quit | Exit the application |

## Technologies

- Python
- Ollama
- Llama 3.2
- python-dotenv

## Author

Nonso Manuel
