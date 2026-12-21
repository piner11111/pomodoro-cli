import contextlib
import io
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pomodoro  # noqa: E402


class FormatSecondsTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(pomodoro.format_seconds(0), "00:00")
        self.assertEqual(pomodoro.format_seconds(59), "00:59")
        self.assertEqual(pomodoro.format_seconds(60), "01:00")
        self.assertEqual(pomodoro.format_seconds(1500), "25:00")

    def test_negative_is_clamped(self):
        self.assertEqual(pomodoro.format_seconds(-5), "00:00")


class HistoryTests(unittest.TestCase):
    def test_missing_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "history.json"
            self.assertEqual(pomodoro.load_history(path), [])

    def test_save_and_load(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "history.json"
            data = [
                {
                    "finished_at": "2026-01-01T08:00:00",
                    "work_minutes": 25,
                    "break_minutes": 5,
                    "rounds": 1,
                }
            ]
            pomodoro.save_history(data, path)
            self.assertTrue(path.exists())
            self.assertEqual(pomodoro.load_history(path), data)

    def test_corrupt_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "history.json"
            path.write_text("not json", encoding="utf-8")
            self.assertEqual(pomodoro.load_history(path), [])

    def test_non_list_file_returns_empty(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "history.json"
            path.write_text('{"a": 1}', encoding="utf-8")
            self.assertEqual(pomodoro.load_history(path), [])


class RecordTests(unittest.TestCase):
    def test_make_record(self):
        record = pomodoro.make_record(25, 5, 2, datetime(2026, 1, 2, 3, 4, 5))
        self.assertEqual(record["work_minutes"], 25)
        self.assertEqual(record["break_minutes"], 5)
        self.assertEqual(record["rounds"], 2)
        self.assertEqual(record["finished_at"], "2026-01-02T03:04:05")


class ParserTests(unittest.TestCase):
    def test_start_defaults(self):
        args = pomodoro.build_parser().parse_args(["start"])
        self.assertEqual(args.command, "start")
        self.assertEqual(args.work, 25)
        self.assertEqual(args.break_minutes, 5)
        self.assertEqual(args.rounds, 1)
        self.assertFalse(args.no_history)

    def test_history_defaults(self):
        args = pomodoro.build_parser().parse_args(["history"])
        self.assertEqual(args.command, "history")
        self.assertEqual(args.limit, 10)
        self.assertFalse(args.clear)

    def test_invalid_values_exit(self):
        parser = pomodoro.build_parser()
        for argv in (["start", "-w", "0"], ["start", "-r", "-1"], ["start", "-w", "abc"]):
            with self.subTest(argv=argv):
                with contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit):
                        parser.parse_args(argv)


class CountdownTests(unittest.TestCase):
    def test_countdown_calls_sleep_and_prints(self):
        outputs = []
        sleeps = []

        def out(text, **kwargs):
            outputs.append(text)

        pomodoro._countdown(2, out=out, sleep=sleeps.append)
        self.assertEqual(sleeps, [1, 1])
        self.assertTrue(any("00:02" in text for text in outputs))
        self.assertTrue(any("00:01" in text for text in outputs))


if __name__ == "__main__":
    unittest.main()
