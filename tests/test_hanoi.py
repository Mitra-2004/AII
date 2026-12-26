import contextlib
import io
import unittest

from p4 import hanoi


class HanoiTests(unittest.TestCase):
    def test_legal_optimal_moves(self):
        for n in range(7):
            with self.subTest(n=n):
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    hanoi(n, "A", "B", "C")
                pegs = {"A": list(range(n, 0, -1)), "B": [], "C": []}
                lines = output.getvalue().splitlines()
                self.assertEqual(len(lines), 2 ** n - 1)
                for line in lines:
                    _, _, disk, _, source, _, destination = line.split()
                    disk = int(disk)
                    self.assertNotEqual(source, destination)
                    self.assertEqual(pegs[source].pop(), disk)
                    self.assertTrue(not pegs[destination] or pegs[destination][-1] > disk)
                    pegs[destination].append(disk)
                self.assertEqual(pegs["C"], list(range(n, 0, -1)))

    def test_invalid_count(self):
        for n in (-1, 1.5, True):
            with self.assertRaises(ValueError):
                hanoi(n, "A", "B", "C")


if __name__ == "__main__":
    unittest.main()
