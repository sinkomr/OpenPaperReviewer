# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, Phase 7 included, ran in one agent. The checks below were done by re-opening the sources and the paper, not from memory, but the checker had seen the reasoning behind the review.
Web access: yes
Run resumed: no (the output folder did not exist at the start).

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Sigrist & Ueda, Rev. Mod. Phys. 63, 239 (1991) | metadata | could not open | — | kept as unverified. It is the benchmark for ad hoc items P-39/P-40 and is listed beside E-04 and E-06, but no verdict of Contradicted or severity of Critical rests on it. E-04 (Supported) rests on the standard spin-Zeeman argument stated in the paper itself. |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008 (8 sources). Each was opened in this run (full text of the arXiv preprint for C-001–C-005; abstract for C-006–C-008). Its record was re-checked with `scripts/verify_citations.py` on `citations.json` (9 of 9 records match). The quotation in `citations.json` was compared with the opened text. Notes:
- C-004 carries a correction notice on the published version (doi:10.1073/pnas.2507349122) whose content could not be opened (pnas.org unreachable). The statements used come from the preprint abstract and its Sec. III and are attributed to the preprint.
- C-001, C-002, C-004, C-005 were read as preprints; the published versions were not reachable. C-001 and C-005 preprints carry different titles, as noted in `citations.json`.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03 | η ≈ 13% | 13.2% | 2(1.45 − 1.27)/(1.45 + 1.27) with values read from Fig. 2b | yes |
| A-04 | 3.5kBT ≈ 0.3 meV at 1 K | 0.302 meV | 3.5 × 0.08617 meV/K × 1 K | yes |
| C-03 | 3.5kBT ≈ 0.06–0.1 meV at 0.2–0.3 K | 0.060–0.090 meV | 3.5 × 0.08617 × (0.2, 0.3) | yes |
| A-08 | √(1/40) ≈ 16% | 15.8% | √(1 mT / 40 mT), Bc⊥ ≈ 0.04 T from ref. 36 | yes |
| B-01 | sensitivity reduced by 2√30 ≈ 11 | 10.95 | d√B/dB ∝ 1/(2√B): ratio of the effect of a 1 mT step at B = 30 mT to that at 0–1 mT is 1/(2√30) | yes |
| E-05 | Zeeman ≈ 0.08 meV at 0.7 T | 0.081 meV | g μB B = 2 × 0.05788 meV/T × 0.7 T | yes |
| E-03 | D/ε0 ≈ 0.4 V nm⁻¹ | 0.42 V nm⁻¹ | θ = 1.55° (assumed): λ = 0.246/(2 sin 0.775°) = 9.09 nm; A = (√3/2)λ² = 71.6 nm²; ns = 4/A = 5.59 × 10¹² cm⁻²; ν = −3.3 (Fig. 1d) → n = 4.61 × 10¹² cm⁻²; D/ε0 = en/(2ε0) | yes (order of magnitude; depends on the assumed θ and the one-sided-gate convention) |
| D-03 | axis change ≈ 80–100° (η1), ≈ 70–80° (η2) | 100° / 80° mod 180; 68–81° | η1: 35° → 135°; η2: 24–37° → 105° (values read from Fig. 4r) | yes |
| Appendix A | 23 S / 22 PS / 5 U / 0 C / 3 CE | same | counted from `claims.json` | yes |

## 3. Quotations

All 53 claim texts in `claims.json` were compared programmatically with the PDF text after removing line breaks. 47 matched directly. The other 6 (A-01, A-03, C-06, D-03, F-02, F-06) were checked by hand. The differences are typesetting only: a word split across a page break or by a figure ("dissipation-less", "V-shaped" split across a line), "90 ◦" for "90°", a page number inside F-06, and a combining accent in "moiré". No quotation was found to be paraphrased or mislocated. Source quotations in `citations.json` and the `04_references` files were compared with the opened texts. The ref. 40 quotation location was corrected from "p. 5" to "preprint p. 8" in Phase 4.

## 4. Consistency

Verdict, severity and confidence were compared for every claim between the Phase 3 blocks, Appendix A of the synthesis and `claims.json` (the JSON was generated from the Phase 3 blocks). No differences.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-05 (intrinsic, not inherited) | "If the normal state were nematic, the SC anisotropy would be pinned to its axis and would not jump by ~90° with doping; the jump shows the order is the superconductor's own." | yes. Ref. 40 found its ~90° rotation in a density range coinciding with a nematic normal-state region [C-002], and ref. 47 shows axis rotation from fixed strain [C-004]. | none |
| D-06, D-09 (strain not excluded) | "Ref. 47 treats normal-state transport in TBG above the magic angle, not the SC-state DOS of MATTG; its rotation need not transfer." | yes. The regime difference is stated, which is why the verdict is Unsupported, not Contradicted. The paper's premise (strain cannot rotate an axis) is general and is what ref. 47 removes. | none |
| D-08 (contact pairs) | "The two contact pairs may sample different parts of the tunneling region." | partly. Which contacts are used is not stated, so confidence is Medium; the single circular region is stated in the Fig. 1 caption. | none |
| E-03, E-06, F-05 (mirror symmetry) | "The p. 15 caveat already conditions the triplet conclusion on negligible mirror breaking; the abstract does not claim triplet." | yes. The blocks credit the caveat. F-05 is not headline, and the verdict is Partially Supported with Medium confidence because D and θ are not stated. | none |
| E-07, F-04 (nodal requirement) | "Extended Data Fig. 4 shows the gapped/nodal comparison." | yes. E-07 is Cannot Evaluate for that reason. F-04 is Partially Supported, not Unsupported, because the V shape and ref. 36 support nodality. | none |
| B-07, E-01 (anisotropy requires nematic pairing) | "The isotropic-Fermi-surface assumption is stated explicitly (p. 12)." | yes. The narrower statement with that premise is credited as established. | none |
| F-01, F-02 (headline) | "No ordinary explanation reproduces both the SC-only onset and the doping-dependent axis." | yes. Strain plus a doping-dependent Fermi surface (C-004) with an SC-only probe (C-002) reproduces both. The narrower form is credited (Major, not Critical). | none |
| F-03 ("field-tunable") | "Field tunes the anisotropy magnitude and the slope anisotropy lobes (Fig. 2d,h)." | yes. The magnitude change is credited. The symmetry axis is field-independent by the paper's own statement. | none |

No verdict was lowered in the defence pass. No severity of Critical was assigned, and no verdict of Contradicted.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-09 marked headline in the registry, although its content is not in the title or abstract | reclassified as not headline (Phase 3), with the reason recorded; its severity (Major) reflects that the headline survives in narrower form | `02_claims_registry.md`, `03_scrutiny/group_D.md` | D-09 | no (Unsupported, Major on its merits; not changed to satisfy the validator) |
| 2 | Ref. 40 quotation location given as p. 5 | corrected to preprint p. 8 | `04_references/ref_40.md` | none | no |
| 3 | Basis lists in `claims.json` for short-form claims lacked their citation ids | added C-001 (A-02, A-03), C-002 (E-02), C-007/C-008 (F-08), C-009 (E-04) | `claims.json` | listed | no |
| 4 | Registry status note gave a wrong claim count | corrected to 53 claims, 8 headline | `02_claims_registry.md` | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:
- C-009 (Sigrist & Ueda 1991): benchmark for ad hoc checklist items P-39 and P-40; listed with E-04 (spin-Zeeman direction sensitivity requires a triplet component) and E-06 (D6h classification). Neither verdict depends on it alone.
- The correction notice on ref. 47 (C-004) was not read; statements attributed to C-004 come from its preprint.
