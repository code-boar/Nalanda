"""Nalanda — a simplified collection and metadata manager for Jellyfin,
inspired by Kometa."""

import tomllib
from pathlib import Path

# Single source of truth for the version: the `project.version` field in
# pyproject.toml at the repo root. The release workflow reads that same field,
# so cutting a release is a one-line version edit there; this module reads it
# and never keeps its own copy.
with (Path(__file__).resolve().parent.parent / "pyproject.toml").open("rb") as fh:
    __version__ = tomllib.load(fh)["project"]["version"]
