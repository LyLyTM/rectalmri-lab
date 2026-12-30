import unittest
from fractions import Fraction

import rectalmri_lab as lab


class TestCensus(unittest.TestCase):
    def test_cells(self):
        self.assertEqual(lab.total_cells(), 25_000)
        self.assertEqual(lab.cat_num_cells(), 24_000)
        self.assertEqual(lab.free_text_share(), Fraction(1, 25))

    def test_audit_and_human_shares(self):
        self.assertEqual(lab.audit_rewrite_share(), Fraction(7, 500))
        self.assertEqual(lab.human_review_share(), Fraction(1, 50))

    def test_human_review_weak_bound(self):
        self.assertAlmostEqual(
            lab.zero_error_upper_bound(20) * 100, 13.91, places=2)
        # Kiểm tra toàn bộ 1.000 cặp sạch mới ép cận xuống dưới 0,3%
        self.assertLess(lab.zero_error_upper_bound(1000) * 100, 0.3)

    def test_f1_range(self):
        self.assertEqual(lab.f1_range_width(), Fraction(23, 100))
        self.assertEqual(lab.f1_range_ratio(), Fraction(91, 68))
        self.assertEqual(lab.mandatory_range_width(), Fraction(21, 100))
        self.assertEqual(lab.MAND_HIGH, lab.F1_HIGH)
        self.assertEqual(lab.MAND_LOW - lab.F1_LOW, Fraction(2, 100))

    def test_nonmandatory_scenarios(self):
        self.assertEqual(
            lab.nonmandatory_mean(lab.F1_LOW, lab.MAND_LOW, 12),
            Fraction(33, 50))
        self.assertEqual(
            lab.nonmandatory_mean(lab.F1_LOW, lab.MAND_LOW, 18),
            Fraction(31, 50))
        self.assertEqual(
            lab.nonmandatory_mean(lab.F1_HIGH, lab.MAND_HIGH, 12),
            Fraction(91, 100))

    def test_cosine_frame(self):
        self.assertEqual(lab.cosine_dissimilarity_reduction(),
                         Fraction(7, 15))

    def test_within_gap_frames(self):
        self.assertEqual(lab.within_gap_relative(lab.F1_HIGH),
                         Fraction(3, 91))
        self.assertEqual(lab.within_gap_error_ratio(lab.F1_HIGH),
                         Fraction(4, 3))
        self.assertEqual(lab.within_gap_error_ratio(lab.F1_LOW),
                         Fraction(35, 32))

    def test_open_within_share(self):
        self.assertEqual(lab.open_within_share(), Fraction(3, 5))

    def test_extractions(self):
        self.assertEqual(lab.max_field_extractions(), 144_000)

    def test_config_split(self):
        self.assertEqual(lab.CONFIGS - lab.OPEN_CONFIGS, 1)

    def test_field_split(self):
        self.assertEqual(
            lab.CAT_NUM_FIELDS + lab.FREE_TEXT_FIELDS, lab.FIELDS)


if __name__ == "__main__":
    unittest.main()
