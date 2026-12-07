#!/usr/bin/env python3
"""Cross-platform binary, WASM, and Node.js resolver for the ITPoK Observation Lab."""

from __future__ import annotations

import os
from pathlib import Path
import platform
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def host_key() -> tuple[str, str]:
    sys_name = platform.system().lower()
    mach = platform.machine().lower()
    if mach in ("x86_64", "amd64"):
        arch = "amd64"
    elif mach in ("arm64", "aarch64"):
        arch = "arm64"
    else:
        arch = mach
    return sys_name, arch


def find_native_binary(root: Path = ROOT, override: Path | None = None) -> Path | None:
    """Return an executable native itpok-observe binary matching the current host, or None."""
    if override is not None:
        p = Path(override)
        return p if p.is_file() and os.access(p, os.X_OK) else None

    env_override = os.environ.get("ITPOK_BIN")
    if env_override:
        p = Path(env_override)
        if p.is_file() and os.access(p, os.X_OK):
            return p

    sys_name, arch = host_key()
    candidates: list[Path] = []
    if sys_name == "darwin" and arch == "arm64":
        candidates.extend([
            root / "bin" / "itpok-observe-darwin-arm64",
            root / "bin" / "itpok-observe",
        ])
    elif sys_name == "linux" and arch == "amd64":
        candidates.extend([
            root / "bin" / "itpok-observe-linux-amd64",
        ])

    for cand in candidates:
        if cand.is_file() and os.access(cand, os.X_OK):
            return cand
    return None


def find_wasm_module(root: Path = ROOT, override: Path | None = None) -> Path:
    """Return the portable zero-import observe.wasm module path."""
    if override is not None:
        p = Path(override)
        if p.is_file():
            return p
        raise FileNotFoundError(f"WASM module not found: {p}")

    for cand in (root / "wasm" / "observe.wasm", root / "web" / "public" / "observe.wasm"):
        if cand.is_file():
            return cand
    raise FileNotFoundError("Could not locate observe.wasm in wasm/ or web/public/")


def find_node() -> str | None:
    """Locate a working Node.js binary on PATH or common install locations."""
    candidates = [
        shutil.which("node"),
        str(Path.home() / ".asdf" / "shims" / "node"),
        "/opt/homebrew/bin/node",
        "/usr/local/bin/node",
        "/usr/bin/node",
    ]
    seen: set[str] = set()
    for cand in candidates:
        if not cand or cand in seen:
            continue
        seen.add(cand)
        if Path(cand).is_file():
            try:
                r = subprocess.run([cand, "--version"], capture_output=True, text=True, check=False)
                if r.returncode == 0 and r.stdout.strip().startswith("v"):
                    return cand
            except OSError:
                continue
    return None
