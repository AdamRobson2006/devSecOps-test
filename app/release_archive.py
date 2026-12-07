"""Package an application release into a ZIP archive."""

from pathlib import Path
from subprocess import run
from sys import executable


def create_release_archive(source_file: str | Path, archive_file: str | Path) -> Path:
    """Create a ZIP containing one release file."""
    source_file = Path(source_file)
    archive_file = Path(archive_file)
    command = command = [executable,"-m","zipfile","-c",archive_file,source_file,]
    run(command, check=True, capture_output=True, text=True)
    return archive_file
