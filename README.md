Smart AI Terminal Assistant 🤖

An AI-powered terminal assistant built using Python and Ollama. It uses Llama 3.2 to understand natural-language requests, answer questions, and perform basic tasks through an agent-based architecture.

🚀 Features

* AI Question Answering: Answers general questions using Llama 3.2.
* Natural Language Understanding: Understands user instructions and identifies the appropriate action.
* Task Management: Add, view, complete, and delete tasks using natural-language commands.
* AI Decision Making: Selects appropriate actions based on user requests.
* Asynchronous Research Simulation: Demonstrates concurrent asynchronous operations using Python’s asyncio.
* Command-Line Interface: Provides an interactive command structure using Typer.
* Data Validation: Uses Pydantic for structured data validation.

🛠️ Tech Stack

Technology	Purpose
Python	Core programming language
Ollama	Local AI model execution
Llama 3.2	Natural-language understanding and responses
Typer	Command-line interface
Pydantic	Data validation and structured outputs
Asyncio	Asynchronous operations
JSON	Task storage

📁 Project Structure

smart-ai-terminal-assistant/
│
├── assistant/
│   ├── __init__.py
│   ├── agent.py
│   ├── commands.py
│   ├── core.py
│   ├── models.py
│   └── ai_service.py
│
├── tools/
│   ├── __init__.py
│   ├── research.py
│   ├── summarizer.py
│   └── task_manager.py
│
├── data/
│   └── tasks.json
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .gitignore
└── README.md

⚙️ Installation and Setup

1. Clone the repository

git clone YOUR_REPOSITORY_URL
cd smart-ai-terminal-assistant

2. Install uv

Follow the installation instructions at https://docs.astral.sh/uv/.

3. Install project dependencies

uv sync

4. Install Ollama

Download Ollama from https://ollama.com/download.

5. Download the Llama 3.2 model

ollama pull llama3.2:3b

Make sure Ollama is running before using the assistant.

💻 Usage

Ask a question

uv run python main.py ask "Explain artificial intelligence"

Add a task

uv run python main.py run "Add practice DSA to my tasks"

View tasks

uv run python main.py run "Show my tasks"

Complete a task

uv run python main.py run "Complete task 1"

Delete a task

uv run python main.py run "Delete task 1"

Research simulation

uv run python main.py run "Research artificial intelligence"

🧠 How It Works

The assistant follows a basic agent-based workflow:

1. The user provides a natural-language request.
2. Llama 3.2 interprets the request.
3. The AI selects an appropriate action.
4. Pydantic validates the structured decision.
5. Python executes the corresponding tool.
6. The result is displayed in the terminal.

🔮 Future Improvements

* Conversation memory and contextual understanding.
* Real-time web research integration.
* AI-powered text summarization.
* Improved agent execution loop.
* Better error handling and testing.

📌 Current Status

Version: 0.1.0

This project is under active development. It currently demonstrates AI-powered question answering, structured decision-making, and basic tool execution.

👩‍💻 Author

Shivranjani Singh

B.Tech – Computer Science and Engineering (Big Data Analytics)

SRM Institute of Science and Technology

