import importlib


def test_init_has_version() -> None:
    if 'tomlcheck':
        mod = importlib.import_module('tomlcheck')
        assert hasattr(mod, '__version__')
