# Verification log

Done in a fresh context: yes (a separate agent that had the phase files and not the reasoning behind them)
Web access: yes

## 1. Sources

No citation was found to be in error and none had to be dropped.

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). Records: `verify_citations.py` reports 6 of 6 matching. Each open copy was searched in its extracted text in this phase and the supporting passage confirmed. Only relevant passages were read, not every page; published versions were not opened. C-006 had access `abstract` in the synthesis; its abstract, introduction and passages on the exchange Hamiltonian and frequency matching (arXiv:2307.06761v3) were read, and it is now `full_text`. C-002 was read as the earlier v1 preprint; its longest lifetime there, 1.102 ms, agrees with the "about 1 ms" used under C-04.

The paper's own 44 references were checked for record and notices in Phase 1 (44 matches); that was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| I-1, Fig. 3a at 75 MHz, log10(TX/ms) | 2.5, 3.2, 4.2, 4.7 | 2.4, 3.1, 4.0, 4.5 | independent digitization of a 350 dpi render against the colour bar | yes, within the stated 0.2 decade |
| I-1, C-02, no local maximum on ω01 = δb | columns 59–115 MHz | rising or level through each marker | same digitization | yes, within accuracy |
| I-1, C-02, "no resonance feature" in the map | none | broad plateau and fall-off above the ω01 = δp line | at 31 MHz: 4.8, 2.5, 1.0 at εsq 0.45, 0.62, 0.80 | no; corrected (row 1 of section 6) |
| I-1, thermal-activation factor | about 2.0 per photon | 2.04 | barrier 2Δε2/K at Δ = 6ε2 = 0.75Kα⁴; spacing 2Kα²; 0.375 rungs per photon; 0.15^−0.375 | yes; it is a slope estimate only |
| I-1, Δ/K along Fig. 4a | ≈ 1.5 n̄ | 1.5 n̄ | Δ = 3L/10, n̄ ≈ L/5K (S7 B) | yes |
| I-1, 30-fold against about 19 | 30, 19 | 29.7, 18.8 | 15.4/0.519; 1.82^4.9 | yes |
| C-06, factor per photon | 1.82 | 1.824 ± ln-slope 0.030 | refit of the digitized points | yes |
| C-03 | 435 ± 55 s | 435 s, 13 % | 54000 s / (2×62); 1/√62 | yes |
| C-04 | more than 10⁵ | 1.24×10⁵ | 448 / 0.0036 | yes |
| D-02 | rate/n̄ 0.19–0.42 µs⁻¹; χ² 34/8, 18/7 | 0.189–0.415; 33.7, 18.0 | weighted fits of 1/TZ from the digitized Fig. 4b | yes |
| D-03 | 252 ns; T1 ≥ 10.6 µs | 251.5 ns; 10.6 µs | 8200/32.6; 0.324×32.6 | yes |

## 3. Quotations

`build_claims.py --paper` matched 30 of 32 claim texts exactly. B-03 and D-08 were not matched because of a superscript and a line and column break; both were checked by hand in the extracted text and are verbatim. The p.5 sentence on the broad region, now cited under I-1, was checked in the text and on the page image.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json`. Counts: 24 Supported, 7 Partially Supported, 1 Unsupported; 2 Major, 6 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-01 (I-1) | Cooling of the first excited manifold is measured (Fig. 2d); all scaling points sit on resonances; on the filter side TX falls sharply above the resonance although n̄ rises (Fig. 3a), which detuning and photon number alone do not give | partly: the fall-off was missing | answered with evidence: the fall-off is now stated; it is not a controlled comparison and is also what harmful high-drive resonances would give. Verdict Partially Supported and severity Major kept: the headline attribution stands only in a narrower form | — |
| C-02 (I-1) | The paper says the region is broad and extends beyond the readout resonance, and assigns part of it to the filter resonance (p.5) | partly | answered with evidence and wording corrected. Severity Major kept: p.1–2 and the Fig. 3 reading still tie the enhancement to the resonances, which the conclusion C-01 rests on, so the statement is not a limitation the paper carries through | — |

Severity re-rated on the rubric's tests: Major for both (a headline claim must be narrowed or given evidence it lacks, and survives). No change.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the lifetime map shows no feature on the cooling resonances; on the filter side there is a broad plateau that falls off at higher drive | Narrowed to "no peak on the readout-resonance line"; fall-off described and weighed in I-1 | 03_scrutiny/group_C.md, 05_methods.md, 06_synthesis.md, claims.json | C-01, C-02 | no |
| 2 | The thermal-activation estimate was not said to miss the high-drive fall-off; "Nothing in the paper excludes this alternative" was too broad | Limit stated; sentence restricted to the Fig. 4a points | 03_scrutiny/group_C.md, 06_synthesis.md | C-01 | no |
| 3 | D-03 summary said "order-of-magnitude" where its own numbers give a factor of about 1.7; the paper's lower-limit remark on the Eq. (5) line was not addressed | Summary corrected; remark addressed | 03_scrutiny/group_D.md, claims.json | D-03 | no |
| 4 | Figure crop cut off the x-axis label and the colour bar | Re-cropped from a 350 dpi render with axis label, colour bar and legend | figures/fig3a_crop.png | C-02 | no |
| 5 | C-006 access recorded as abstract | Passages read; now full_text | citations.json, 06_synthesis.md | A-01 | no |
| 6 | Citation verification line said partial | Set to all | 06_synthesis.md, run.json | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Limits: published versions were not opened and only relevant passages of the preprints were read; Figs. 3a and 4 values are digitized; the search for longer earlier Kerr-cat lifetimes (C-04) was not exhaustive.
