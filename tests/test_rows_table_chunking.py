import sqlite3
import unittest
from echolot.analyze import _rows_table


class _FakeTP:
    def __init__(self):
        self.con = sqlite3.connect(":memory:")

    def query(self, sql: str):
        return self.con.execute(sql).fetchall()


class TestRowsTableChunking(unittest.TestCase):
    def test_rows_table_handles_more_than_500_rows(self):
        tp = _FakeTP()
        rows = [
            {"location": f"Compose:recompose_{i}", "detail": f"d{i}", "state": "Running", "thread": "main"}
            for i in range(550)
        ]
        _rows_table(tp, rows, identity=("location", "detail", "state", "thread"))
        cnt = tp.query("SELECT COUNT(*) FROM _rows")[0][0]
        self.assertEqual(cnt, 550)
        sample = tp.query("SELECT location, detail, state, thread FROM _rows WHERE location = 'Compose:recompose_549'")
        self.assertEqual(sample, [("Compose:recompose_549", "d549", "Running", "main")])


if __name__ == "__main__":
    unittest.main()
