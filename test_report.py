import report


def test_report_output(monkeypatch, capsys):
    monkeypatch.setattr(
        report, "check_security", lambda: [("Firewall", True), ("SIP", False)]
    )
    monkeypatch.setattr(
        report,
        "get_listening_ports",
        lambda: [
            {"program": "ControlCe", "address": "*:7000"},
            {"program": "ollama", "address": "127.0.0.1:11434"},
        ],
    )
    report.main()
    output = capsys.readouterr().out
    assert "=== Mac Security Report ===" in output
    assert "OK   Firewall" in output
    assert "WARN SIP" in output
    assert "EXPOSED ControlCe *:7000" in output
    assert "local ollama 127.0.0.1:11434" in output
    