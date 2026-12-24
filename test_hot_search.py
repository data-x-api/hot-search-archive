"""离线测试：python3 test_hot_search.py。用一小份假存档。"""
import csv
import io
import os
import sys
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import date
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hot_search as app

HEAD = "date,topic,best_rank,peak_heat,first_seen,last_seen,times_seen,readings\n"


def run(*argv):
    out, err = io.StringIO(), io.StringIO()
    with redirect_stdout(out), redirect_stderr(err):
        try:
            code = app.main(list(argv))
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue()


class Archive(unittest.TestCase):
    def setUp(self):
        self.folder = TemporaryDirectory()
        base = Path(self.folder.name)
        for board, month, rows in (
            ("weibo", "2026-11", "2026-11-30,考研倒计时,3,500,08:00,08:00,1,1\n"),
            ("weibo", "2026-12", '2026-12-01,"考研, 冲",1,900,00:05,12:05,3,6\n2026-12-01,=1+1,2,,00:05,00:05,1,6\n2026-12-02,别的,1,7,00:05,00:05,1,6\n'),
            ("zhihu", "2026-12", "2026-12-01,怎么复习考研？,4,100,00:05,00:05,1,6\n"),
        ):
            (base / board).mkdir(exist_ok=True)
            (base / board / f"{month}.csv").write_text(HEAD + rows, encoding="utf-8")
        patch.dict(os.environ, {"HOT_SEARCH_DATA": self.folder.name}).start()
        self.addCleanup(patch.stopall)
        self.addCleanup(self.folder.cleanup)

    def test_one_day(self):
        for name in ("微博", "weibo"):
            code, out, _ = run(name, "2026-12-01")
            self.assertEqual(code, 0)
            self.assertIn("最高第  1  考研, 冲  热度 900  00:05–12:05", out)
            self.assertNotIn("别的", out)

    def test_search_goes_over_months(self):
        code, out, _ = run("微博", "--search", "考研", "--to", "2026-12-02")
        self.assertEqual((code, out.count("考研")), (0, 2))
        code, out, _ = run("全部", "--search", "考研", "--to", "2026-12-02")
        self.assertEqual(out.count("考研"), 3)

    def test_csv_opens_as_text_in_excel(self):
        target = Path(self.folder.name) / "out.csv"
        self.assertEqual(run("微博", "--from", "2026-12-01", "--to", "2026-12-02", "--csv", str(target))[0], 0)
        rows = list(csv.DictReader(target.open(encoding="utf-8-sig")))
        self.assertEqual([row["topic"] for row in rows], ["考研, 冲", "'=1+1", "别的"])

    def test_what_is_refused(self):
        self.assertEqual(run("头条", "2026-12-01")[0], 2)
        self.assertEqual(run("微博", "12-01")[0], 2)
        self.assertEqual(run("微博", "2026-10-01")[0], 2)
        self.assertEqual(run("微博", "--from", "2026-12-02", "--to", "2026-12-01")[0], 2)
        code, _, err = run("快手", "2026-12-01")
        self.assertEqual(code, 1)
        self.assertIn("没有找到", err)

    def test_now_needs_a_key(self):
        with patch.dict(os.environ, {"DATAXAPI_API_KEY": ""}):
            self.assertIn("免费试用", str(run("微博", "now")[0]))

    def test_months(self):
        self.assertEqual(app.months(date(2026, 10, 31), date(2027, 1, 1)), ["2026-10", "2026-11", "2026-12", "2027-01"])


if __name__ == "__main__":
    unittest.main()
