Smart AI Terminal Assistant 🤖

An AI-powered terminal assistant built using Python, Ollama, and Llama 3.2. It understands natural-language requests, answers questions, and performs basic tasks through an agent-based architecture.

🚀 Features

* AI Question Answering: Answers questions using Llama 3.2.
* Natural Language Understanding: Interprets user instructions.
* Task Management: Add, view, complete, and delete tasks.
* AI Decision Making: Selects actions based on user requests.
* Asynchronous Research Simulation: Demonstrates asynchronous programming using Python’s asyncio.
* Command-Line Interface: Built using Typer.
* Data Validation: Uses Pydantic for structured data validation.

🛠️ Tech Stack

* Python
* Ollama
* Llama 3.2 (3B)
* Typer
* Pydantic
* Asyncio
* JSON

⚙️ Installation and Setup

Follow these steps to run the project on your computer.

1. Install Git

Download Git from https://git-scm.com/downloads if it is not already installed.

2. Clone the repository

Open your terminal and run:

git clone https://github.com/shivranjanitech/-smart-ai-terminal-assistant.git

Navigate into the downloaded folder:

cd -smart-ai-terminal-assistant

3. Install uv

Install uv by following the instructions at:

https://docs.astral.sh/uv/getting-started/installation/

4. Install project dependencies

Inside the project folder, run:

uv sync

This installs the Python dependencies defined in the project configuration.

5. Install Ollama

Download and install Ollama:

https://ollama.com/download

Ollama runs the AI model locally on your computer.

6. Download the AI model

Run:

ollama pull llama3.2:3b

Wait for the model download to finish.

Make sure Ollama is running before using the assistant.

💻 Usage

Run all commands from the project folder.

View available commands

uv run python main.py --help

Ask an AI question

uv run python main.py ask "Explain artificial intelligence"

Add a task

uv run python main.py add "Practice DSA"

View tasks

uv run python main.py list

Complete a task

uv run python main.py complete 1

Delete a task

uv run python main.py delete 1

Use the AI agent

uv run python main.py run "Add practice Python to my tasks"

Research simulation

uv run python main.py research "Artificial Intelligence"

Note: The research feature currently demonstrates asynchronous simulation. It does not perform actual internet searches.

🧠 How It Works

1. The user enters a natural-language request.
2. Llama 3.2 interprets the request.
3. The AI selects an appropriate action.
4. Pydantic validates the structured decision.
5. Python executes the corresponding tool.
6. The result is displayed in the terminal.

📁 Project Structure

smart-ai-terminal-assistant/
│
├── assistant/
│   ├── agent.py          # AI agent decision-making and execution
│   ├── ai_service.py     # Ollama and Llama 3.2 integration
│   ├── commands.py       # CLI command definitions
│   ├── core.py           # Core assistant functionality
│   └── models.py         # Pydantic data models
│
├── tools/
│   ├── research.py       # Research functionality
│   ├── summarizer.py     # Text summarization
│   └── task_manager.py   # Task management operations
│
├── data/
│   └── tasks.json        # Persistent task storage
│
├── main.py               # Application entry point
├── pyproject.toml        # Project configuration and dependencies
├── uv.lock               # Dependency lockfile
├── .gitignore            # Files excluded from Git
└── README.md             # Project documentation

🔮 Future Improvements

* Conversation memory
* Real-time web research
* Improved agent execution loop
* Better error handling
* Automated testing

📌 Project Status

Version: 0.1.0

This project is under active development.

👩‍💻 Author

Shivranjani Singh

B.Tech – Computer Science and Engineering (Big Data Analytics)

SRM Institute of Science and Technology
