"""Exercise the Flask upload contract without loading model weights."""
import io
import runpy
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock, patch


class UploadTests(unittest.TestCase):
    def setUp(self):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.score = Mock()
        source = Path(__file__).resolve().parents[1] / "app.py"
        with patch.dict(sys.modules, {"logo_similarity": Mock(compute_similarity=self.score)}):
            app = runpy.run_path(str(source))["app"]
        app.config.update(TESTING=True, UPLOAD_FOLDER=folder.name)
        self.client = app.test_client()

    def upload(self, **files):
        data = {key: (io.BytesIO(key.encode()), name) for key, name in files.items()}
        response = self.client.post("/upload", data=data)
        self.assertTrue(response.is_json)
        self.assertEqual(list(self.folder.iterdir()), [])
        return response.get_json()

    def test_rejects_invalid_inputs_before_scoring(self):
        for files in [
            {"logo1": "a.png"},
            {"logo1": "", "logo2": "b.jpg"},
            {"logo1": "a.png", "logo2": "b.txt"},
        ]:
            with self.subTest(files=files):
                result = self.upload(**files)
                self.assertEqual(result["status"], "error")
                self.score.assert_not_called()

    def test_duplicate_names_keep_both_inputs_distinct(self):
        expected = {"status": "success", "similarity_percentage": 82.5}

        def score(first, second):
            self.assertEqual(Path(first).read_bytes(), b"logo1")
            self.assertEqual(Path(second).read_bytes(), b"logo2")
            return expected

        self.score.side_effect = score
        self.assertEqual(self.upload(logo1="same.PNG", logo2="same.PNG"), expected)
        self.score.assert_called_once()

    def test_scoring_failure_removes_both_uploads(self):
        self.score.side_effect = RuntimeError("model unavailable")
        result = self.upload(logo1="a.jpg", logo2="b.webp")
        self.score.assert_called_once()
        self.assertEqual(result["status"], "error")
