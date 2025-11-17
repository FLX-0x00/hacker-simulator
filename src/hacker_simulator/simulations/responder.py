import time
import random
from rich.console import Console

console = Console()

def simulate_responder():
    """Simulates Responder starting up and capturing a hash."""
    
    art = r"""
 [bold yellow]__________________________________________________________________[/bold yellow]
 [bold yellow]/                                                                  \\[/bold yellow]
[bold yellow]|[/bold yellow]   [bold white]Responder 3.1.3.0 - LLMNR, NBT-NS, MDNS, DNS/WPAD Poisoner[/bold white]      [bold yellow]|[/bold yellow]
[bold yellow]|[/bold yellow]   [bold white]Author: Laurent Gaffie (laurent.gaffie@trustwave.com)[/bold white]          [bold yellow]|[/bold yellow]
[bold yellow]|[/bold yellow]   [bold white]To kill this script, press [Ctrl-C][/bold white]                            [bold yellow]|[/bold yellow]
 [bold yellow]\__________________________________________________________________/[/bold yellow]
    """
    console.print(art)
    time.sleep(1)

    console.print("[+] Poisoners:")
    console.print("   LLMNR                      [green]On[/green]")
    console.print("   NBT-NS                     [green]On[/green]")
    console.print("   DNS/MDNS                   [green]On[/green]")
    console.print("\n[+] Servers:")
    servers = ["HTTP", "WPAD", "Auth proxy", "HTTPS", "SMB", "Kerberos", "SQL", "FTP", "IMAP", "POP3", "SMTP", "DNS"]
    for server in servers:
        console.print(f"   {server} server{' ' * (19 - len(server))}[green]On[/green]")
        time.sleep(0.05)
    
    console.print("\n[+] Listening for events...")
    
    wait_time = random.uniform(5, 12)
    time.sleep(wait_time)
    
    victim_ip = f"192.168.1.{random.randint(100, 200)}"
    victim_user = f"CORP\\{random.choice(['m.jones', 's.davis', 'j.smith', 'a.brown'])}"
    victim_domain = "WIN-DEV-PC"
    fake_hash = f"{victim_user}::{victim_domain}:1122334455667788:0101000000000000{random.randint(1000,9999)}f0b8ab73712a8e01b2481b32a211c3e9"

    console.print(f"\n[+] [LLMNR]  Poisoned answer sent to {victim_ip} for name an-corp-fileserver.local")
    time.sleep(0.5)
    console.print("[+] [SMB] NTLMv2-SSP hash captured:")
    console.print(f"    Username: {victim_user}")
    console.print(f"    Domain:   {victim_domain}")
    console.print(f"    Hash:     [cyan]{fake_hash}[/cyan]")
    console.print(f"    IP:       {victim_ip}")
    
    console.print("\n[+] Listening for events...")
    # The tool would normally keep running, so we just exit here for the simulation.
    
if __name__ == "__main__":
    simulate_responder()
