import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_version_matches_spec():
    spec = json.loads((ROOT.parent / "openapi.json").read_text())
    pyproject = (ROOT / "pyproject.toml").read_text()
    match = re.search(r'(?m)^version = "(.*)"$', pyproject)
    assert match and match.group(1) == spec["info"]["version"]


def test_shop_config_models_are_generated():
    # Guards the Input/Output title fix: without it ShopConfig and everything
    # that references it disappears from the generated client.
    from shop_virge_api_client import models

    assert any(name.startswith("ShopConfig") for name in dir(models))


def test_clients_are_exposed():
    from shop_virge_api_client import AuthenticatedClient, Client

    assert Client and AuthenticatedClient


def test_py_typed_marker_exists():
    assert (ROOT / "shop_virge_api_client" / "py.typed").exists()


def test_declared_dependencies_cover_generated_imports():
    # The generated code must only import third-party packages that the
    # package declares as dependencies (e.g. httpx vs httpx2).
    import ast
    import sys
    import tomllib

    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text())
    declared = {
        re.split(r"[<>=!~\[ ;]", dep, maxsplit=1)[0].lower().replace("-", "_")
        for dep in pyproject["project"]["dependencies"]
    }
    declared = {{"python_dateutil": "dateutil"}.get(name, name) for name in declared}
    used = set()
    for path in (ROOT / "shop_virge_api_client").rglob("*.py"):
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.Import):
                used |= {alias.name.split(".")[0] for alias in node.names}
            elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
                used.add(node.module.split(".")[0])
    third_party = {name for name in used if name not in sys.stdlib_module_names}
    assert third_party <= declared, sorted(third_party - declared)
