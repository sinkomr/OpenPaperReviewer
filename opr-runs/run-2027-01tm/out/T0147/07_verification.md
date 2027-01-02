# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's files, not the reasoning behind them; work-folder scripts and extracted data of earlier phases were not used)
Web access: yes

## 1. Sources

No source was in error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources).

Method: `verify_citations.py` gave six matches and two year-only mismatches (C-002, C-003). Both are arXiv preprint years; Crossref confirms the published records (Phys. Rev. B 107, 245423, 2023; Nature 638, 651, 2025). The recorded quotations and the statements attached to them were compared with the downloaded full texts, which were not downloaded again. Also checked there: E_M ∼ 0.1–0.3 µeV and the rate ∝ E_M² (C-001); gaps 17–61 µeV, volumes 0.1–0.5 mV T, lever arms 78–85 meV/V (C-002); dwell 2.0(1) ms and single-µeV resolution (C-003); stray-light quasiparticle density in Al (C-007).

Notices: Crossref lists a publisher correction (2024-03-29) to C-002. Phases 1 and 4 had recorded no notice. The correction was not opened; arXiv v4 (2024-03-08) is the version read. No `updated-by` entry was listed for the published records of C-003, C-005 to C-008.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, Fig. 6(e) bars | 30 bins, 323 counts | same counts, bin by bin | pixel reading of the embedded 611 ppi image | yes |
| D-03, 00 | bin width 4.96 s | 4.88 s | 100 s = 573 px on the axis ticks, bin = 28 px | no, corrected |
| D-03, synthesis | 36 above 69 s (13.7 expected); 17 above 99 s (3.6) | 36 above 68 s (14.5); 17 above 98 s (3.8) | 324 exp(−t/22) | counts yes, corrected |
| D-03, synthesis | χ² = 85 (13 dof) at 22 s | 68 (13) | bins pooled to expected ≥ 5; 85 reproduced with 4.96 s | no, corrected |
| D-03, synthesis | χ² = 44 (16), τ = 27 s | 44 (16), 26.9 s, p ≈ 2×10⁻⁴ | binned likelihood | yes |
| D-03 | two exponentials: Δln L 13.5 | 13.8 (29% at 6 s, 71% at 35 s) | binned likelihood | yes, rounded to "about 14" |
| D-03 (new) | — | τ ≈ 30 s, χ² = 24 (15), p ≈ 0.07 | first bin left out | added |
| D-02 | mean 27 s, longest 145 s | 26.9 s, 146 s | bin centres | yes |
| D-04 | τ/√N ≈ 1.5 s | 1.2 s at 22 s; 1.5 s at 27 s | 22/18; 27/18 | no, corrected |
| B-03, Fig. 3(d) G_RR at zero bias, 3.75–4.45 T | 0.01–0.11 e²/h | 0.02–0.12 | own colour-bar inversion | yes, within ±0.03 |
| B-03, G_LL | 0.4–0.7 | 0.37–0.70 | same | yes |
| A-06, Fig. 3(b) | 0.45 µm at −2.55 V; 1 µm near −2.35 V | same | log-axis reading | yes |
| C-03, C-04, Fig. 5(d) | median 1.7 µeV, 1.3–2.4 | 1.8, 1.4–2.7 | colour-bar inversion of a box on the central contour | yes, within ±0.3 |
| E-06 | factor 1.6×10³ | 1.6×10³ | 20 s / 12.4 ms | yes |
| E-07 | 2×10⁷ | 2×10⁷ | 20 s / 1 µs | yes |
| C-02 | 7.58 µeV | 7.58 | 1.76 × 4.31 µeV | yes |
| B-01 | ratio about 2.2 | 2.2 | 1.1 / 0.5 | yes |

## 3. Quotations

