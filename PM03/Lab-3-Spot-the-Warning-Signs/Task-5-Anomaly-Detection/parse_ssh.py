import re
import csv

INPUT = "/home/kali/sshd_events.txt"
OUTPUT = "/home/kali/ssh_logins.csv"

pattern = re.compile(
    r'^(?P<time>\S+) \S+ sshd-session\[\d+\]: '
    r'(?:Accepted password for (?P<user1>\S+) from (?P<ip1>\S+)|'
    r'Failed password for (?P<user2>\S+) from (?P<ip2>\S+)|'
    r'Invalid user (?P<user3>\S+) from (?P<ip3>\S+))'
)

rows = []
with open(INPUT) as f:
    for line in f:
        m = pattern.match(line)
        if not m:
            continue
        if m.group("user1"):
            rows.append([m.group("time"), m.group("user1"), m.group("ip1"), "success"])
        elif m.group("user2"):
            rows.append([m.group("time"), m.group("user2"), m.group("ip2"), "failed"])
        elif m.group("user3"):
            rows.append([m.group("time"), m.group("user3"), m.group("ip3"), "invalid_user"])

with open(OUTPUT, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["timestamp", "user", "source_ip", "result"])
    writer.writerows(rows)

print(f"Wrote {len(rows)} rows to {OUTPUT}")
