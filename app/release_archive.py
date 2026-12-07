"""Package an application release into a ZIP archive."""

from pathlib import Path
from zipfile import ZipFile


def create_release_archive(source_file: str | Path, archive_file: str | Path) -> Path:
    """Create a ZIP containing one release file."""
    source_file = Path(source_file)
    archive_file = Path(archive_file)
    with ZipFile(archive_file, "w") as archive:
        archive.write(source_file, arcname=source_file.name)
    return archive_file
