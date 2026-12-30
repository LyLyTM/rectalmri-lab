"""Kiểm chứng số học chính xác abstract arXiv:2612.46971 (rectal MRI).

Chỉ dùng số liệu trong abstract chính thức; mọi kịch bản mẫu số là
minh họa, không phải số liệu gốc. Thư viện chuẩn thuần.
"""
from fractions import Fraction
import math

NARRATIVES = 1_000
FIELDS = 25
CAT_NUM_FIELDS = 24          # categorical + numeric
FREE_TEXT_FIELDS = 1
AUDIT_REWRITTEN = 14         # major mismatches bị DeepSeek-R1 viết lại
HUMAN_REVIEWED_PAIRS = 20
CONFIGS = 6                  # 1 proprietary + 5 open-weight
OPEN_CONFIGS = 5
OPEN_WITHIN = 3              # Phi-4, BioMistral-7B-DARE, Llama-3.3-70B
WITHIN_GAP = Fraction(3, 100)        # within 0.03 F1 of proprietary
F1_LOW, F1_HIGH = Fraction(68, 100), Fraction(91, 100)
MAND_LOW, MAND_HIGH = Fraction(70, 100), Fraction(91, 100)
COS_LOW, COS_HIGH = Fraction(85, 100), Fraction(92, 100)


def total_cells():
    return NARRATIVES * FIELDS


def cat_num_cells():
    return NARRATIVES * CAT_NUM_FIELDS


def free_text_share():
    return Fraction(FREE_TEXT_FIELDS, FIELDS)


def audit_rewrite_share():
    """14/1.000 nếu audit phủ toàn bộ corpus; abstract không nói rõ
    mẫu số audit, và mismatch nhỏ (minor) không được đếm."""
    return Fraction(AUDIT_REWRITTEN, NARRATIVES)


def human_review_share():
    return Fraction(HUMAN_REVIEWED_PAIRS, NARRATIVES)


def zero_error_upper_bound(n, alpha=0.05):
    """Cận trên một phía cho tỉ lệ lỗi thật nếu n mẫu kiểm tra 0 lỗi.

    Rà soát người chỉ 20 cặp: ngay cả 20/20 sạch vẫn tương thích với
    tỉ lệ lỗi thật tới ~13,91%.
    """
    return 1 - alpha ** (1 / n)


def f1_range_width():
    return F1_HIGH - F1_LOW


def f1_range_ratio():
    return F1_HIGH / F1_LOW


def mandatory_range_width():
    return MAND_HIGH - MAND_LOW


def nonmandatory_mean(overall, mandatory, m):
    """Suy mean F1 phần không bắt buộc nếu mandatory có m trường.

    Cỡ tập mandatory không in trong abstract; và đầu dải overall/mandatory
    có thuộc cùng một model hay không cũng không in.
    """
    return (CAT_NUM_FIELDS * overall - m * mandatory) / (CAT_NUM_FIELDS - m)


def cosine_dissimilarity_reduction():
    """Khung (1 - cosine): 0,15 -> 0,08 là giảm 46,67%."""
    return ((1 - COS_LOW) - (1 - COS_HIGH)) / (1 - COS_LOW)


def within_gap_relative(baseline):
    return WITHIN_GAP / baseline


def within_gap_error_ratio(baseline):
    """Khung sai số (1 - F1): model kém baseline đúng 0,03 có sai số
    gấp bao nhiêu lần baseline."""
    return (1 - (baseline - WITHIN_GAP)) / (1 - baseline)


def open_within_share():
    return Fraction(OPEN_WITHIN, OPEN_CONFIGS)


def max_field_extractions():
    """6 cấu hình x 1.000 narrative x 24 trường (nếu chấm đủ)."""
    return CONFIGS * NARRATIVES * CAT_NUM_FIELDS
