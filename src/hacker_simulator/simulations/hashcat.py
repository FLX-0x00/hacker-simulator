import time
import random
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn

console = Console()

def simulate_hashcat():
    """Simulates a hashcat password cracking session with a progress bar."""
    console.print("hashcat (v6.2.6) starting...\n")
    time.sleep(1)

    hashes = [
        "e5e9fa1ba31ecd1ae84f75caaa474f3a663f05f4",
        "2a7b35c1d942de8e7354239333751d70",
        "772b8c6bed5b223c55834983e46a13a0",
    ]
    
    random_hash = random.choice(hashes)
    
    console.print("[yellow]Session..........:[/yellow] hashcat")
    console.print("[yellow]Status...........:[/yellow] Running")
    console.print("[yellow]Hash.Name........:[/yellow] NTLM")
    console.print(f"[yellow]Hash.Target......:[/yellow] {random_hash[:20]}...")
    console.print("[yellow]Time.Started.....:[/yellow] Mon Nov 17 10:00:00 2025 (0 secs)")
    console.print("[yellow]Time.Estimated...:[/yellow] Mon Nov 17 10:02:15 2025 (2 mins, 15 secs)")
    console.print("[yellow]Guess.Base.......:[/yellow] File (rockyou.txt)")
    console.print("[yellow]Guess.Queue......:[/yellow] 1/1 (100.00%)")
    console.print("\n[bold]Progress.........: 0/14344392 (0.00%)[/bold]")
    console.print("[bold]Rejected.........: 0/0 (0.00%)[/bold]\n")
    time.sleep(2)

    total_guesses = 14344392
    with Progress(
        TextColumn("[bold cyan]Speed.#1.........:"),
        TextColumn("{task.fields[speed]:>12}"),
        TextColumn("{task.fields[unit]}"),
        BarColumn(bar_width=None),
        TextColumn("[bold]Progress...[/bold] {task.percentage:>3.2f}%"),
        TimeRemainingColumn(),
        console=console,
        transient=True,
    ) as progress:
        task = progress.add_task(
            "Cracking", total=total_guesses, speed="0", unit="H/s"
        )
        
        cracked = False
        for i in range(0, total_guesses, int(250000 * random.uniform(0.8, 1.5))):
            speed = random.uniform(250.1, 350.9)
            progress.update(task, advance=i, speed=f"{speed:.2f}", unit="MH/s")
            time.sleep(0.5)
            if i / total_guesses > random.uniform(0.6, 0.9) and not cracked:
                cracked = True
                progress.stop()
                console.print(f"\n[bold green]Recovered........: 1/1 (100.00%) Digests[/bold green]")
                console.print(f"{random_hash}:[bold green]Password123[/bold green]\n")
                time.sleep(1)

    console.print("[yellow]Session..........:[/yellow] hashcat")
    console.print("[yellow]Status...........:[/yellow] [bold green]Cracked[/bold green]")
    console.print("[yellow]Time.Started.....:[/yellow] Mon Nov 17 10:00:00 2025 (1 min, 12 secs)")
    console.print("[yellow]Time.Estimated...:[/yellow] Mon Nov 17 10:01:12 2025 (0 secs)")
    
if __name__ == "__main__":
    simulate_hashcat()
