"""Basic unit tests for taskflow helpers.

Run with: python3 -m unittest test_taskflow.py
"""

import unittest

from taskflow import find_task, next_id


class NextIdTests(unittest.TestCase):
    def test_empty_list_starts_at_one(self):
        self.assertEqual(next_id([]), 1)

    def test_next_id_is_max_plus_one(self):
        tasks = [{"id": 1}, {"id": 3}, {"id": 2}]
        self.assertEqual(next_id(tasks), 4)


class FindTaskTests(unittest.TestCase):
    def setUp(self):
        self.tasks = [
            {"id": 1, "title": "Write docs", "done": False},
            {"id": 2, "title": "Ship release", "done": True},
        ]

    def test_finds_existing_task(self):
        self.assertEqual(find_task(self.tasks, 2)["title"], "Ship release")

    def test_missing_task_returns_none(self):
        self.assertIsNone(find_task(self.tasks, 99))


if __name__ == "__main__":
    unittest.main()
