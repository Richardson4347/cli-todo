import os
import tempfile
import unittest

import todo


class TodoTests(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.mkdtemp()
        self._orig_file = todo.TODO_FILE
        todo.TODO_FILE = os.path.join(self.tmpdir, "todos.json")

    def tearDown(self):
        todo.TODO_FILE = self._orig_file

    def test_add_and_list(self):
        todo.add("buy milk")
        items = todo.load()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["text"], "buy milk")
        self.assertFalse(items[0]["done"])

    def test_complete(self):
        todo.add("write report")
        todo.complete(0)
        items = todo.load()
        self.assertTrue(items[0]["done"])

    def test_delete(self):
        todo.add("a")
        todo.add("b")
        todo.delete(0)
        items = todo.load()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["text"], "b")

    def test_complete_out_of_range_does_not_raise(self):
        todo.add("a")
        todo.complete(5)  # should print a message, not raise

    def test_delete_out_of_range_does_not_raise(self):
        todo.add("a")
        todo.delete(5)  # should print a message, not raise


if __name__ == "__main__":
    unittest.main()
