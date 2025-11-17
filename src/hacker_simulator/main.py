import sys
import time
from rich.console import Console
from hacker_simulator.simulations import (
    simulate_nmap,
    simulate_sqlmap,
    simulate_hashcat,
    simulate_john,
    simulate_metasploit,
    simulate_responder,
    simulate_airodump,
)

console = Console()

# A dictionary mapping tool names to their simulation functions
SIMULATIONS = {
    "nmap": simulate_nmap,
    "sqlmap": simulate_sqlmap,
    "hashcat": simulate_hashcat,
    "john": simulate_john,
    "metasploit": simulate_metasploit,
    "responder": simulate_responder,
    "airodump": simulate_airodump,
}

def print_available_tools():
    """Prints a list of available tools to simulate."""
    console.print("[bold yellow]Hacker Tool Simulator[/bold yellow]")
    console.print("Please provide the name of a tool to simulate.")
    console.print("\n[bold]Available tools:[/bold]")
    for tool in sorted(SIMULATIONS):
        console.print(f"  - {tool}")
    console.print("\n[bold]Options:[/bold]")
    console.print("  -l, --loop     Run the simulation in a continuous loop.")
    console.print("\n[italic]Example: hacker-simulator nmap --loop[/italic]")

def run():
    """
    The main entry point for the command-line tool.
    Parses arguments and runs the selected simulation.
    """
    args = sys.argv[1:]
    if not args:
        print_available_tools()
        sys.exit(1)

    tool_name = None
    run_in_loop = False

    # Simple argument parsing
    for arg in args:
        if arg in ("-l", "--loop"):
            run_in_loop = True
        elif not arg.startswith("-"):
            tool_name = arg.lower()

    if tool_name is None or tool_name not in SIMULATIONS:
        if tool_name:
            console.print(f"[bold red]Error: Tool '{tool_name}' not found.[/bold red]\n")
        print_available_tools()
        sys.exit(1)

    simulation_func = SIMULATIONS[tool_name]

    try:
        if run_in_loop:
            while True:
                console.clear()
                time.sleep(1)
                simulation_func()
                time.sleep(3)
        else:
            simulation_func()
    except (KeyboardInterrupt, EOFError):
        console.print("\n\n[bold red]Simulation terminated by user.[/bold red]")
        sys.exit(0)

if __name__ == "__main__":
    run()
