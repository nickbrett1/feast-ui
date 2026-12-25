"""Smoke test: the src-layout package installs and imports cleanly."""


def test_package_imports():
    import feast_ui

    assert feast_ui.__version__
