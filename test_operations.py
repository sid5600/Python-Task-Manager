
import unittest
from task_manager.operations import (
    add_task,
    complete_task,
    delete_task
)


class TestTaskManager(unittest.TestCase):

    def setUp(self):
        self.tasks = []

    def test_add_task(self):
        result = add_task(self.tasks, "Learn Python")
        self.assertTrue(result)
        self.assertEqual(len(self.tasks), 1)

    def test_add_empty_task(self):
        result = add_task(self.tasks, "   ")
        self.assertFalse(result)
        self.assertEqual(len(self.tasks), 0)

    def test_complete_task(self):
        add_task(self.tasks, "Learn Python")
        result = complete_task(self.tasks, 1)
        self.assertTrue(result)
        self.assertTrue(self.tasks[0]["completed"])

    def test_delete_task(self):
        add_task(self.tasks, "Learn Python")
        result = delete_task(self.tasks, 1)
        self.assertTrue(result)
        self.assertEqual(len(self.tasks), 0)


if __name__ == "__main__":
    unittest.main()

