import threading
import requests
from tqdm import tqdm
from colorama import init, Fore

init(autoreset=True)

domain = "example.com"  # <-change as needed
subdomain_file = "subdomains.txt"
output_file = "discovered_subdomains.txt"
lock = threading.Lock()

# Load subdomains
with open(subdomain_file, "r") as f:
    subdomains = [line.strip() for line in f if line.strip()]

# Clears previous output
open(output_file, "w").close()

# Progress bar
progress = tqdm(total=len(subdomains), desc="Scanning")

def check_subdomain(subdomain):
    url = f"http://{subdomain}.{domain}"
    try:
        response = requests.get(url, timeout=3)
        if response.status_code < 400:
            print(f"{Fore.GREEN}[+] Found: {url}")
            with lock:
                with open(output_file, "a") as out:
                    out.write(url + "\n")
        else:
            print(f"{Fore.YELLOW}[!] Got status {response.status_code} for {url}")
    except requests.RequestException:
        print(f"{Fore.RED}[-] Unreachable: {url}")
    finally:
        progress.update(1)

# Launch threads
threads = []
for sub in subdomains:
    t = threading.Thread(target=check_subdomain, args=(sub,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

progress.close()
print(f"\n{Fore.CYAN}[✓] Scan Complete. Results saved in {output_file}")
import sys

if __name__ == "__main__":
    print(f"{Fore.CYAN}\n[✓] {len(open(output_file).readlines())} active subdomains found.")
    sys.exit(0)