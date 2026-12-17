import security_checks


def fake_run_factory(outputs):
    def fake_run(cmd):
        return outputs[cmd[0]]
    return fake_run


ALL_ON = {
    "/usr/libexec/ApplicationFirewall/socketfilterfw": "Firewall is enabled. (State = 1)",
    "fdesetup": "FileVault is On.",
    "csrutil": "System Integrity Protection status: enabled.",
    "spctl": "assessments enabled",
}


def test_all_ok(monkeypatch):
    monkeypatch.setattr(security_checks, "run", fake_run_factory(ALL_ON))
    results = security_checks.check_security()
    assert all(ok for name, ok in results)


def test_filevault_off(monkeypatch):
    outputs = dict(ALL_ON)
    outputs["fdesetup"] = "FileVault is Off."
    monkeypatch.setattr(security_checks, "run", fake_run_factory(outputs))
    results = dict(security_checks.check_security())
    assert results["FileVault"] is False
    assert results["Firewall"] is True