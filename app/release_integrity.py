"""Generate a checksum for a release archive."""

import hashlib
from pathlib import Path


def calculate_release_checksum(archive_file: str | Path) -> str:
    """Return a hexadecimal checksum for a release file."""
    data = Path(archive_file).read_bytes()
    return hashlib.sha256(data).hexdigest()
