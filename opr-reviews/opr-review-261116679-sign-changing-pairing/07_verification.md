# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent (allowed by SKILL.md). The checks below were done by re-opening sources and re-running scripts, not from memory, but the checker is the same agent that wrote the review.
Web access: yes

**Run history.** The run was interrupted once by a usage limit during Phase 0-1 work (sources had been downloaded and figures viewed, but no file had yet been written to the output folder). On resumption the output folder did not exist, so no phase file was truncated; all phases 0-7 were written after the resumption, reusing the downloaded sources in the scratchpad. The resumption message is recorded in `prompt.md` under Later instructions.

## 1. Sources

All 13 sources in `citations.json` were re-checked with `scripts/verify_citations.py` (records) and against the full texts saved in this run (quotations).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Sharma et al., npj Quantum Mater. 6, 7 (2021) | full_text | error | misattributed | Identifier entered as doi:10.1038/s41535-020-00303-5, which the registry does not know; corrected to doi:10.1038/s41535-020-00303-4 (Crossref title search; record matches). Content and quotation unaffected. Status: corrected. |
| C-013 | Erratum record for ref. 5 (Hirschfeld, C. R. Phys.) | metadata | could not open (not attempted beyond the record) | | Kept as unverified; used only in the Phase 1 reference triage, no claim rests on it. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-010, C-011, C-012 (11 sources).

Notes from the source checks:
- C-003 quotation contains symbols (Ũ) rendered imperfectly in the arXiv text extraction; wording otherwise verbatim.
- C-005: the "mostly preserved" sentence in group E is quoted in shortened form ("the sign ... is mostly preserved"); in the source the sentence is "In contrast, the sign of qh1,2−e scattering is mostly preserved between the positive and negative bound state energies", and the context makes clear it refers to the s++/magnetic case. Correct as used.
- C-006: the source quotation is preceded in the source by "i.e.," and the source's reference numbers; not material.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| Group B header; B-03; synthesis | gμB·B = 1.04 meV at 9 T | 1.042 meV | 2 × 0.05788 meV/T × 9 T | yes |
| Group B header | 0.23 meV at 2 T; half 0.12 meV | 0.2315; 0.116 meV | 2 × 0.05788 × 2; ÷ 2 | yes |
| Group B header; B-03 | half-shift 0.52 meV at 9 T | 0.521 meV | 1.042 / 2 | yes |
| Group B header; synthesis | 3.5 kBT at 4.3 K = 1.30 meV | 1.297 meV | 3.5 × 0.08617 meV/K × 4.3 K | yes |
| Group B header | 0.5 mV rms = 1.41 mV peak to peak | 1.414 mV | 2√2 × 0.5 | yes |
| B-04 | 3.5 kBT at 0.4 K = 0.12 meV | 0.121 meV | 3.5 × 0.08617 × 0.4 | yes |
| C-09 | 3.5 kBT at 77 K ≈ 23 meV | 23.2 meV | 3.5 × 0.08617 × 77 | yes |
| B-07; ref_31 | 0.54 meV at 9 T (g = 2.07, S = 1/2) | 0.539 meV | 2.07 × 0.05788 × 9 × 0.5 | yes |
| D-01 | 20 meV shift | 20 meV | 0.258 − 0.238 eV (Fig. 3e labels) | yes |
| A-04 | 1.5×10^13 cm^-2 = 0.15 nm^-2 | 0.15 nm^-2 | 1.5×10^13 × 10^-14 cm²/nm² | yes |
| E-07; synthesis | q ≈ 0.48 Å⁻¹ ≈ 0.58π/aSe-Se | 0.481 Å⁻¹; 0.58 | 2.405 / 5 Å; 0.481 / (π / 3.8 Å) = 0.481 / 0.827 | yes. r0 ≈ 5 Å is read from Fig. 2c (lobe spacing ~7 Å horizontally and ~6 Å vertically against the 6 Å scale bar of Fig. 2a, giving a radius of about 4.6-5 Å); the estimate is order of magnitude only and is labelled so. |
| E-10 | Fe-Fe vs Se-Se definitions differ by √2 = 1.41 | 1.414 | aFe-Fe = aSe-Se/√2 | yes |
| Appendix A totals | 15/10/7/3/11 | 15/10/7/3/11 | counted from `claims.json` by script | yes |

## 3. Quotations

