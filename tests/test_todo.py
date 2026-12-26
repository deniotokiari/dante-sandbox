import contextlib
import io
import json
import os
import tempfile
import unittest
from unittest import mock

import todo


class TodoTest(unittest.TestCase):
    def setUp(self):
        self.cwd = os.getcwd()
        self.tmp = tempfile.mkdtemp()
        os.chdir(self.tmp)

    def tearDown(self):
        os.chdir(self.cwd)

    def test_add_and_list(self):
        todo.add("buy milk")
        self.assertEqual(todo.render(todo.load()), "1. [ ] buy milk")

    def test_empty_list(self):
        self.assertEqual(todo.render([]), "no items yet")
        self.assertEqual(self.run_main("list"), (0, "no items yet\n", ""))

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = todo.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def write_items(self, items):
        with open("todo.json", "w") as f:
            json.dump(items, f)

    def test_export_two_items(self):
        self.write_items([{"text": "buy milk", "done": False}, {"text": "call mum", "done": True}])
        code, out, _ = self.run_main("export", "out.txt")
        self.assertEqual((code, out), (0, "exported 2 items to out.txt\n"))
        with open("out.txt") as f:
            self.assertEqual(f.read(), "[ ] buy milk\n[x] call mum\n")

    def test_export_normal_and_high_items_plain_text(self):
        self.write_items([
            {"text": "Buy milk", "done": False, "high": False},
            {"text": "Pay rent", "done": False, "high": True},
        ])
        code, out, _ = self.run_main("export", "out.txt")
        self.assertEqual((code, out), (0, "exported 2 items to out.txt\n"))
        with open("out.txt") as f:
            self.assertEqual(f.read(), "[ ] Buy milk\n[ ] Pay rent\n")

    def test_export_one_item_singular(self):
        self.write_items([{"text": "a", "done": False}])
        before = open("todo.json", "rb").read()
        code, out, _ = self.run_main("export", "out.txt")
        self.assertEqual((code, out), (0, "exported 1 item to out.txt\n"))
        self.assertEqual(open("todo.json", "rb").read(), before)

    def test_export_empty_and_missing_store(self):
        for setup in (lambda: self.write_items([]), lambda: None):
            if os.path.exists("out.txt"):
                os.remove("out.txt")
            setup()
            code, out, _ = self.run_main("export", "out.txt")
            self.assertEqual((code, out), (0, "exported 0 items to out.txt\n"))
            self.assertEqual(os.path.getsize("out.txt"), 0)
            if os.path.exists("todo.json"):
                os.remove("todo.json")

    def test_export_usage_errors(self):
        for argv in (("export",), ("export", "a.txt", "b.txt")):
            code, out, err = self.run_main(*argv)
            self.assertEqual((code, out), (2, ""))
            self.assertIn("export <file>", err)
        self.assertFalse(os.path.exists("a.txt"))
        self.assertFalse(os.path.exists("b.txt"))

    def test_export_existing_file_untouched(self):
        self.write_items([{"text": "a", "done": False}])
        with open("out.txt", "w") as f:
            f.write("keep me")
        code, out, err = self.run_main("export", "out.txt")
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertIn("out.txt", err)
        with open("out.txt") as f:
            self.assertEqual(f.read(), "keep me")

    def test_export_existing_directory_refused(self):
        os.mkdir("outdir")
        code, out, err = self.run_main("export", "outdir")
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertTrue(err.startswith("error:"))
        self.assertEqual(os.listdir("outdir"), [])

    def test_export_missing_parent_directory(self):
        code, out, err = self.run_main("export", "missing/out.txt")
        self.assertNotEqual(code, 0)
        self.assertEqual(out, "")
        self.assertTrue(err.startswith("error:"))
        self.assertNotIn("Traceback", err)
        self.assertFalse(os.path.exists("missing"))

    def test_export_opens_with_exclusive_mode(self):
        real_open = open
        modes = []

        def spy(path, mode="r", *args, **kwargs):
            if path == "out.txt":
                modes.append(mode)
            return real_open(path, mode, *args, **kwargs)

        with mock.patch("builtins.open", spy):
            self.run_main("export", "out.txt")
        self.assertEqual(modes, ["x"])

    def test_add_blank_text_rejected(self):
        for argv in (("add", "   "), ("add", ""), ("add", " ", "\t")):
            self.assertEqual(self.run_main(*argv), (2, "", "error: item text is empty\n"))
        self.assertFalse(os.path.exists("todo.json"))

    def test_add_trims_surrounding_whitespace(self):
        self.assertEqual(self.run_main("add", "  buy milk  "), (0, "added 1. buy milk\n", ""))
        self.assertEqual(todo.load()[0]["text"], "buy milk")

    def test_add_function_trims_text(self):
        self.assertEqual(todo.add("  buy milk  "), "added 1. buy milk")
        self.assertEqual(todo.load()[0]["text"], "buy milk")

    def test_add_keeps_inner_spaces(self):
        self.run_main("add", "x y")
        self.assertEqual(todo.load()[0]["text"], "x y")

    def test_add_high(self):
        self.assertEqual(self.run_main("add", "--high", "Pay", "rent"), (0, "added 1. Pay rent\n", ""))
        self.assertEqual(todo.load(), [{"text": "Pay rent", "done": False, "high": True}])

    def test_add_plain_stores_high_false(self):
        self.run_main("add", "Buy milk")
        self.assertEqual(todo.load(), [{"text": "Buy milk", "done": False, "high": False}])

    def test_add_high_without_text_rejected(self):
        self.write_items([])
        before = open("todo.json", "rb").read()
        for argv in (("add", "--high"), ("add", "--high", "   ")):
            self.assertEqual(self.run_main(*argv), (2, "", "error: item text is empty\n"))
        self.assertEqual(open("todo.json", "rb").read(), before)

    def test_add_high_only_first_argument(self):
        self.assertEqual(self.run_main("add", "Pay", "--high"), (0, "added 1. Pay --high\n", ""))
        self.assertEqual(todo.load(), [{"text": "Pay --high", "done": False, "high": False}])

    def test_list_high_mixed_and_done(self):
        self.write_items([
            {"text": "Pay rent", "done": False, "high": True},
            {"text": "Buy milk", "done": False, "high": False},
            {"text": "Call", "done": True, "high": True},
        ])
        self.assertEqual(
            self.run_main("list"),
            (0, "1. [ ] ! Pay rent\n2. [ ] Buy milk\n3. [x] ! Call\n", ""),
        )

    def test_list_legacy_item_and_add_high(self):
        self.write_items([{"text": "Old", "done": False}])
        self.assertEqual(self.run_main("list"), (0, "1. [ ] Old\n", ""))
        self.run_main("add", "--high", "New")
        self.assertEqual(self.run_main("list"), (0, "1. [ ] Old\n2. [ ] ! New\n", ""))

    def test_add_list_and_unknown_command(self):
        self.assertEqual(self.run_main("add", "x"), (0, "added 1. x\n", ""))
        self.assertEqual(self.run_main("list"), (0, "1. [ ] x\n", ""))
        code, out, err = self.run_main("bogus")
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("usage:"))


if __name__ == "__main__":
    unittest.main()