`build_claims.py --paper` matched 34 of 41 claim texts exactly and 2 as words only (E-13, E-15). The other five (A-05, C-02, E-04, E-05, E-12) and the two words-only ones were compared by hand with a second text extraction and are verbatim apart from line breaks, page breaks and hyphenation. E-13's exponent, E_M², was checked on the rendered page 9.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. No difference between blocks, synthesis table and `claims.json` was found before the defence pass; the changes below were applied to all three.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | A 1000-fold gain with a larger gap is what the principle predicts; other changes are subleading (p. 8) | yes, E-01, E-08 | none; the subleading effect is asserted, not measured | — |
| E-02 | Sec. 5 credits material and design improvements jointly; the gap and region do exceed Al values | partly | answered with evidence in E-02; Major kept, since the abstract credits Pb and the headline rule applies | — |
| E-08 | "We attribute" is an interpretation with a stated mechanism | yes, E-08 | none | — |
| D-05 | Low E_M at both ends, h/2e signal, TGP on the same material | yes, D-05 | none | — |
| B-03, B-04 | The shared colour scale hides a weak right-end peak; the protocol detects peaks whatever their height | yes, I-3 | none: a faint maximum of about 0.1 e²/h shows at 3.75–3.85 T, none worth the name at 3.9–4.2 T | — |
| D-03 | Only the shape fails; every lifetime conclusion is "tens of seconds or longer", and short false switches may cause part of the misfit | no | severity lowered Major → Minor; confidence High → Medium | Fig. 6(d,e) and Sec. 5 p. 8 ("exceeding 20 s"): the binned mean is 27 s and the excess long intervals only lengthen it, so the conclusions stand with a corrected fit statement |
| E-11 | The margin over µs operations is seven orders; "on experimental timescales" | partly | answered in E-11; Major kept (headline, narrowed from qubit operations to one wire's Z parity). The text had said no repeated measurement was made, which Fig. 6(d) contradicts | — |
| E-12 | E_M may well be smaller; the sentence is outlook and "typical values" need not mean the model estimate of [59] | no | verdict Contradicted → Unsupported; severity Major → Minor | Sec. 5 p. 9: one clause, followed by a hedged forecast ("could be"); the resolution statement and lifetime results do not use it |
| A-06 (Contradicted, checked) | "Lengths exceeding 1 µm in the lowest occupied subband" does not say throughout | no | verdict Contradicted → Supported (severity Minor → none) | Fig. 3(b): above 1 µm from about −2.35 V to the second-subband onset |
| E-13 (Contradicted, checked) | A lost minus sign | yes | none: page 9 prints E_M² | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-06 read "exceeding 1 µm" as "throughout" | Supported, with the 0.45 µm note | group_A, synthesis, 05_methods | A-06 | yes |
| 2 | D-03 severity overstated | Minor, Medium; moved from Major issues to Section 4 with its figure | group_D, synthesis, 05_methods | D-03 | no |
| 3 | E-12 called a contradiction where the comparison is only not shown | Unsupported, Minor | group_E, ref_59, synthesis, citations note | E-12 | yes |
| 4 | Bin width, χ² and expected counts | 4.88 s; χ² 68; 14.5 and 3.8 | group_D, synthesis, 00 | D-03 | no |
| 5 | Statistical error at 22 s | 1.2 s | group_D | D-04 | no |
| 6 | "Idle" parity, "no repeated measurement" | continuous Z readout; no X, two-qubit or error-rate data | group_E, synthesis | E-11 | no |
| 7 | Correction notice to [60] not recorded | recorded | ref_60, 01, citations, synthesis | B-01, B-05, E-02, E-04 | no |
| 8 | Verification line "partial" with all sources confirmed | all | synthesis, run.json | — | no |
| 9 | Fig. 3(d) crop has no field axis | stated in the caption | synthesis | B-03 | no |

Final sweep: no source was marked as an error; a search of the phase files found no remaining use of the superseded bin width, χ² or issue numbers.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources in the citations table. The text of the published correction to [60] was not opened, so the Al values taken from its arXiv v4 carry that limit. The sources behind the checklist cards are method background and were not re-checked.
