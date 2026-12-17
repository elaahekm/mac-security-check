from check_ports import get_listening_ports, label_for
from security_checks import check_security


def main():
    print("=== Mac Security Report ===")
    print()
    print("Settings:")
    for name, ok in check_security():
        print("  ", "OK  " if ok else "WARN", name)
    print()
    print("Listening ports:")
    for row in get_listening_ports():
        label = label_for(row["address"])
        print("  ", label, row["program"], row["address"])


if __name__ == "__main__":
    main()