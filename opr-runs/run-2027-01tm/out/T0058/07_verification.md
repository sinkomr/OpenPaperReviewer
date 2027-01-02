# Verification log

Done in a fresh context: yes
Web access: yes (record lookups; source texts read from the arXiv copies held in the work folder; publisher sites not retried)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Puthiya Covilakam et al., ACS Appl. Electron. Mater. 7, 6859 (2025) | metadata | could not open | none | kept as unverified; no verdict of Contradicted or Critical rests on it |
| C-007 | Wu et al., Phys. Chem. Chem. Phys. 26, 8695 (2024) | none | could not open | none | kept as unverified; authors added from the record |
| C-008 | Kononov et al., arXiv:1710.11375 | full_text | error | misattributed (description given as title, no authors) | corrected from the record; statement supported |

Valid: C-001, C-003, C-004, C-005, C-006 (5 sources). All 8 records match after the corrections. C-006 gained its authors. C-004 is now identified by its published DOI, since the preprint's year is 2020.

Quotations of C-001, C-003, C-004, C-005, C-006 and C-008 were found in the arXiv texts.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-04 | Mg+Bi ≈ 1.3 eV, In+Sb ≈ 0.65 eV | 1.30, 0.65 | 0.00+1.3; 0.15+0.5 (Fig. 1b) | yes |
| E-04, I-1 | ρ ≈ 0.5 mΩcm | 0.43–0.60 | Fig. 4a,b | yes |
| D-06 | drop ≈0.030 mΩcm, ≈6%; half left at 0.1 T | 0.031, 6.7%; 0.016 | 0.460−0.429; 0.031/0.460; 0.460−0.444 | yes |
| D-06 | Tc = 3.59–3.68 K for 20–30 nm from a quoted formula | not usable | formula gives 3.405+5.2/5+7.5/25 = 4.7 K at 5 nm, against the source's 3.8 K | no: removed |
| B-03 | 5.778, 6.139, 2.543 nm⁻¹ | same | 16/2.769, 17/2.769, 2/(√3×0.454) | yes |
| D-09 | μ0Ms ≈ 0.5 T | 0.495 T | 7 μB × 6.07×10²⁷ m⁻³ × μ0 | yes |
| 05 Topic 3 | 4.4×10⁻⁴ and 3.5×10⁻⁴ emu | same | 394 × 1.12×10⁻⁶; 5×10⁻⁹ × 7×10⁴ | yes |
| C-02, C-03 | 27 changes in about 89 layers, ≈70% | 27 in about 92, 70% | pixel count of the Fig. 3a colour bar; 1 − 27/91 | yes, within stated uncertainty |
| D-10 | χab falls ≈9% | ≈8% | (6.6−6.05)/6.6 | no: corrected |

## 3. Quotations

All 33 claim texts were matched mechanically against the paper's text: 15 exactly, 17 as words (symbols and numbers ignored), 1 not found (E-02, broken by the hyphenation of "higher-order"; checked by hand, verbatim). Other quotations from the paper in the synthesis were compared by eye. One was not verbatim: "both structures have been predicted" in I-1, now "both the bilayer and trilayer structures have been predicted".

## 4. Consistency

No verdict, severity or confidence differed between the blocks, Appendix A and the built `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-01 | The sentence is hedged ("may enhance", "expected") | partly | answered: the abstract states "enhanced In–In hybridization" without hedge; stays Major | — |
| E-04 | The abstract says "candidate", and p. 7 asks for calculations | yes, in E-04 | none; stays Major because the conclusion still says "ideal" | — |
| A-06 | "Symmetry-allowed" phases of the two structure types, supported by the paper's own symmetry argument | partly | severity lowered, Major to Minor | p. 3 wording and p. 6 symmetry argument (E-02, Supported). A label saying which compounds the predictions concern is enough here; the headline narrowing is carried by E-04. Also matches the rating of the similar A-01 |
| D-06 | Only an open possibility, not a conclusion | no | severity lowered, Major to Minor | p. 5–6 "leave open the possibility"; abstract and summary (p. 6–7) do not mention T* or edge conduction, and no claim depends on D-06 |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-06 rated Major though no conclusion rests on it | Minor; moved from issue I-2 to section 4 with its figure | 03 group D, 06, claims.json | D-06 | no |
| 2 | A-06 rated Major | Minor; defence added | 03 group A, 06, claims.json | A-06 | no |
| 3 | Thickness formula for In Tc is inconsistent with its source's own measurement | removed | 03 group D, citations.json | D-06 | no |
| 4 | EuSn2As2 anomaly described as suggested magnetic in origin; the source suggests domain lock-in for some features and calls others of unknown origin | reworded; added its "does not reflect a contribution of the topological state" | 03 group D, ref_45, 06, citations.json | D-05, D-06, D-07 | no |
| 5 | "In–In bonding is known for EuIn2As2 [C-003]" has no such statement in the source's text | restated as following from its atomic coordinates (≈2.81 Å) | 03 group C | C-01 | no |
| 6 | A-04 "larger than Cd/Zn-based antimonides"; Cd and In values are equal within reading error | reworded | 03 group A | A-04 | no |
| 7 | χab fall given as ≈9% | ≈8% | 03 group D | D-10 | no |
| 8 | Misquotation in I-1 | verbatim | 06 | A-06 | no |
| 9 | References C-006, C-007, C-008 incomplete or wrongly titled; C-004 year mismatch | corrected from records | citations.json, 06 Appendix B | D-06, C-04 | no |
| 10 | Section 8 cited issue I-2 and a muddled "smallest set" | updated | 06 | — | no |

Final sweep: no source is marked removed; the dropped formula appears in no phase file other than this log and the note in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-002 (what [28] predicts for EuIn2Sb2: A-01, A-05, A-06); C-007 (whether β-EuIn2As2 shares the stacking: C-04).