All 46 claim texts in `claims.json` were compared by script with the PDF's extracted text after normalising whitespace, page-number lines and the Greek letters (Δ, π, Γ) that the extraction drops. All matched. E-11 matches except for the mathematical italic symbols that the extraction renders separately; checked by eye against p. 11. During Phase 2, two quotations (B-05 "± 9 T", B-07 "~ 1 meV") were corrected against the rendered page 5 because the text extraction had dropped the symbols. Quotations from sources were checked against the downloaded full texts.

## 4. Consistency

Verdict, severity and confidence of every claim were generated into `claims.json` directly from the Phase 3 blocks by script and compared with Appendix A of the synthesis: no differences. Headline flags in the registry match the synthesis table in §9.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-06 (Major) | S6 at 400 mK with 0.36 meV resolution shows no shift and no linear trend, so a magnetic moment would have been seen. | yes, in B-05/B-06: S6 not available so it cannot be checked; and even granting it, the paper does not address the splitting expected for a nonmagnetic bound state in its own scenario [C-003]. | none |
| B-05 (Major) | The data exist in the Supplementary Information of the published article. | yes, Appendix C: the files exist but were not reachable from this environment. The verdict is Cannot Evaluate, not a finding against the data. | none |
| C-08 (Major) | The asymmetry is used together with nonmagnetic character, not alone. | yes, C-08 and C-11: the sentence as written infers unconventional pairing from the cuprate-like asymmetry; the combined argument is judged in C-11. | none |
| C-11 (Critical) | The defects lie in the Fe plane and show no Zeeman response, so by Anderson's theorem in-gap states require a sign change; the 77 K control shows the asymmetry is superconducting. | yes, C-11: the nonmagnetic premise is not established (B-06), and an incipient-band mechanism for sign-preserving in-gap states [C-008] is not considered. The 77 K control bears on Bogoliubov character (C-10), not on the gap sign. | none |
| E-03 (Major) | Ref. 26 used exactly this integrated form and stated the expected sign rule. | yes, E-03 and ref_26: ref. 26 takes the rule from the theory in ref. 25, whose simulations are q-resolved and show sign inversion for magnetic s± impurities too. | none |
| E-07 (Critical) | Peaks occur only at ±EB, the result is robust to three windows (S15) and repeats for two more defects (S16-S17), and the method is validated in refs. 24-27. | yes, E-07/E-08/E-09: the windows overlap and do not test the form-factor explanation; other defects have the same particle/hole shape difference; validation elsewhere used simulations for those band structures, not done here. Confidence kept at Medium because the form-factor argument is an estimate. | none |
| F-02, F-04 (Critical) | Two independent lines both point to sign change. | yes, F-02/F-04: both lines are Unsupported for reasons above; the paper's own conclusion section is milder than the abstract. | none |
| F-05 (Major) | "Consistent with" is a weak claim. | yes, F-05 is Partially Supported for that reason; Major because the field test is offered as part of the headline evidence and does not discriminate. | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-009 identifier wrong (…00303-5) | Corrected to doi:10.1038/s41535-020-00303-4; status corrected, error misattributed | citations.json, 06_synthesis.md (Appendix B) | E-03, E-07 (no change in content) | no |
| 2 | Phase 3 draft of A-04 contained an unverifiable count estimate from Fig. 1b | Replaced by a statement that the field size is not stated | 03_scrutiny/group_A.md | A-04 | no |
| 3 | Phase 3 draft of C-08 attributed to ref. 1 a description of its cited experiment that was not checked | Replaced by "(citing Yazdani et al., 1997)" as the source states | 03_scrutiny/group_C.md | C-08 | no |
| 4 | Phase 3 draft of F-06 said ref. 1 treats cuprate data as "consistent with d-wave" without a checked passage | Reworded to what the source's section heading and text show | 03_scrutiny/group_F.md | F-06 | no |
| 5 | Phase 4 ref_26 named the source's ref. 23 as Chi et al. without checking | Reworded to "the source's ref. 23" | 04_references/ref_26.md | none | no |

No verdict, tier or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of the wrong C-009 identifier except the explanatory note in `citations.json`.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013 (erratum record on the paper's ref. 5), mentioned only in the Phase 1 reference triage; no claim verdict rests on it. References of the paper that were not read (refs. 2-4, 8, 20, 22, 32, 33, 35) are not cited by the review as support; F-01 is Cannot Evaluate because ref. 20 was not read.
