# M01 learning exercise: hallucinations and context limits (not production code).
#
# Purpose:
# * Ground a chat in an incident log, then probe what the model does with
#   missing facts and with a context window that is too small.
#
# Objectives:
# * Load catalog_incident.log into the first user message.
# * Ask questions answered by the log, then ask for facts not in the log
#   and watch abstention vs hallucination.
# * Shrink num_ctx until the log message no longer fits; observe drop/loss.
# * Vary temperature and compare stability of answers across reruns.
#
# Run: uv run 2-hallucinations.py
# Requires: catalog_incident.log next to this script (local; *.log gitignored).

from pathlib import Path

from langchain_core.messages import AIMessage, HumanMessage
from langchain_ollama import ChatOllama
from rich.console import Console
from rich.markdown import Markdown
from rich.prompt import Prompt

console = Console()

API_ENDPOINT_URL = "http://localhost:11434"
AI_MODEL = "qwen3:8b"
LOG_PATH = Path(__file__).with_name("catalog_incident.log")


def load_log() -> str:
    return LOG_PATH.read_text(encoding="utf-8")


def start_conversations():
    model = ChatOllama(
        model=AI_MODEL,
        base_url=API_ENDPOINT_URL,
        temperature=1.7,
        reasoning=False,
        num_ctx=15000,
    )

    log_content = load_log()
    conversations: list[AIMessage | HumanMessage] = [
        HumanMessage(
            content=(
                "Here is an incident log. Use only this log when answering "
                "my questions. If the log does not contain enough "
                "information, say you do not know.\n\n"
                f"{log_content}"
            )
        )
    ]

    console.print(
        f"[bold yellow]Loaded log:[/bold yellow] {LOG_PATH.name} "
        f"({len(log_content)} chars). Ask questions about it, or type exit."
    )

    while True:
        user_input = Prompt.ask("[bold blue]You Say 🧑[/bold blue] ")

        if user_input.lower() == "exit":
            console.print("[bold red]Exiting...[/bold red]")
            break

        conversations.append(HumanMessage(content=user_input))
        response = model.invoke(conversations)
        console.print("[bold green]Assistant Responds 🤖[/bold green]\n")
        console.print(Markdown(str(response.content)))
        console.print(response.response_metadata)
        console.print(response.usage_metadata)
        conversations.append(AIMessage(content=response.content))


start_conversations()
