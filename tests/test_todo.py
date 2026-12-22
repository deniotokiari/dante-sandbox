import contextlib
import io
import json
import os
import tempfile
import unittest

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
        self.assertEqual(todo.render([]), "no items")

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

    def test_add_list_and_unknown_command(self):
        self.assertEqual(self.run_main("add", "x"), (0, "added 1. x\n", ""))
        self.assertEqual(self.run_main("list"), (0, "1. [ ] x\n", ""))
        code, out, err = self.run_main("bogus")
        self.assertEqual((code, out), (2, ""))
        self.assertTrue(err.startswith("usage:"))


if __name__ == "__main__":
    unittest.main()
