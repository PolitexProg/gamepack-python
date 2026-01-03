from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt 
import cli.guess_number as gs
from cli.spc import rock_paper_scissors
from cli.viktorina import run_quiz
console = Console()

def main() -> None:
    while True:
        table = Table(title="Game Center", show_header=True, header_style="bold magenta")
        table.add_column("ID", style="dim", width=6)
        table.add_column("Game Name", min_width=20)

        table.add_row("1", "Guess the Number")
        table.add_row("2", "Rock-Paper-Scissors")
        table.add_row("3", "Viktorina")

        table.add_row("q", "Quit")
        console.print("\n", table)
        choice = Prompt.ask("Select a game ID", choices=["1", "2", "3", "q"], default="q")

        if choice == "1":
            gs.guess_number_game()
        elif choice == "2":
            rock_paper_scissors()
        elif choice == "3":
            run_quiz()
        elif choice == "q":
            console.print("[bold yellow]Goodbye![/bold yellow] 👋")
            break
        else:
            console.print("[red]Invalid selection.[/red]")

if __name__ == "__main__":
    main()
