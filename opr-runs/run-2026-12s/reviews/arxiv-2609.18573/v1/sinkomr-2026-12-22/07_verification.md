# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source was found in error and none was unreachable.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). Records were looked up with `verify_citations.py`: six matched; the lookup for C-007 failed with HTTP 429, and its title and record were then confirmed on Crossref and OpenAlex. The script did not find C-005's title in the short reference text; the OpenAlex title agrees with it. C-002 was re-read in full text (soft X-ray range, LEED, In cap removal). The quotations for C-001, C-003, C-004, C-005, C-006 and C-007 were checked against the abstract or open full text. OpenAlex marks none of the records it returned as retracted.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-13 | 6 cycles ≈ 30 min | 30 min | (750−100) °C / 5 °C/min = 130 min over 26 cycles = 5.0 min per cycle; × 6 | yes |
| C-05, I-3 | 12–22 % substrate signal lost | 11.8–22.1 % | 1 − exp(−0.25/λ), λ = 2 and 1 nm (λ assumed, unverified) | yes |
| B-02 | Al/(Al+Ga) 0.27 and 0.60 | 0.274, 0.604 | 12.9/47.1; 38.0/62.9 | yes |
| B-02, Topic 3 (added) | N/(Al+Ga) 0.16 and 0.79 | 0.157, 0.792 | 9.9/62.9; 37.3/47.1 | yes |
| A-09 | about 1 part in 10⁴ | 0.7 × 10⁻⁴ | 0.74 µm / 10 mm | yes (order of magnitude) |
| A-03 | t ≈ 20 nm | 19.9 nm | 1.5406 Å / (0.00803 × 0.963) | yes |
| D-02 | 1.33 and 2.30 Å⁻¹ | 1.325, 2.296 | 4π/(3 × 3.16); 4π/(√3 × 3.16) | yes |
| B-11, B-16, I-2 | O ≈ 1, C ≈ 8 then ≈ 3 at.% | same within ±1 | re-read from Fig. 6 | yes |

## 3. Quotations

`build_claims.py --paper` matched 42 of 49 claim texts exactly and 2 (B-13, B-15) ignoring numbers and symbols. Five were not matched because of the two-column layout (A-09, B-08, B-12, C-02, D-03); all five, and the numbers in B-13 and B-15, were checked by eye against the paper and are verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was updated with the two changes below (A-12 severity, C-01 confidence).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-09 | No Al or Ga is seen through an air-exposed cap (Fig. 6) | yes | none | — |
| A-12 | It is offered only as a suggestion, and SEM and STEM show pits shallower than the cap | partly | severity lowered to Minor | Sec. 3, p. 6 ("we suggest") and Sec. 5: no thickness is stated in the conclusions or abstract, so every conclusion stands without the threshold |
| B-02 | Fig. 7, Fig. S4 and the dispersion in Fig. 8 show an intact surface | Fig. 8 was not addressed | answered with evidence | — |
| B-09 | The methods give exposures of hours to days, and the Fig. 6 film was air-exposed | yes | none; no dataset is tied to "several days" or compared with another exposure | — |
| B-16, F-01, F-03, I-2 | O is near its minimum when AlGaN appears; Fig. S2 shows a chamber source | yes | none | — |
| C-05 | Soft X-ray photoemission is still surface sensitive | yes | none | — |
| D-01, D-03 | Momentum-dependent weight is visible at two temperatures | yes | none | — |
| D-04 | Random alloys broaden bands (ref. 43) | yes | none | — |
| D-07 | The authors report the null result | yes | none | — |
| D-09 | Residual O comes from the chamber, not the cap | yes | none | — |
| F-02 | The introduction says only "show promise" | partly | none; Sec. 5 asserts "is generalizable" | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-12 rated Major although no conclusion rests on the threshold | Severity Major → Minor, with reason | group_A, synthesis | A-12 | no |
| 2 | C-01 called the GaN and AlN values "established" although refs 27–29 were not read | Marked as recollection; confidence Medium → Low | group_C, synthesis | C-01 | no |
| 3 | The low N content in Table S1 and the authors' ARPES reply were not addressed | Added | group_B, 05_methods, synthesis | B-02 | no |
| 4 | D-01 generalised from one source ("usually checked") | Reworded to what reference 25 did | group_D | D-01 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the cited sources. Recalled and unverified values remain marked in the text: the electron escape depth (C-05), XPS cross sections (B-01, D-08) and the GaN and AlN decomposition temperatures (C-01).
