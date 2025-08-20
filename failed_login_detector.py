import sys
import re
from collections import Counter

def parse_log(filepath):
    """Parse log file for failed login attempts."""
    failed_attempts = []
    pattern = re.compile(r"(Failed|Invalid).*?from\s+(\d+\.\d+\.\d+\.\d+)")
    
    with open(filepath, "r", errors="ignore") as f:
        for line in f:
            match = pattern.search(line)
            if match:
                ip = match.group(2)
                failed_attempts.append(ip)
    return failed_attempts

def main():
    if len(sys.argv) < 2:
        print(f"Usage: python {sys.argv[0]} <logfile>")
        sys.exit(1)

    filepath = sys.argv[1]
    attempts = parse_log(filepath)

    if not attempts:
        print("[-] No failed login attempts found.")
        return

    print(f"[+] Found {len(attempts)} failed login attempts")
    counter = Counter(attempts)

    print("\nTop offending IPs:")
    for ip, count in counter.most_common(10):
        print(f"{ip} → {count} attempts")

if __name__ == "__main__":
    main()
