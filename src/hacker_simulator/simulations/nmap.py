import time
import random
from rich.console import Console

console = Console()

def simulate_nmap():
    """Simulates a verbose nmap scan."""
    target_ip = f"10.10.11.{random.randint(100, 254)}"
    console.print(f"[+] Starting Nmap 7.92 ( https://nmap.org ) at 2025-11-17 10:05 CET")
    time.sleep(1.5)
    console.print(f"[+] Nmap scan report for {target_ip}")
    time.sleep(1)
    console.print(f"Host is up (0.0{random.randint(20, 50)}s latency).")
    time.sleep(0.5)
    console.print("Not shown: 990 closed tcp ports (reset)")
    time.sleep(2)

    ports = [
        ("21/tcp", "ftp", "vsftpd 3.0.3"),
        ("22/tcp", "ssh", "OpenSSH 7.6p1 Ubuntu 4ubuntu0.3 (Ubuntu Linux; protocol 2.0)"),
        ("80/tcp", "http", "Apache httpd 2.4.29 ((Ubuntu))"),
        ("111/tcp", "rpcbind", "2-4 (RPC #100000)"),
        ("139/tcp", "netbios-ssn", "Samba smbd 3.X - 4.X (workgroup: WORKGROUP)"),
        ("445/tcp", "netbios-ssn", "Samba smbd 4.7.6-Ubuntu (workgroup: WORKGROUP)"),
        ("2049/tcp", "nfs_acl", "3 (RPC #100227)"),
        ("3306/tcp", "mysql", "MySQL 5.7.22-0ubuntu0.18.04.1"),
        ("8080/tcp", "http-proxy", "Apache Tomcat/Coyote JSP engine 1.1"),
    ]
    
    console.print(f"[bold]PORT      STATE SERVICE     VERSION[/bold]")
    for port, service, version in ports:
        console.print(f"{port.ljust(9)} [green]open[/green]  {service.ljust(11)} {version}")
        time.sleep(random.uniform(0.3, 1.2))

    time.sleep(1)
    scan_time = round(random.uniform(12.0, 25.0), 2)
    console.print(f"\n[+] Nmap done: 1 IP address (1 host up) scanned in {scan_time} seconds")

if __name__ == "__main__":
    simulate_nmap()
