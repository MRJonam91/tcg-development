import json
from pathlib import Path
import subprocess
import sys
import unittest


SKILLS = Path(__file__).resolve().parents[1] / 'skills'


def run_script(skill, script, *args):
    return subprocess.run(
        [sys.executable, str(SKILLS / skill / 'scripts' / script), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class DrawOddsTests(unittest.TestCase):
    def odds(self, *args):
        return run_script('tcg-development', 'draw_odds.py', *map(str, args))

    def report(self, *args):
        result = self.odds(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_exact_tail_probability(self):
        # Only one of six unordered pairs contains both target cards.
        self.assertEqual(self.report(4, 2, 2, '--minimum', 2)['exact_probability'], '1/6')
        self.assertEqual(self.report(4, 2, 2)['exact_probability'], '5/6')

    def test_realistic_opening_hand_uses_exact_sampling(self):
        report = self.report(60, 8, 7)
        self.assertAlmostEqual(report['probability'], 0.6535935710318189, places=12)

    def test_zero_draws_and_guaranteed_hits(self):
        self.assertEqual(self.report(60, 60, 0)['probability'], 0)
        self.assertEqual(self.report(60, 60, 7)['probability'], 1)
        self.assertEqual(self.report(60, 0, 0, '--minimum', 0)['probability'], 1)
        self.assertEqual(self.report(60, 8, 7, '--minimum', 8)['probability'], 0)

    def test_rejects_inconsistent_input(self):
        for args, diagnostic in [
            ((0, 0, 0), 'deck size'),
            ((60, 61, 7), 'target count'),
            ((60, -1, 7), 'target count'),
            ((60, 8, 61), 'draw count'),
            ((60, 8, 7, '--minimum', -1), 'minimum'),
        ]:
            with self.subTest(args=args):
                result = self.odds(*args)
                self.assertEqual(result.returncode, 2)
                self.assertIn(diagnostic, result.stderr)


if __name__ == '__main__':
    unittest.main()
