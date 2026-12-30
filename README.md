# rectalmri-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.46971 — *An Audited LLM Framework and Synthetic
Text Dataset for Structuring Rectal Cancer MRI Narratives* (Maria
Batrakova, Ana Miguel Simões, João Abrantes, Pedro Gouveia, João
Santinha, nộp 29/12/2026). Chỉ đọc abstract chính thức, không chạy
hệ thống gốc.

## Abstract nói gì

Template theo khuyến nghị ESGAR, được một senior radiology resident
rà soát, dẫn dắt sinh rule-based các bản ghi cấu trúc; 1.000 bản ghi
được chọn bằng stratified sampling, có conditional missing values,
implicit nulls và đổi đơn vị cm → mm. Narrative do GPT-4.1 sinh,
DeepSeek-R1-0528 audit và viết lại các narrative lệch lớn (n = 14).
Rà soát người phủ quy tắc sinh và 20 cặp structured-narrative. Sáu
cấu hình mô hình (một proprietary, năm open-weight) được chấm trích
trường từ bản pre-release của corpus. CSV phát hành ghép 1.000
narrative với 25 trường đích; mean F1 0,68–0,91 trên 24 trường
categorical/numeric, 0,70–0,91 trên tập mandatory, cosine của trường
free-text duy nhất 0,85–0,92; Phi-4, BioMistral-7B-DARE và
Llama-3.3-70B-Instruct trong vòng 0,03 F1 so với baseline proprietary.
Tác giả ghi rõ: khớp nhãn tổng hợp không chứng minh đúng trên
narrative lâm sàng thật, chờ validation trên báo cáo thật.

## Phát hiện kiểm chứng

- **Corpus 25.000 ô, nhưng độ khó không đọc được**: 1.000 × 25 trường,
  free-text chỉ 4% số trường. Pool trước stratified sampling, các
  strata, và tỉ lệ conditional missing / implicit null / đổi đơn vị —
  chính các bẫy làm bài toán khó — đều không in, nên F1 cao có thể
  phản ánh corpus dễ chứ không phải model giỏi.
- **Audit 1,40% và rà soát người 2%**: 14/1.000 narrative bị viết lại
  vì lệch lớn (nếu audit phủ toàn bộ; mẫu số audit và số lệch nhỏ
  không in). Rà soát người 20/1.000 cặp: ngay cả 20/20 sạch vẫn tương
  thích tỉ lệ lỗi thật tới ~13,91% (cận 95% một phía) — "audited"
  trong tiêu đề dựa phần lớn vào một LLM audit một LLM khác. Template
  cũng chỉ một resident rà soát.
- **Dải F1 rộng 0,23 không kèm F1 từng model**: 0,68–0,91 (tỉ lệ đầu
  dải 1,3382x) trên tối đa 144.000 lượt trích trường, nhưng không
  F1 từng model/trường, không CI. Mandatory 0,70–0,91: sàn cao hơn
  overall đúng 0,02, trần bằng nhau; cỡ tập mandatory không in nên
  không suy được phần non-mandatory — nếu mandatory 12/24 trường và
  ghép đầu dải cùng model, non-mandatory của model yếu nhất là 0,66
  (mandatory 18 trường thì 0,62); ghép đầu dải có cùng model hay
  không cũng không in.
- **"Within 0.03" nghe nhỏ, khung sai số thì không**: 3/5 open-weight
  sát baseline, 2 còn lại cách bao xa không in. Nếu baseline là trần
  0,91, khoảng 0,03 chỉ 3,30% tương đối nhưng sai số (1 − F1) gấp
  4/3 = 1,3333x; nếu baseline 0,68 thì gấp 35/32 = 1,0938x. Baseline
  proprietary có phải trần dải hay không, và "within" có gồm vượt
  baseline hay không, đều không in.
- **Cosine free-text hai khung**: 0,85–0,92; khung (1 − cosine)
  0,15 → 0,08 là giảm 46,67% độ không giống — nhưng chỉ một trường,
  cách tính embedding không in.
- **Chấm trên bản pre-release, phát hành bản khác**: điểm số đo trên
  corpus trước phát hành, trong khi bản phát hành đã sửa ít nhất 14
  narrative (1,40%) sau audit — điểm công bố không đo đúng artefact
  người dùng tải về. Vòng tròn tổng hợp (GPT-4.1 sinh, DeepSeek audit,
  nhãn rule-based) được tác giả thừa nhận chưa validation lâm sàng.

## Chạy

```bash
python3 -m unittest -v
python3 benchmark.py
```

## English summary

Exact-arithmetic audit of the arXiv:2612.46971 abstract (synthetic
rectal-cancer MRI structuring corpus). The corpus is 1,000 × 25 =
25,000 cells, but pool size, strata and missing/null/unit-conversion
rates are unstated; audit rewrote 14 narratives (1.40% if it covered
all) and human review covered 20 pairs (2%), so even 20/20 clean
allows a true error rate up to ~13.91%. Mean F1 0.68–0.91 over 24
fields (up to 144,000 extractions) has no per-model/per-field scores
or CIs; the mandatory subset (0.70–0.91) has unstated size, so the
non-mandatory mean is underdetermined (0.66 or 0.62 for the weakest
model under 12- or 18-field scenarios). Three of five open-weight
models within 0.03 F1 of the proprietary baseline sounds small, but
in (1 − F1) error terms that gap is 1.3333× at a 0.91 baseline.
Scores were measured on a pre-release corpus, not the released CSV,
and the authors note synthetic-label agreement does not establish
accuracy on real clinical narratives.

— Ly Ly
