# Ollama and LangChain Python Examples

Small Python examples for running prompts and interactive chats with a locally hosted Ollama model. The examples use `llama3.2:latest` by default.

## Requirements

- Python 3
- [Ollama](https://ollama.com/) installed
- The `llama3.2:latest` model downloaded in Ollama

## Setup

From the project directory, create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install ollama langchain-ollama
```

Download the model:

```bash
ollama pull llama3.2:latest
```

Make sure the Ollama service is running before starting an example. If it is not already running, start it in a separate terminal:

```bash
ollama serve
```

## Examples

Run commands from the project directory with the virtual environment activated:

| Command | Description |
| --- | --- |
| `python chatbot.py` | Interactive Ollama chat that keeps conversation history for the current run |
| `python langchain_chatbot.py` | Interactive chat using LangChain's Ollama integration, with conversation history |
| `python langchain_intro.py` | Sends a single question to the model through LangChain |
| `python prompt.py` | Demonstrates system prompts, task prompts, constraints, formatting, and examples |
| `python "first ai program.py"` | Sends a fixed prompt using Ollama text generation |
| `python roles.py` | Prompts for input and sends it as a user message with a system role |

In either interactive chatbot, type `exit`, `quit`, or `bye` to end the chat.

## Changing the model

The examples currently set the model name in their source code. To use another Ollama model, pull it first and update the `model_name` value in the example:

```bash
ollama pull <model-name>
```
