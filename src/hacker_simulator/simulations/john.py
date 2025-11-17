import time
import random
from rich.console import Console

console = Console()

def simulate_john():
    """Simulates a John the Ripper password cracking session."""
    console.print("Using default input encoding: UTF-8")
    console.print("Loaded 1 password hash (descrypt, traditional crypt(3) [DES 256/256 AVX2])")
    time.sleep(1)
    console.print("Cost 1 (algorithm [DES 256/256 AVX2]) is 50400 for all loaded hashes")
    console.print("Will run 4 OpenMP threads")
    time.sleep(0.5)
    console.print("Press 'q' or Ctrl-C to abort, almost any other key for status")
    time.sleep(2)

    guesses = 0
    total_time_sec = random.randint(60, 120)
    start_time = time.time()
    
    cracked = False
    
    try:
        while time.time() - start_time < total_time_sec:
            guesses_this_round = random.randint(100000, 500000)
            guesses += guesses_this_round
            g_per_s = guesses_this_round / 0.5
            
            # 0g 0:00:00:12 - 3/3 (100%) 123456g/s 123.4p/s 123.4c/s 12345C/s sample..pass123
            elapsed_time = time.time() - start_time
            elapsed_str = time.strftime("0:%H:%M:%S", time.gmtime(elapsed_time))
            
            # Simulate finding the password partway through
            if elapsed_time > total_time_sec * random.uniform(0.7, 0.95) and not cracked:
                cracked = True
                console.print(f"password123      (user01)")
                console.print("1g 0:00:01:15 DONE (2025-11-17 10:30) 13.33g/s 1234Kp/s 1234Kc/s 1234KC/s p@ssw0rd..program")
                break

            console.print(
                f"{guesses // 1000000}g {elapsed_str} - 0/3 (0%) {int(g_per_s/1000)}g/s {int(g_per_s/10000)}p/s {int(g_per_s/10000)}c/s {int(g_per_s/10000)}C/s pass{random.randint(100,999)}..pass{random.randint(1000,9999)}",
                end="\r"
            )
            time.sleep(0.5)
            
    except KeyboardInterrupt:
        console.print("\nAborted.")

    if cracked:
        console.print("\nSession completed.")
    else:
        # This part will run if the loop finishes without cracking
        console.print(f"\n{guesses // 1000000}g {time.strftime('0:%H:%M:%S', time.gmtime(total_time_sec))}")
        console.print("Session timed out.")

if __name__ == "__main__":
    simulate_john()
