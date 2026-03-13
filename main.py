# build AI chatbot using rich library 
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

# This creates a "Console" object which allows us to print in different colours
console = Console()

def start_chatbot():
    # 1. Show a beautiful welcome box
    console.print(Panel.fit(
        "[bold cyan]AI Chatbot System[/bold cyan]\n[italic white]Type 'bye' to exit the conversation[/italic white]",
        border_style="magenta",
        title="[bold green]Welcome[/bold green]"
    ))

    # 2. Chatbot memory (dictionary)
    responses = {
        "hello": "Hi there! How can I help you today?",
        "how are you": "I'm a chatbot, so I'm always energized and ready to code!",
        "what can you do": "I can chat with you and show you how to use colourful code!",
        "bye": "Goodbye! Have an amazing day!",
    }

    # 3. Main Chat Loop
    while True:
        try:
            # Get input from the user with a yellow 'You' label
            user_input = Prompt.ask("\n[bold yellow]You[/bold yellow]").lower().strip()
            
            # If the user says 'bye', stop the chatbot
            if user_input == "bye" or user_input == "exit":
                console.print("\n[bold red]Chatbot:[/bold red] Goodbye! See you next time!")
                break
                
            # Look for the answer in our dictionary
            response = responses.get(user_input, "I'm still learning! Try asking 'hello' or 'how are you'.")
            
            # Print the chatbot's answer in green
            console.print(f"[bold green]Chatbot:[/bold green] {response}")
            
        except (EOFError, KeyboardInterrupt):
            break

if __name__ == "__main__":
    start_chatbot()