import hashlib
import json
import os
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

out = Path("out")
web = Path("project/apps/web/dist")
if not (web / "index.html").stat().st_size or not any(web.rglob("*.js")):
    raise ValueError("missing web build")
shutil.make_archive("out/web", "zip", web)
args = ["--seed", "7", "테스트 문장입니다"]
commands = [
    ["node", "project/packages/cli/dist/bin.js"],
    [sys.executable, "-m", "spamhell"],
]
outputs = []
for cmd in commands:
    outputs.append(subprocess.check_output(cmd + args, encoding="utf8").strip())
    if subprocess.run(cmd + ["--unknown-option"]).returncode != 2:
        raise ValueError("invalid option accepted")
if not outputs[0] or outputs[0] != outputs[1]:
    raise ValueError("CLI mismatch")

counts = {}
for suite in ["node", "python"]:
    cases = ET.parse(out / (suite + ".xml")).findall(".//testcase")
    skipped = sum(c.find("skipped") is not None for c in cases)
    if len(cases) <= skipped or any(
        c.find("error") is not None or c.find("failure") is not None for c in cases
    ):
        raise ValueError(suite)
    counts[suite] = dict(passed=len(cases) - skipped, skipped=skipped)
if len(list(out.glob("*.tgz"))) != 3:
    raise ValueError("npm archives")
report = dict(
    platform=os.environ["PLATFORM"],
    revision=os.environ["REVISION"],
    suites=counts,
    cli_parity=True,
    web_build=True,
    sha256={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir()},
)
print(json.dumps(report))
(out / "report.json").write_text(json.dumps(report), encoding="utf8")
