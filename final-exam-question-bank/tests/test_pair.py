import re
import runpy
import tempfile
import unittest
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
check = runpy.run_path(str(BASE / 'scripts/check_pair.py'))['check']


class PairTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        example = (BASE / 'references/example.md').read_text(encoding='utf-8')
        for name, text in re.findall(r'### (\w+\.csv)\n\n```csv\n(.*?)```', example, re.S):
            (self.root / name).write_text(text, encoding='utf-8-sig')

    def test_documented_example(self):
        self.assertEqual(check(self.root), [])

    def test_gaps(self):
        (self.root / 'questions.csv').write_text('题号,考点,类型,来源\nAB-02,K3,自编,例1\n', encoding='utf-8')
        issues = check(self.root)
        self.assertCountEqual(issues, ['K1 重点未配练习', 'AB-02 未知考点 K3',
                                      'AB-02 缺答案', 'GR-01 答案没有对应题目'])

    def test_pending_duplicate(self):
        (self.root / 'answers.csv').write_text('题号,状态\nGR-01,待核\nGR-01,已核\n', encoding='utf-8')
        self.assertEqual(len(check(self.root)), 2)

    def test_missing_section(self):
        (self.root / 'topics.csv').write_text('考点,优先级,来源,讲义位置\nK1,高,例1,\nK2,低,例2,§2\n', encoding='utf-8')
        self.assertIn('topics.csv:2 缺少讲义位置', check(self.root))

    def test_wrong_header(self):
        (self.root / 'answers.csv').write_text('编号,答案\n', encoding='utf-8')
        with self.assertRaises(ValueError):
            check(self.root)

    def test_short_row_is_reported_without_crashing(self):
        (self.root / 'topics.csv').write_text(
            '考点,优先级,来源,讲义位置\nK1,高,示例课件\nK2,低,示例课件,§2\n',
            encoding='utf-8')
        issues = check(self.root)
        self.assertIn('topics.csv:2 缺少讲义位置', issues)

    def test_extra_csv_cell_is_reported_without_crashing(self):
        (self.root / 'topics.csv').write_text(
            '考点,优先级,来源,讲义位置\nK1,高,示例课件,§2,意外值\nK2,低,示例课件,§2\n',
            encoding='utf-8')
        issues = check(self.root)
        self.assertIn('topics.csv:2 多余字段，请检查逗号', issues)
