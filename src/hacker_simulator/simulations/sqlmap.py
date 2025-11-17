import time
import random
from rich.console import Console

console = Console()

def simulate_sqlmap():
    """Simulates a sqlmap vulnerability scan and enumeration."""
    target_url = f"http://www.vulnwebapp.com/product.php?id={random.randint(1, 100)}"
    
    console.print(f"[white][{time.strftime('%H:%M:%S')}] [INFO] starting sqlmap/1.8.3#stable (https://sqlmap.org)[/white]")
    time.sleep(1)
    console.print(f"[white][{time.strftime('%H:%M:%S')}] [INFO] testing connection to the target URL '{target_url}'[/white]")
    time.sleep(2)
    console.print(f"[white][{time.strftime('%H:%M:%S')}] [INFO] testing if the target is vulnerable to SQL injection[/white]")
    time.sleep(3)
    
    console.print(f"[yellow][{time.strftime('%H:%M:%S')}] [CRITICAL] GET parameter 'id' is vulnerable. Do you want to keep testing the others (if any)? [y/N] N[/yellow]")
    time.sleep(0.5)
    
    console.print("\nsqlmap identified the following injection point(s) with a total of 67 HTTP(s) requests:")
    console.print("---")
    console.print("Parameter: id (GET)")
    console.print("    Type: boolean-based blind")
    console.print("    Title: AND boolean-based blind - WHERE or HAVING clause")
    console.print(f"    Payload: id={random.randint(1,100)} AND 1421=1421")
    console.print("---\n")
    time.sleep(2)

    console.print(f"[white][{time.strftime('%H:%M:%S')}] [INFO] the back-end DBMS is MySQL[/white]")
    time.sleep(0.5)
    console.print(f"[white][{time.strftime('%H:%M:%S')}] [INFO] fetching database names[/white]")
    time.sleep(2)

    databases = [
        "information_schema",
        "mysql",
        "performance_schema",
        "users_db",
        "sys",
        "webapp_prod"
    ]
    
    console.print("available databases [6]:")
    for db in databases:
        console.print(f"[*] [green]{db}[/green]")
        time.sleep(random.uniform(0.1, 0.4))
        
    time.sleep(1)
    console.print(f"\n[white][{time.strftime('%H:%M:%S')}] [INFO] sqlmap finished[/white]")

if __name__ == "__main__":
    simulate_sqlmap()
