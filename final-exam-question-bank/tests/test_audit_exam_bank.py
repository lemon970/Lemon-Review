import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
import unittest.mock
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "audit_exam_bank.py"
SPEC = importlib.util.spec_from_file_location("audit_exam_bank", SCRIPT)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class AuditExamBankTests(unittest.TestCase):
    def test_reports_duplicate_ids_within_one_tex_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            tex = Path(temp_dir) / "main.tex"
            tex.write_text("ID: ZL-01\nID: ZL-01\nID: ZL-02", encoding="utf-8")

            result = AUDIT.count_tex(tex)

        self.assertEqual(result["duplicates"], {"ZL-01": [1, 2]})

    def test_strict_mode_returns_failure_for_duplicate_ids(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "main.tex").write_text("ID：ZL-01\nID：ZL-01", encoding="utf-8")
            original_argv = sys.argv
            sys.argv = [str(SCRIPT), str(root), "--strict"]
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    result = AUDIT.main()
            finally:
                sys.argv = original_argv

        self.assertEqual(result, 1)

    def test_default_mode_keeps_success_exit_code(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "main.tex").write_text("ID：ZL-01\nID：ZL-01", encoding="utf-8")
            original_argv = sys.argv
            sys.argv = [str(SCRIPT), str(root)]
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    result = AUDIT.main()
            finally:
                sys.argv = original_argv

        self.assertEqual(result, 0)

    def test_strict_mode_reports_missing_declarations_as_unavailable(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "main.tex").write_text(r"\\section{No IDs}", encoding="utf-8")
            original_argv = sys.argv
            sys.argv = [str(SCRIPT), str(root), "--strict"]
            try:
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    result = AUDIT.main()
            finally:
                sys.argv = original_argv

        self.assertEqual(result, 0)
        self.assertIn("duplicate check unavailable", output.getvalue())


    def test_references_and_separate_editions(self):
        with tempfile.TemporaryDirectory() as directory:
            for filename in ('questions.tex', 'answers.tex'):
                (Path(directory) / filename).write_text(
                    'ID：HB-8254-01\n答案：HB-8254-01', encoding='utf-8-sig')
            with unittest.mock.patch.object(sys, 'argv', [str(SCRIPT), directory, '--strict']):
                with contextlib.redirect_stdout(io.StringIO()) as report:
                    self.assertEqual(AUDIT.main(), 0)
            self.assertEqual(report.getvalue().count('declared=1'), 2)

    def test_hidden_metadata_and_item(self):
        with tempfile.TemporaryDirectory() as directory:
            tex = Path(directory) / 'main.tex'
            tex.write_text('% ID：IO-01\n见 IO-01\n\\item ID: IO-01', encoding='utf-8')
            self.assertEqual(AUDIT.count_tex(tex)['duplicates'], {'IO-01': [1, 3]})


if __name__ == "__main__":
    unittest.main()
