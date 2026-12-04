import importlib
import pkgutil

import shop_virge_api_client as pkg


def test_all_modules_import():
    for m in pkgutil.walk_packages(pkg.__path__, pkg.__name__ + "."):
        importlib.import_module(m.name)
