import subprocess


def get_listening_ports():
    result = subprocess.run(
        ["lsof", "-iTCP", "-sTCP:LISTEN", "-nP"],
        capture_output=True,
        text=True,
    )
    rows = []
    for line in result.stdout.splitlines()[1:]:
        parts = line.split()
        rows.append({"program": parts[0], "address": parts[8]})
    return rows


if __name__ == "__main__":
    for row in get_listening_ports():
        label = "EXPOSED" if row["address"].startswith("*:") else "local"
        print(label, row["program"], row["address"])