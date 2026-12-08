# M01 learning exercise: basic LLM API calling (not production code).
#
# Purpose:
# * Call a local Ollama model from Python via LangChain.
# * See how multi-turn chat works when prior messages are resent each turn.
#
# Objectives:
# * Send prompts and print the model reply (Rich Markdown + usage metadata).
# * Keep conversation history in a list of HumanMessage / AIMessage.
# * Experiment with temperature: rerun the same prompt and compare outputs.
# * Type exit to leave the loop without appending a final user turn.
#
# Run: uv run 1-basic.py

from langchain_core.messages import AIMessage, HumanMessage
from langchain_ollama import ChatOllama
from rich.console import Console
from rich.markdown import Markdown
from rich.prompt import Prompt

console = Console()

API_ENDPOINT_URL = "http://localhost:11434"
AI_MODEL = "qwen3:8b"


def start_conversations():
    model = ChatOllama(
        model=AI_MODEL, base_url=API_ENDPOINT_URL, temperature=1.7, reasoning=False
    )

    conversations = []
    while True:
        user_input = Prompt.ask("[bold blue]You Say 🧑[/bold blue] ")

        if user_input.lower() == "exit":
            console.print("[bold red]Exiting...[/bold red]")
            break

        conversations.append(HumanMessage(content=user_input))
        response = model.invoke(conversations)
        console.print("[bold green]Assistant Responds 🤖[/bold green]\n")
        console.print(Markdown(str(response.content)))
        console.print(response.usage_metadata)
        conversations.append(AIMessage(content=response.content))


start_conversations()
