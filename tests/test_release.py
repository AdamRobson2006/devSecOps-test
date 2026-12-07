"""Functional tests for release preparation components."""

import os
from pathlib import Path
import string
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

from app.deployment_config import get_deployment_password
from app.release_archive import create_release_archive
from app.release_integrity import calculate_release_checksum


class ReleasePreparationTests(unittest.TestCase):
    def test_deployment_password_is_available(self):
        with patch.dict(os.environ, {"DEPLOY_PASSWORD": "ClassroomOnly!"}):
            result = get_deployment_password()
        self.assertIsInstance(result, str)
        self.assertTrue(result)

    def test_release_archive_contains_expected_file(self):
        with tempfile.TemporaryDirectory() as workdir:
            folder = Path(workdir)
            source = folder / "service_release.txt"
            source.write_text("service build v1", encoding="utf-8")
            archive = folder / "service_release.zip"
            result = create_release_archive(source, archive)
            self.assertEqual(result, archive)
            self.assertTrue(archive.exists())
            with ZipFile(archive) as zip_file:
                names = zip_file.namelist()
                self.assertTrue(any(n.endswith("service_release.txt") for n in names))

    def test_checksum_changes_when_the_file_changes(self):
        with tempfile.TemporaryDirectory() as workdir:
            archive = Path(workdir) / "package.zip"
            archive.write_bytes(b"release build one")
            first = calculate_release_checksum(archive)
            second = calculate_release_checksum(archive)
            self.assertEqual(first, second)
            self.assertTrue(first)
            self.assertTrue(all(c in string.hexdigits for c in first))
            archive.write_bytes(b"release build two")
            self.assertNotEqual(first, calculate_release_checksum(archive))


if __name__ == "__main__":
    unittest.main()
