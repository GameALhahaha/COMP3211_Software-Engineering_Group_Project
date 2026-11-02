import os
import sys
import io
import contextlib
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pim_manager import PimManager
from contact import Contact
from event import Event
from task import Task
from plainText import PlainText


class TestPimManager(unittest.TestCase):

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self._old_cwd = os.getcwd()
        os.chdir(self._tmp.name)
        self.pm = PimManager("test.pim")

    def tearDown(self):
        os.chdir(self._old_cwd)
        self._tmp.cleanup()

    def test_create_text(self):
        self.assertTrue(self.pm.create_text("note", "buy milk"))
        self.assertIn("note", self.pm.records)
        self.assertIsInstance(self.pm.records["note"], PlainText)
        self.assertEqual(self.pm.records["note"].getContent(), "buy milk")

    def test_create_task(self):
        self.assertTrue(self.pm.create_task("Homework", "12/10/2026", "math"))
        t = self.pm.records["Homework"]
        self.assertIsInstance(t, Task)
        self.assertEqual(t.getDeadline(), "12/10/2026")
        self.assertEqual(t.getDescription(), "math")

    def test_create_event(self):
        self.assertTrue(self.pm.create_event("Meeting", "20/10/2026", "10:00", "discuss"))
        e = self.pm.records["Meeting"]
        self.assertIsInstance(e, Event)
        self.assertEqual(e.getStarting_time(), "20/10/2026")
        self.assertEqual(e.getAlarm(), "10:00")

    def test_create_contact(self):
        self.assertTrue(self.pm.create_contact("Alice", "HK", "21102110"))
        c = self.pm.records["Alice"]
        self.assertIsInstance(c, Contact)
        self.assertEqual(c.getAddress(), "HK")
        self.assertEqual(c.getMobile_number(), "21102110")

    def test_duplicate_rejected(self):
        self.assertTrue(self.pm.create_text("note", "a"))
        self.assertFalse(self.pm.create_text("note", "b"))

    def test_update_task(self):
        self.pm.create_task("HW", "10/10/2026", "old")
        self.assertTrue(self.pm.update("HW", new_name="HW2",
                                       new_description="new",
                                       new_deadline="11/11/2026"))
        self.assertIn("HW2", self.pm.records)
        self.assertNotIn("HW", self.pm.records)
        self.assertEqual(self.pm.records["HW2"].getDescription(), "new")
        self.assertEqual(self.pm.records["HW2"].getDeadline(), "11/11/2026")

    def test_update_missing_target(self):
        self.assertFalse(self.pm.update("nope", new_name="x"))

    def test_update_contact(self):
        self.pm.create_contact("Alice", "HK", "1")
        self.assertTrue(self.pm.update("Alice", new_name="Alice2",
                                       new_address="KLN", new_mobile="2"))
        self.assertEqual(self.pm.records["Alice2"].getAddress(), "KLN")

    def test_delete(self):
        self.pm.create_text("note", "hi")
        self.assertTrue(self.pm.delete("note"))
        self.assertNotIn("note", self.pm.records)
        self.assertFalse(self.pm.delete("note"))

    def test_search_by_string(self):
        self.pm.create_task("Math HW", "10/10/2026", "solve equations")
        self.pm.create_task("Essay", "11/10/2026", "write words")
        names = [n for n, _ in self.pm.search("math")]
        self.assertEqual(names, ["Math HW"])

    def test_search_by_type(self):
        self.pm.create_task("T", "10/10/2026", "x")
        self.pm.create_contact("C", "a", "b")
        self.pm.create_event("E", "10/10/2026", "10:00", "y")
        self.pm.create_text("N", "z")
        self.assertEqual([n for n, _ in self.pm.search("type=task")], ["T"])
        self.assertEqual([n for n, _ in self.pm.search("type=contact")], ["C"])
        self.assertEqual([n for n, _ in self.pm.search("type=event")], ["E"])
        self.assertEqual([n for n, _ in self.pm.search("type=text")], ["N"])

    def test_search_date_comparison(self):
        self.pm.create_task("T1", "10/10/2026", "early")
        self.pm.create_task("T2", "20/12/2026", "later")
        names = [n for n, _ in self.pm.search("deadline<01/01/2027")]
        self.assertEqual(sorted(names), ["T1", "T2"])
        names2 = [n for n, _ in self.pm.search("deadline>01/11/2026")]
        self.assertEqual(names2, ["T2"])

    def test_search_alarm_comparison(self):
        self.pm.create_event("E1", "10/10/2026", "09:00", "early")
        self.pm.create_event("E2", "10/10/2026", "11:00", "late")
        names = [n for n, _ in self.pm.search("alarm>10:00")]
        self.assertEqual(names, ["E2"])

    def test_search_and(self):
        self.pm.create_task("Math HW", "10/10/2026", "solve")
        self.pm.create_task("Math Test", "20/12/2027", "review")
        self.pm.create_task("Essay", "11/10/2026", "write")
        names = [n for n, _ in self.pm.search("Math && deadline<01/01/2027")]
        self.assertEqual(names, ["Math HW"])

    def test_search_or(self):
        self.pm.create_task("Math HW", "10/10/2026", "solve")
        self.pm.create_task("Essay", "11/10/2026", "write")
        names = [n for n, _ in self.pm.search("Math || Essay")]
        self.assertEqual(sorted(names), ["Essay", "Math HW"])

    def test_search_not(self):
        self.pm.create_task("Math HW", "10/10/2026", "solve")
        self.pm.create_task("Essay", "11/10/2026", "write")
        names = [n for n, _ in self.pm.search("!Math")]
        self.assertEqual(names, ["Essay"])

    def test_print_all(self):
        self.pm.create_text("note", "hi")
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.pm.print_all()
        self.assertIn("note", buf.getvalue())

    def test_print_target_missing(self):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.pm.print_target("nope")
        self.assertIn("no such record", buf.getvalue())

    def test_save_and_load_roundtrip(self):
        self.pm.create_contact("Alice", "HK", "123")
        self.pm.create_task("HW", "12/10/2026", "math")
        self.pm.create_event("Meeting", "20/10/2026", "10:00", "discuss")
        self.pm.create_text("note", "hello")
        self.pm.save()

        pm2 = PimManager("test.pim")
        self.assertIsInstance(pm2.records["Alice"], Contact)
        self.assertIsInstance(pm2.records["HW"], Task)
        self.assertIsInstance(pm2.records["Meeting"], Event)
        self.assertIsInstance(pm2.records["note"], PlainText)
        self.assertEqual(pm2.records["HW"].getDeadline(), "12/10/2026")
        self.assertEqual(pm2.records["Meeting"].getAlarm(), "10:00")

    def test_load_nonexistent_file_starts_empty(self):
        pm = PimManager("does_not_exist.pim")
        self.assertEqual(pm.records, {})

    def test_load_nonexistent_file_preserves_current_state(self):
        self.pm.create_text("note", "keep")
        self.pm.save()
        self.assertFalse(self.pm.load("does_not_exist.pim"))
        self.assertEqual(self.pm.current_file, "test.pim")
        self.assertIn("note", self.pm.records)

    def test_save_as_refuses_existing_file(self):
        self.pm.create_text("note", "keep")
        self.pm.save()
        with open("existing.pim", "w", encoding="utf-8") as f:
            f.write("original")
        self.assertIsNone(self.pm.save_as("existing.pim"))
        self.assertEqual(self.pm.current_file, "test.pim")
        with open("existing.pim", encoding="utf-8") as f:
            self.assertEqual(f.read(), "original")

    def test_save_as_allows_current_file(self):
        self.pm.create_text("note", "keep")
        self.pm.save()
        self.assertEqual(self.pm.save_as("test.pim"), "test.pim")
        reloaded = PimManager("test.pim")
        self.assertEqual(reloaded.records["note"].getContent(), "keep")

    def test_empty_fields_round_trip(self):
        self.pm.create_text("note", "")
        self.pm.save()
        reloaded = PimManager("test.pim")
        self.assertIn("note", reloaded.records)
        self.assertEqual(reloaded.records["note"].getContent(), "")

    def test_multiline_fields_round_trip(self):
        content = "line 1\nline 2"
        self.pm.create_text("note", content)
        self.pm.save()
        loaded = PimManager("test.pim")
        self.assertEqual(loaded.records["note"].getContent(), content)

    def test_multi_file_separation(self):
        self.pm.create_text("noteA", "hello")
        self.pm.save_as("work.pim")
        self.pm.new_file("personal.pim")
        self.pm.create_contact("Bob", "KLN", "999")
        self.pm.save()

        work = PimManager("work.pim")
        self.assertIn("noteA", work.records)
        self.assertNotIn("Bob", work.records)

        personal = PimManager("personal.pim")
        self.assertIn("Bob", personal.records)
        self.assertNotIn("noteA", personal.records)

    def test_use_switches_current_file(self):
        self.pm.new_file("a.pim")
        self.pm.create_text("x", "1")
        self.pm.save()
        self.pm.new_file("b.pim")
        self.pm.create_text("y", "2")
        self.pm.save()
        self.pm.load("a.pim")
        self.assertEqual(self.pm.current_file, "a.pim")
        self.assertIn("x", self.pm.records)
        self.assertNotIn("y", self.pm.records)

    def test_new_file_refuses_overwrite(self):
        self.pm.new_file("a.pim")
        result = self.pm.new_file("a.pim")
        self.assertIsNone(result)

    def test_list_files(self):
        self.pm.new_file("a.pim")
        self.pm.new_file("b.pim")
        files = self.pm.list_files()
        self.assertIn("a.pim", files)
        self.assertIn("b.pim", files)

    def test_parses_original_format(self):
        with open("sample.pim", "w", encoding="utf-8") as f:
            f.write("Event:\n"
                    "event name: Meeting\n"
                    "starting time: 20/10/2026\n"
                    "alarm: 10:00\n"
                    "description: Discuss project\n"
                    "\n"
                    "Task:\n"
                    "task name: Homework\n"
                    "deadline: 12/10/2026\n"
                    "description: Finish math assignment\n"
                    "\n"
                    "Text:\n"
                    "text name: text1\n"
                    "content: this is text 1\n")
        pm = PimManager("sample.pim")
        self.assertIsInstance(pm.records["Meeting"], Event)
        self.assertIsInstance(pm.records["Homework"], Task)
        self.assertIsInstance(pm.records["text1"], PlainText)
        self.assertEqual(pm.records["Meeting"].getStarting_time(), "20/10/2026")


if __name__ == "__main__":
    unittest.main(verbosity=2)
