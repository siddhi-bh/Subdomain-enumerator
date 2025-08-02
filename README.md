# 🕵️‍♀️ Subdomain Enumeration Tool (Python + Threading)

A fast, multithreaded subdomain scanner built in Python. It reads a list of subdomains, checks which ones are alive under a target domain, and logs the active ones — like a recon ninja.

---

## 💡 What It Does

- Reads possible subdomains from `subdomains.txt`
- Combines them with a main domain (like `admin.google.com`)
- Sends HTTP requests using `requests`
- Uses multithreading for speed
- Tracks progress with `tqdm`
- Adds color-coded output with `colorama`
- Saves found subdomains to `discovered_subdomains.txt`

---

## 🧠 Why This Project?

Subdomain enumeration is a core step in ethical hacking. It helps identify exposed services, hidden dashboards, and misconfigured subdomains. This project teaches you:
- Networking basics
- Recon automation
- Python multithreading
- Clean output handling

---

## 🗂️ Files in This Project

| File                | Purpose                                      |
|---------------------|----------------------------------------------|
| `enumerator.py`     | Main multithreaded subdomain scanner         |
| `check_single.py`   | Manually check a single subdomain            |
| `subdomains.txt`    | Your wordlist of subdomains to test          |
| `discovered_subdomains.txt` | Auto-generated — active subdomains saved here |
| `README.md`         | This file — explains everything              |

---

## ⚙️ Requirements

Python 3.8+ (tested on 3.11). Install dependencies:

```bash
pip install requests tqdm colorama