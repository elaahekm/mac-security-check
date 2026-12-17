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


def label_for(address):
    return "EXPOSED" if address.startswith("*:") else "local"


if __name__ == "__main__":
    for row in get_listening_ports():
        print(label_for(row["address"]), row["program"], row["address"])