"""Generate the Python client from ../openapi.json and sync the package version."""

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = ROOT.parent / "openapi.json"
PKG = ROOT / "shop_virge_api_client"


def suffix_titles(spec: dict) -> dict:
    # FastAPI emits X-Input / X-Output schema pairs that share the title "X".
    # Without unique titles openapi-python-client drops them (e.g. ShopConfig).
    for name, schema in spec.get("components", {}).get("schemas", {}).items():
        for suffix in ("Input", "Output"):
            if name.endswith(f"-{suffix}"):
                title = schema.get("title", name[: -len(suffix) - 1])
                if not title.endswith(suffix):
                    schema["title"] = f"{title} {suffix}"
    return spec


def find_package(out: Path) -> Path:
    # Depending on the generator version the package is either `out` itself
    # or a directory inside it.
    if (out / "client.py").exists():
        return out
    for candidate in out.iterdir():
        if candidate.is_dir() and (candidate / "client.py").exists():
            return candidate
    raise SystemExit(
        f"Generated package not found in {out}: {sorted(p.name for p in out.iterdir())}"
    )


def main() -> None:
    spec = json.loads(SPEC.read_text())
    with tempfile.TemporaryDirectory() as tmp:
        patched = Path(tmp) / "openapi.json"
        patched.write_text(json.dumps(suffix_titles(spec)))
        out = Path(tmp) / "out"
        subprocess.run(
            [
                "openapi-python-client",
                "generate",
                "--path",
                str(patched),
                "--config",
                str(ROOT / "config.yml"),
                "--meta",
                "none",
                "--output-path",
                str(out),
                "--overwrite",
            ],
            check=True,
        )
        shutil.rmtree(PKG, ignore_errors=True)
        shutil.copytree(find_package(out), PKG)
        (PKG / "py.typed").touch()  # PEP 561 marker, not emitted by --meta none

    pyproject = ROOT / "pyproject.toml"
    pyproject.write_text(
        re.sub(
            r'(?m)^version = ".*"$',
            f'version = "{spec["info"]["version"]}"',
            pyproject.read_text(),
            count=1,
        )
    )


if __name__ == "__main__":
    main()
