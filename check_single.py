import requests
from colorama import Fore, init

init(autoreset=True)

def check_subdomain(domain, subdomain):
    url = f"http://{subdomain}.{domain}"
    try:
        response = requests.get(url, timeout=3)
        if response.status_code < 400:
            print(f"{Fore.GREEN}[+] Found: {url}")
        else:
            print(f"{Fore.YELLOW}[-] Inactive: {url} (Status: {response.status_code})")
    except requests.ConnectionError:
        print(f"{Fore.RED}[!] Failed to connect: {url}")
    except requests.Timeout:
        print(f"{Fore.MAGENTA}[!] Timed out: {url}")

if __name__ == "__main__":
    domain = input("Enter main domain (e.g., example.com): ").strip()
    subdomain = input("Enter subdomain to test (e.g., www): ").strip()
    check_subdomain(domain, subdomain)
