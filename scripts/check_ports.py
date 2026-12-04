#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Tyler Jensen
"""Check that every language port of a code sample behaves the same.

Each sample under examples/ that has a cases.json is run in every language
whose toolchain is installed. A case passes when the port's standard output
and exit status match the case exactly. The Python version is the reference
the cases were written from.

Usage:
    python scripts/check_ports.py [--only LANGUAGE] [--require-all]

--only LANGUAGE   run one language (python, typescript, csharp, go, rust,
                  bash, powershell)
--require-all     treat a missing toolchain as a failure (used in CI)

Exits 0 when every case run passes, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parent.parent / "examples"

# sample -> language -> entry point, relative to the sample directory
PORTS = {
    "change-size": {
        "python": "python/change_size.py",
        "typescript": "typescript/change-size.ts",
        "csharp": "csharp/change-size.csproj",
        "go": "go",
        "rust": "rust",
        "bash": "bash/change-size.sh",
        "powershell": "powershell/Get-ChangeSize.ps1",
    },
    "risk-tier": {
        "python": "python/risk_tier.py",
        "typescript": "typescript/risk-tier.ts",
        "csharp": "csharp/risk-tier.csproj",
        "go": "go",
        "rust": "rust",
        "bash": "bash/risk-tier.sh",
        "powershell": "powershell/Get-RiskTier.ps1",
    },
}
TOOLS = {
    "python": None,
    "typescript": "node",
    "csharp": "dotnet",
    "go": "go",
    "rust": "cargo",
    "bash": "bash",
    "powershell": "pwsh",
}


def prepare(sample: str, language: str, entry: str, build_dir: Path) -> list[str]:
    """Build the port if it needs building and return its command prefix."""
    sample_dir = EXAMPLES / sample
    if language == "python":
        return [sys.executable, entry]
    if language == "typescript":
        return ["node", entry]
    if language == "bash":
        return ["bash", entry]
    if language == "powershell":
        return ["pwsh", "-NoProfile", "-NonInteractive", "-Command"]
    out = build_dir / f"{sample}-{language}"
    if language == "csharp":
        subprocess.run(
            ["dotnet", "build", entry, "-c", "Release", "-o", str(out), "--nologo", "-v", "q"],
            cwd=sample_dir, check=True, capture_output=True, text=True, timeout=600,
        )
        return ["dotnet", str(out / f"{sample}.dll")]
    if language == "go":
        binary = out / (sample + (".exe" if sys.platform == "win32" else ""))
        subprocess.run(
            ["go", "build", "-o", str(binary), "."],
            cwd=sample_dir / entry, check=True, capture_output=True, text=True, timeout=600,
        )
        return [str(binary)]
    if language == "rust":
        subprocess.run(
            ["cargo", "build", "--release", "--quiet", "--locked", "--target-dir", str(out)],
            cwd=sample_dir / entry, check=True, capture_output=True, text=True, timeout=900,
        )
        return [str(out / "release" / (sample + (".exe" if sys.platform == "win32" else "")))]
    raise ValueError(language)


def variants(sample: str, language: str) -> list[tuple[str, str | None]]:
    """Return (label suffix, rules extension) for each way to run a port.

    The Bash risk-tier port reads tab-separated rules with no other tools, and
    JSON rules when jq is installed. Both are checked when possible.
    """
    if (sample, language) != ("risk-tier", "bash"):
        return [("", None)]
    found = [(" (tab-separated rules)", ".tsv")]
    if shutil.which("jq"):
        found.append((" (JSON rules)", ".json"))
    return found


def gnu_args(case: dict, rules_ext: str | None) -> list[str]:
    args: list[str] = []
    for key, value in case.get("options", {}).items():
        if rules_ext and key == "rules":
            value = str(value).removesuffix(".json") + rules_ext
        if value is True:
            args.append(f"--{key}")
        elif isinstance(value, list):
            for item in value:
                args += [f"--{key}", str(item)]
        else:
            args += [f"--{key}", str(value)]
    return args + case.get("paths", [])


def powershell_command(entry: str, case: dict) -> str:
    def quote(value: object) -> str:
        return "'" + str(value).replace("'", "''") + "'"

    parts = [f"& {quote('./' + entry)}"]
    for key, value in case.get("options", {}).items():
        name = "-" + "".join(word.capitalize() for word in key.split("-"))
        if value is True:
            parts.append(name)
        elif isinstance(value, list):
            parts += [name, ",".join(quote(item) for item in value)]
        else:
            parts += [name, quote(value)]
    if case.get("paths"):
        parts += ["-Paths", ",".join(quote(path) for path in case["paths"])]
    command = " ".join(parts)
    if "stdin" in case:
        command = "$input | " + command
    return command + "; exit $LASTEXITCODE"


def run_case(
    sample: str, language: str, entry: str, prefix: list[str], case: dict, rules_ext: str | None
) -> str | None:
    """Run one case. Return None on a pass, or a description of the failure."""
    if language == "powershell":
        command = prefix + [powershell_command(entry, case)]
    else:
        command = prefix + gnu_args(case, rules_ext)
    try:
        result = subprocess.run(
            command, cwd=EXAMPLES / sample, input=case.get("stdin", ""),
            capture_output=True, text=True, timeout=120,
        )
    except subprocess.TimeoutExpired:
        return "timed out"
    actual = result.stdout.replace("\r\n", "\n").rstrip("\n")
    expected = case["stdout"].rstrip("\n")
    problems = []
    if result.returncode != case["exit"]:
        problems.append(f"exit status {result.returncode}, expected {case['exit']}")
    if actual != expected:
        problems.append(f"stdout differs\n--- expected\n{expected}\n--- actual\n{actual}")
    if problems and result.stderr.strip():
        problems.append(f"stderr: {result.stderr.strip()}")
    return "\n".join(problems) or None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--only", choices=sorted(TOOLS))
    parser.add_argument("--require-all", action="store_true")
    args = parser.parse_args(argv)

    failures = 0
    skipped: set[str] = set()
    with tempfile.TemporaryDirectory() as tmp:
        for sample, ports in PORTS.items():
            cases = json.loads((EXAMPLES / sample / "cases.json").read_text(encoding="utf-8"))
            for language, entry in ports.items():
                if args.only and language != args.only:
                    continue
                tool = TOOLS[language]
                if tool and not shutil.which(tool):
                    skipped.add(language)
                    continue
                label = f"{sample} / {language}"
                try:
                    prefix = prepare(sample, language, entry, Path(tmp))
                except subprocess.CalledProcessError as error:
                    failures += 1
                    print(f"FAIL {label}: build failed\n{error.stdout}{error.stderr}")
                    continue
                for suffix, rules_ext in variants(sample, language):
                    failed = 0
                    for case in cases:
                        problem = run_case(sample, language, entry, prefix, case, rules_ext)
                        if problem:
                            failed += 1
                            print(f"FAIL {label}{suffix}: {case['name']}\n{problem}\n")
                    failures += failed
                    if not failed:
                        print(f"ok   {label}{suffix}: {len(cases)} cases")
                if (sample, language) == ("risk-tier", "bash") and not shutil.which("jq"):
                    skipped.add("bash with JSON rules")

    for language in sorted(skipped):
        print(f"skip {language}: '{TOOLS.get(language, 'jq')}' is not installed")
    if args.require_all and skipped:
        failures += len(skipped)
    if failures:
        print(f"{failures} failure(s)")
        return 1
    print("All ports that were run agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
