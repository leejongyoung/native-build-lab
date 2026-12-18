"""Test the installed GUI with local input and start both packaged binaries."""
import hashlib
import json
import os
import shutil
import subprocess
import time
import tkinter as tk
import xml.etree.ElementTree as ET
from pathlib import Path

from koreannet_gtin.gui import App

out = Path("out")
suffix = ".exe" if os.name == "nt" else ""
cli, gui = [Path("project/dist") / (name + suffix) for name in ("koreannet-gtin", "koreannet-gtin-gui")]
valid = "8801045759296"
invalid = "8801045759297"
for value in [valid, invalid]:
    p = subprocess.run([cli, "check", value], capture_output=True, timeout=45)
    if value == valid:
        if p.returncode or b"OK" not in p.stdout:
            raise RuntimeError("Valid code rejected")
    elif p.returncode <= 0 or not p.stderr:
        raise RuntimeError("Invalid input check failed")

root = tk.Tk()
try:
    app = App(root)
    root.update()
    before = app.status.get()
    app.entry.set(invalid)
    root.update()
    if app.status.get() == before or not app.search_button.winfo_exists():
        raise RuntimeError("GUI validation failed")
finally:
    root.destroy()

# This is a process liveness check. Widget assertions above use the installed wheel.
process = subprocess.Popen([gui])
try:
    time.sleep(8)
    if process.poll() is not None:
        raise RuntimeError("GUI exited during startup")
finally:
    if process.poll() is None:
        if os.name == "nt":
            subprocess.run(["taskkill", "/PID", str(process.pid), "/T", "/F"], check=True)
        else:
            process.terminate()
        process.wait(timeout=15)

cases = ET.parse(out / "tests.xml").findall(".//testcase")
passed = sum(not any(node.tag in {"error", "failure", "skipped"} for node in case) for case in cases)
if not passed:
    raise RuntimeError("No passing tests")
for exe in [cli, gui]:
    shutil.copy2(exe, out / exe.name)
report = {
    "revision": os.environ["REVISION"],
    "platform": os.environ["PLATFORM"],
    "tests": len(cases),
    "passed": passed,
    "skipped": len(cases) - passed,
    "cli_valid_invalid": True,
    "wheel_gui_input": True,
    "gui_process_8s": True,
    "sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(out.iterdir())},
}
(out / "report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
print(json.dumps(report))
