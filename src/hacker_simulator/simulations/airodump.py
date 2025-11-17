import time
import random
from rich.console import Console
from rich.live import Live
from rich.table import Table

console = Console()

def generate_random_mac():
    return ":".join([f"{random.randint(0, 255):02X}" for _ in range(6)])

def generate_wifi_table() -> Table:
    """Generates a table of WiFi networks."""
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("BSSID", style="cyan", no_wrap=True)
    table.add_column("PWR", style="green")
    table.add_column("Beacons", style="yellow")
    table.add_column("#Data", style="yellow")
    table.add_column("CH", style="green")
    table.add_column("MB", style="green")
    table.add_column("ENC", style="red")
    table.add_column("CIPHER", style="red")
    table.add_column("AUTH", style="red")
    table.add_column("ESSID", style="bright_blue")

    # Static list of networks to make it look consistent
    networks = [
        ("F8:9E:2C:7B:A0:D1", "UPC-Guest-Network", 11, "WPA2", "CCMP", "PSK"),
        ("A0:B3:95:D4:E1:F2", "Telekom-Fon", 6, "WPA2", "CCMP", "MGT"),
        ("C4:71:54:9A:B2:C3", "Vodafone-Hotspot", 1, "OPN", "", ""),
        ("1A:2B:3C:4D:5E:6F", "FRITZ!Box 7590", 11, "WPA2", "CCMP", "PSK"),
        ("DE:AD:BE:EF:CA:FE", "HiddenNetwork", 1, "WPA2", "TKIP", "PSK"),
    ]

    for bssid, essid, ch, enc, cipher, auth in networks:
        pwr = -random.randint(30, 80)
        beacons = random.randint(100, 1000)
        data = random.randint(0, 50)
        mb = random.choice(["54e.", "130", "300"])
        
        # Occasionally change power and data
        if random.random() < 0.3:
            pwr += random.randint(-5, 5)
        if random.random() < 0.7:
            data += random.randint(1, 10)

        table.add_row(
            bssid, str(pwr), str(beacons), str(data), str(ch), mb, enc, cipher, auth, essid
        )

    return table

def simulate_airodump():
    """Simulates an airodump-ng scan with a live-updating table."""
    with Live(generate_wifi_table(), screen=True, transient=True, refresh_per_second=2) as live:
        try:
            for _ in range(120):  # Run for about 60 seconds
                time.sleep(0.5)
                live.update(generate_wifi_table())
        except KeyboardInterrupt:
            pass

if __name__ == "__main__":
    simulate_airodump()
