"""Real static analysis of a small APK built with aapt + dx from tests/fixtures/src."""
import shutil
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from phedev.android_lab import inspector
from phedev.config import Config
from phedev.server.app import create_app
from test_mock import FakeEngine

APK = Path(__file__).parent / "fixtures" / "sample.apk"


def test_inspect_real_apk():
    report = inspector.inspect(APK)
    assert report["errors"] == []
    assert report["package"] == "dev.phedev.sample"
    assert (report["min_sdk"], report["target_sdk"]) == ("21", "23")
    assert "android.permission.READ_SMS" in report["permissions"]
    titles = {f["title"] for f in report["findings"]}
    assert {"Application is debuggable", "Exported component without permission"} <= titles
    assert "dev.phedev.sample.Main" in report["classes"]
    assert inspector.search_symbols(report, "isadmin")
    assert "# APK report" in inspector.markdown(report)


def test_upload_endpoint(tmp_path):
    with TestClient(create_app(Config(), FakeEngine(), tmp_path)) as c:
        r = c.post("/api/apk/analyze?name=sample.apk", content=APK.read_bytes())
        assert r.status_code == 200 and r.json()["package"] == "dev.phedev.sample"
        assert c.post("/api/apk/analyze", content=b"junk").status_code == 400


def test_corrupt_apk_parts_are_reported(tmp_path):
    import zipfile
    bad = tmp_path / "bad.apk"
    with zipfile.ZipFile(bad, "w") as z:
        z.writestr("AndroidManifest.xml", b"\x03\x00\x08\x00garbage")
        z.writestr("classes.dex", b"dex\n035\0" + b"\xff" * 200)
    assert len(inspector.inspect(bad)["errors"]) == 2


def test_cli_find(capsys):
    from phedev.cli.main import main
    assert main(["analyze", str(APK), "--find", "isadmin"]) == 0
    assert "dev.phedev.sample.Main#isAdmin" in capsys.readouterr().out


def test_smali(tmp_path):
    (tmp_path / "A.smali").write_text(".class public Lx/A;\n.method public f()V\n"
                                      "    invoke-static {}, Lx/B;->g()V\n.end method\n")
    assert inspector.analyze_smali(tmp_path) == {"x.A": {"methods": ["f"], "invokes": 1}}


@pytest.mark.skipif(not shutil.which("jadx"), reason="jadx not on PATH")
def test_jadx_real(tmp_path):
    result = inspector.decompile(APK, tmp_path)
    assert result["ok"] and result["sources"] >= 1
    titles = {h["title"] for h in inspector.analyze_sources(tmp_path)}
    assert any("==" in t for t in titles) and any("Empty catch" in t for t in titles)
