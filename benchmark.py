"""In 6 bảng kiểm chứng abstract arXiv:2612.46971."""
from fractions import Fraction

import rectalmri_lab as lab


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Corpus ==")
print(f"{lab.NARRATIVES:,} narrative x {lab.FIELDS} trường = "
      f"{lab.total_cells():,} ô; categorical/numeric "
      f"{lab.cat_num_cells():,} ô, free-text {pct(lab.free_text_share())} số trường")
print("pool trước stratified sampling, strata, tỉ lệ missing/null/unit-conversion không in")

print("\n== 2. Audit + rà soát người ==")
print(f"audit viết lại {lab.AUDIT_REWRITTEN} major mismatch = "
      f"{pct(lab.audit_rewrite_share())} nếu audit phủ 1.000; minor không đếm")
print(f"rà soát người {lab.HUMAN_REVIEWED_PAIRS} cặp = "
      f"{pct(lab.human_review_share())} corpus; 20/20 sạch vẫn tương thích "
      f"lỗi thật tới {lab.zero_error_upper_bound(20) * 100:.2f}% (cận 95% một phía)")
print("template do 1 senior radiology resident rà soát")

print("\n== 3. Mean F1 24 trường ==")
print(f"dải {float(lab.F1_LOW)}-{float(lab.F1_HIGH)}: rộng "
      f"{float(lab.f1_range_width()):.2f}, tỉ lệ đầu dải "
      f"{float(lab.f1_range_ratio()):.4f}x; F1 từng model/trường, CI không in")
print(f"tối đa {lab.max_field_extractions():,} lượt trích trường "
      f"(6 cấu hình x 1.000 x 24)")

print("\n== 4. Mandatory subset: cỡ không in ==")
print(f"dải mandatory {float(lab.MAND_LOW)}-{float(lab.MAND_HIGH)}: rộng "
      f"{float(lab.mandatory_range_width()):.2f}, sàn cao hơn overall 0,02, trần bằng")
for m in (6, 12, 18):
    print(f"  nếu mandatory m={m} và ghép đầu dải cùng model: "
          f"non-mandatory model yếu nhất "
          f"{float(lab.nonmandatory_mean(lab.F1_LOW, lab.MAND_LOW, m)):.3f}, "
          f"mạnh nhất {float(lab.nonmandatory_mean(lab.F1_HIGH, lab.MAND_HIGH, m)):.3f}")
print("ghép đầu dải có cùng model hay không cũng không in")

print("\n== 5. 'Within 0.03 F1' của 3/5 open-weight ==")
print(f"{lab.OPEN_WITHIN}/{lab.OPEN_CONFIGS} = {pct(lab.open_within_share())} "
      f"open-weight sát baseline; 2 còn lại cách bao xa không in")
for base in (lab.F1_HIGH, lab.F1_LOW):
    print(f"  baseline {float(base)}: 0,03 = {pct(lab.within_gap_relative(base))} "
          f"tương đối, nhưng khung sai số (1-F1) gấp "
          f"{float(lab.within_gap_error_ratio(base)):.4f}x")
print("baseline proprietary có phải trần 0,91 hay không, và 'within' có gồm "
      "vượt baseline hay không: không in")

print("\n== 6. Free-text + tính vòng tròn tổng hợp ==")
print(f"cosine {float(lab.COS_LOW)}-{float(lab.COS_HIGH)}; khung (1-cosine) "
      f"0,15->0,08 giảm {pct(lab.cosine_dissimilarity_reduction())}")
print("narrative GPT-4.1 sinh, DeepSeek-R1 audit, nhãn rule-based; chấm trên "
      "bản pre-release, bản phát hành đã sửa ít nhất 14 narrative (1,40%)")
print("tác giả tự ghi: khớp nhãn tổng hợp không chứng minh đúng trên "
      "narrative lâm sàng thật, chờ validation thật")
