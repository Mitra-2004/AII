"""Black-box regression check for the existing vacuum agent practical."""
from pathlib import Path
import subprocess
import sys
import unittest


class VacuumAgentTests(unittest.TestCase):
    def test_default_environment(self):
        script = Path(__file__).resolve().parents[1] / 'p1.py'
        result = subprocess.run([sys.executable, str(script)], capture_output=True,
                                text=True, timeout=5, check=True)
        actions = [line.split(':', 1)[1].strip() for line in result.stdout.splitlines()
                   if line.startswith('action')]
        self.assertEqual(actions, ['SUCK', 'move to right', 'SUCK'])
        self.assertIn("current room status : {'A': 'clean', 'B': 'clean'}", result.stdout)
        self.assertIn('goal achieved', result.stdout)


if __name__ == '__main__':
    unittest.main()
