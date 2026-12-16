"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import mintless


def test_version_is_set() -> None:
    assert mintless.__version__
