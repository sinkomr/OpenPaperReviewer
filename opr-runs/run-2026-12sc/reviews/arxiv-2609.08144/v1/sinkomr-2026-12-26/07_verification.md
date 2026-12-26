# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Ahn et al., Phys. Rev. Applied 17, L061005 (2022), arXiv:2103.14515v1 | full text | error | other | The vertical-cuts statement was given without saying it is a perfect-conductor simulation, and without the later attribution in C-001 that the measured cavity leaked at its seams. Both added; the argument (symmetry) does not rest on it. |
| C-009 | Chambers, Nature 165, 239 (1950) | metadata | could not open | | kept as unverified; no finding rests on it |

Valid: C-001, C-003, C-004, C-005, C-007, C-008 (full text, quotation found in the copy read), C-006 (abstract, checked through OpenAlex). Records of all 9 entries match (verify_citations.py). The DOI linked for ref. 43 was confirmed: the PDF links ...33913-0, which Crossref does not hold; ...33913-6 resolves.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, F-03 | Bayesian min 1.06, median 1.55; Frequentist 1.28, 1.74 | 1.07, 1.56–1.60; 1.28, 1.75 | own pixel reading of Fig. 4c, 84.4 px per unit; clear background between the lowest gray spike and the KSVZ dashed line | yes, within reading error |
| B-02 | rod offset about 16 mm in Fig. 1a | 16.3 mm | centres of rod hole and disc; disc 103 mm = 288 px | yes |
| C-03, B-03, calc_modes | 3.20–4.03 GHz; band at 4.3–6.5 mm; G about 280 Ω; C 0.52–0.58 | same | calc_modes.txt re-run; centred-rod value also from J0(ka)Y0(kR) = J0(kR)Y0(ka): 4.034 GHz | yes |
| B-01, I-3 | E_φ = 0 and K_φ = 0 for a z-uniform TM010 | same | E = E_z ẑ, H transverse, wall normal transverse, so n × H is along z, for any cross-section including seam slots; fails once z-invariance is broken (end gaps) | yes, with that condition |
| B-03, I-3 | Q_sum 3×10^4–8×10^4 at drawn offset; 2×10^5–1.2×10^6 in band | 3.1×10^4–8.3×10^4; 1.9×10^5–1.15×10^6 | 2 × 5×10^5 / N, times (16/d)^2 (assumed scaling) | yes |
| C-01 | copper Q0 (6–8)×10^4; ratio 2–4 | 5.7×10^4–8.1×10^4; 2.1–4.0 | 5 mΩ × (3.75/7)^0.59 = 3.46 mΩ; 280/3.46 mΩ; 390/55500 × (3.75/6.9)^0.59 = 4.9 mΩ | yes (about 2 against the 10^5 ceiling) |
| F-01 | radiometer 1.4–1.75 × KSVZ | 1.44–1.75 (nominal 1.57) | calc_sensitivity.txt re-run | yes |
| B-05 | 50–70 times below | 2.5–70 | 5×10^5/2×10^5; 1.4×10^7/2×10^5 | no, corrected |
| D-02 | median 0.39 K, never below 0.36 K | 0.39 K, minimum 0.37 K | own pixel reading of Fig. 3b | yes |
| E-06 | 3.1% | 3.09% | sqrt(2.2²+0.5²+5.4²+2²)/2 | yes |
| F-05 | 3.77 GHz = 15.59 µeV; bump 3.0 | 15.59; 2.99 | h × f; 1.74 × sqrt(1.15/0.39) | yes |

## 3. Quotations

All 40 claim texts were matched against the paper's plain text: 37 exact, 3 (B-02, D-03, E-06) as words only because of superscripts and symbols, 0 not found. All three belong to Minor findings; B-02 was also checked by eye. Source quotations were found in the copies read.

## 4. Consistency

build_claims.py reported no disagreement between blocks and claims.json before the changes; claims.json was rebuilt afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| F-03 | "KSVZ-level" is loose wording; p. 4 says peak sensitivity, g ≈ g_KSVZ, and the best bins are 1.07 | partly | answered; Major kept, because the abstract omits "peak", the caption says the benchmark is reached and the median is 1.55; confidence High to Medium | — |
| B-01 | The rod has end gaps (bottom pivot pin), so E_φ exists and COMSOL shows it; Fig. 1 is a simulation of the real effect | partly | answered in the block and I-3; verdict and severity kept, since geometry is not stated and size is not shown | — |
| B-03 | At the simulated offset the sum does give copper level | yes | none; it rests on B-02, and the offset is outside the band | — |
| B-05 | A closed shell cannot radiate; [19] shows that the backing raises Q | first yes, second no | [19] added; verdict kept (it concerns axial-field leakage, not rod-induced TEM) | — |
| B-06 | The cavity works despite damage | yes | none | — |
| B-07 | Q exceeds copper, so the design worked | yes | none | — |
| C-01 | p. 1 gives copper Q ≲ 10^5 | partly | added: that implies about 2, not 3–4; Major kept | — |
| C-03 | 3.21–4.05 GHz is the design range and the mode calculation reproduces it; the search needs only 3.70–3.83 GHz | yes | none; the title and p. 1 present tunability as achieved | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-002 statement on vertical cuts lacked its condition and the later contrary attribution | both stated | group_B, 06_synthesis, ref_18, citations.json | B-01 | no |
| 2 | "50–70 times below" compared with the best cavities only | 2.5–70 | group_B | B-05 | no |
| 3 | Support in [19] for the copper backing was not mentioned | added | group_B | B-05 | no |
| 4 | Reply from end gaps and from the paper's copper ceiling not stated | added | group_B, group_C, 06_synthesis | B-01, C-01 | no |
| 5 | F-03 confidence High on a judgement experts might weigh differently | Medium | group_F, 06_synthesis, claims.json | F-03 | confidence only |
| 6 | Calculation files held code but no output | re-run output appended | calc_modes_run.txt, calc_sensitivity.txt | — | no |

Final sweep: after corrections, a search of every phase file found the source marked as an error used only as now corrected.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 ([13], Chambers 1950), cited by the paper for the copper Q ceiling; C-09 rests also on C-001 and C-002. Published versions of arXiv-read sources were not opened.
