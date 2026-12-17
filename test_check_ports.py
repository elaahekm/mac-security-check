import subprocess

import check_ports


def test_label_exposed():
    assert check_ports.label_for("*:7000") == "EXPOSED"


def test_label_local():
    assert check_ports.label_for("127.0.0.1:11434") == "local"


def test_get_listening_ports(monkeypatch):
    fake_output = (
        "COMMAND   PID USER   FD   TYPE DEVICE SIZE/OFF NODE NAME\n"
        "ControlCe 100 me    8u  IPv4 0x1    0t0      TCP *:7000 (LISTEN)\n"
        "ollama    200 me    3u  IPv4 0x2    0t0      TCP 127.0.0.1:11434 (LISTEN)\n"
    )

    def fake_run(cmd, capture_output, text):
        return subprocess.CompletedProcess(cmd, 0, stdout=fake_output)

    monkeypatch.setattr(check_ports.subprocess, "run", fake_run)
    rows = check_ports.get_listening_ports()
    assert rows == [
        {"program": "ControlCe", "address": "*:7000"},
        {"program": "ollama", "address": "127.0.0.1:11434"},
    ]