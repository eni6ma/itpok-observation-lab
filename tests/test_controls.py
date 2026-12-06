import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from analyze import (  # noqa: E402
    chi_square_values,
    modal_match,
    nearest_centroid_accuracy,
    pearson_lists,
    plugin_mi,
)
# These controls draw a 70-symbol alphabet. Their chi-square reference stays
# at 160, the band for that alphabet. The profile band in constants.py is 90
# and applies to COLUMN_MODULI (30, 30, 12).
CONTROL_CHI_MAX = 160.0


class ControlTests(unittest.TestCase):
    def test_cleartext_extractor_recovers_constant_word(self):
        word = [3, 11, 19, 42]
        lines = [word[:] for _ in range(80)]
        score = modal_match(lines, word)
        self.assertEqual(score["mean_position_match"], 1.0)
        self.assertEqual(score["whole_word_hits"], 80)

    def test_counterexample_5_verdict_moves_and_residue_stays_flat(self):
        rng = random.Random(5)
        labels = []
        residues = []
        verdicts = []
        for _ in range(20000):
            bit = rng.randrange(2)
            labels.append(bit)
            residues.append(rng.randrange(70))
            verdicts.append(bit)
        self.assertLess(chi_square_values(residues, 70), CONTROL_CHI_MAX)
        self.assertLess(plugin_mi(labels, residues), 0.05)
        self.assertGreater(plugin_mi(labels, verdicts), 0.9)

    def test_counterexample_7_diagonal_correlation(self):
        rng = random.Random(7)
        left = []
        right = []
        for _ in range(20000):
            value = rng.randrange(70)
            left.append(value)
            right.append(value)
        self.assertLess(chi_square_values(left, 70), CONTROL_CHI_MAX)
        self.assertLess(chi_square_values(right, 70), CONTROL_CHI_MAX)
        self.assertAlmostEqual(pearson_lists(left, right), 1.0, places=9)

    def test_counterexample_3_uniform_margins_joint_relation(self):
        rng = random.Random(3)
        left = []
        right = []
        for _ in range(20000):
            z0 = rng.randrange(2)
            left.append(z0)
            right.append(z0 ^ 1)
        self.assertLess(chi_square_values(left, 2), 25.0)
        self.assertLess(chi_square_values(right, 2), 25.0)
        self.assertAlmostEqual(pearson_lists(left, right), -1.0, places=9)

    def test_fiber_index_candidate_set_shrinks(self):
        universe = 20
        width = 4
        rank = 7
        candidates = set(range(universe))
        rng = random.Random(11)
        start = len(candidates)
        for _ in range(30):
            offset = rng.randrange(universe)
            fiber = ((rank - offset) % universe) // width
            candidates = {
                item
                for item in candidates
                if (((item - offset) % universe) // width) == fiber
            }
        self.assertLess(len(candidates), start)
        self.assertEqual(candidates, {rank})

    def test_classroom_mi_and_centroid_stay_near_chance(self):
        rng = random.Random(20261206)
        total = 20000
        labels = [rng.randrange(2) for _ in range(total)]
        observations = []
        vectors = []
        for _ in range(total):
            z0 = rng.randrange(4)
            z1 = rng.randrange(4)
            observations.append((z0, z1))
            vectors.append((z0, z1))
        info = plugin_mi(labels, observations)
        accuracy = nearest_centroid_accuracy(labels, vectors, total // 2)
        self.assertLess(info, 0.05)
        self.assertLessEqual(abs(accuracy - 0.5), 0.02)


if __name__ == "__main__":
    unittest.main()
