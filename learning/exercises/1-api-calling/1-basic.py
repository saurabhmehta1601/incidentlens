# * Basic example: call an LLM API using LangChain and Ollama.
# * Prior turns are passed back so the model has chat history.
# * Try different temperatures; rerun the same prompt to compare outputs.
# * Hallucination: give a made-up fact and see if the model invents details.
# * Terminal output is styled with Rich.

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
