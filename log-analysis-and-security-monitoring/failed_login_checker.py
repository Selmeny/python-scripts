import re
from datetime import datetime

# Path to the log file, change as needed
LOG_FILE = "auth.log"


def main():
    print(f"Analyzing log: {LOG_FILE}")
    print(f"Time started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    attempts = parse_failed_login(LOG_FILE)

    if not attempts:
        print("No failed login attempts found or file missing")
    else:
        print(f"Found {len(attempts)} failed logins attempt(s):")
        for attempt in attempts:
            print(
                f"{attempt['timestamp']} | User: {attempt['user']} | IP: "
                f"{attempt['ip']}",
            )

    print(f"\nFinished at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")


def parse_failed_login(log_path):
    """Read the log file and return a list of empty failed login attempts.
    Each entry is a dict with timestamp, user, and IP address."""
    failed_logins = []
    # Common regex pattern for failed SSG logins, modify it as needed
    pattern = re.compile(
        r"(?P<timestamp>\w{3}\s+\d+\s+\d+:\d+).*Failed password for (?P<user>\S+) "
        r"from (?P<ip>\S+)",
    )

    try:
        with open(log_path, 'r', encoding="utf-8", errors="ignore") as outfile:
            for line in outfile:
                match = pattern.search(line)

                if match:
                    failed_logins.append({
                        "timestamp": match.group("timestamp"),
                        "user": match.group("user"),
                        "ip": match.group("ip"),
                    })
    except FileNotFoundError:
        print(f"Error: log file '{log_path}' not found")
    except Exception as e:
        print(f"Error reading log: {e}")
        return []

    return failed_logins


if __name__ == "__main__":
    main()
