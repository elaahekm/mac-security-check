import subprocess


def run(cmd):
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout.strip()


def check_security():
    firewall = run(["/usr/libexec/ApplicationFirewall/socketfilterfw", "--getglobalstate"])
    filevault = run(["fdesetup", "status"])
    sip = run(["csrutil", "status"])
    gatekeeper = run(["spctl", "--status"])
    return [
        ("Firewall", "enabled" in firewall),
        ("FileVault", "FileVault is On" in filevault),
        ("SIP", "enabled" in sip),
        ("Gatekeeper", "enabled" in gatekeeper),
    ]


if __name__ == "__main__":
    for name, ok in check_security():
        print("OK  " if ok else "WARN", name)