# Verification log

Done in a fresh context: no. No sub-agent tool was available in this session, so the whole method, Phase 7 included, was run in one agent. Checks were made mechanically where possible: scripted quote matching against the paper and the sources, and scripted consistency between the scrutiny files, the synthesis and claims.json.
Web access: yes

Run history: the run was interrupted by a usage limit after Phase 1 and resumed. On resumption, run.json, prompt.md, 00_extraction.md and 01_checklist_and_references.md were present. 01 was checked and found complete, ending with its "Relevant work not cited" section. The run continued from Phase 2, and no finished phase was redone.

## 1. Sources

No source had an error or could not be opened.

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (7 sources). All were opened in full in this run (three on nature.com, four as arXiv versions). `scripts/verify_citations.py citations.json` reports 7 matches and no notices. Every `quote` field was found verbatim in the source text by a scripted search. The paper's 28 references were checked at record level in Phase 1 (28 matches; a correction notice on [10], which is background only).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01 | νLL ≈ 2.3 at n = 0.3 ×10^12 cm^-2, B = 5.5 T | 2.26 | eB/h = 5.5 T × 2.418×10^14 m^-2 T^-1 = 1.330×10^15 m^-2 = 1.330×10^11 cm^-2; 0.3×10^12 / 1.330×10^11 = 2.26 | yes |
| D-06 | νLL ≈ 1.18 at n = 0.2 ×10^12 cm^-2, B = 7 T | 1.18 | 7 × 2.418×10^10 cm^-2 = 1.693×10^11; 0.2×10^12 / 1.693×10^11 = 1.18 | yes |
| D-04 | νLL ≈ 0-2.6 for n = 0-0.35 ×10^12 cm^-2 at 5.5 T | 0-2.63 | 0.35×10^12 / 1.330×10^11 = 2.63 | yes |
| Methods check (P-4) | 25 µeV broadening ≈ kBT at 300 mK | 25.9 µeV | 8.617×10^-5 eV/K × 0.3 K = 2.59×10^-5 eV | yes |
| C-05 | formula dimensionally consistent only if G is per area | — | dµ/dn has units J·m²; with G in J per flux quantum, (h/eB)² ∂²G/∂ν² has units m⁴·J, while (h/eB) ∂²G/∂ν² gives m²·J; with G in J/m², (h/eB)² gives m²·J | yes |
| A-06 | γ4 = 0.08 eV vs 0.041 eV in [19] | — | read from Methods and C-007 Sec. VI | yes |
| Appendix A | 24 / 17 / 1 / 1 / 0 | 24 / 17 / 1 / 1 / 0 | counted from claims.json | yes |

## 3. Quotations

All 43 claim texts in the registry were compared with the paper's text by a script that ignores whitespace, hyphenation and the superscript rendering of 10^12. 39 matched directly. The remaining four (A-06, C-11, E-04, F-01) were checked by hand: they are interrupted by a page break or contain "moiré" or "K ′" encoding differences, and they are verbatim. Quotations from the paper inside the scrutiny blocks (for example "cannot distinguish", "the dual-gate geometry precludes SET compressibility measurements", "the microscopic origin of the differences in valley splitting within each subband remains unknown") were spot-checked against the PDF text and match. Locations were checked against the page images.

## 4. Consistency

A script compared the verdict, severity, confidence and tier of every claim in the scrutiny files (from which claims.json was generated) with Appendix A of the synthesis. There were no mismatches. The headline table in Section 9 matches the verdicts: Supported means established, and Partially Supported means established in part.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| D-04 (M-1) | The ΔRxy features between 5.5 and 6.5 T lie in the same νLL range (0-2.6) as the staircase, and both devices are B5G from the same process. | yes, in D-04 (same general region conceded; match not shown, D differs) | none |
| D-05 (M-2) | The loops show abrupt, closed switching over ~1 T at 10 mK, which no magnet offset or slow drift produces; this is the classic first-order signature. | yes, in D-05 (field offset excluded by loop shape; rate- and temperature-dependent artefacts remain untested) | none; verdict already Partially Supported rather than Unsupported because of this point |
| E-03 (M-3) | The D = 0 ordering was determined by compressibility; the finite-D ordering follows by shifting it according to Gxx, as in [20]. | yes, in E-03 and E-05 (Gxx not at −105 mV/nm; Gxx cannot distinguish transitions; ordering at finite D not compressibility-determined) | none |
| D-07 (M-4) | Orbital moments of K and K′ are opposite, so the Zeeman-like energy shifts favour opposite phases on up and down sweeps; the sign follows. | partly: D-07 notes that no rule is stated in the paper. A reply of this kind would need to say which phase has the larger Rxy, which the paper does not | none; remains Unsupported (untestable as stated) |
| B-05 / C-04 (M-5) | The slope ordering and zeroth-LL position in Fig. 1f follow directly from the measured Dirac-point energies; the mean-field fit then confirms the scheme. | yes, in B-05 and C-04 (plausibility conceded; no computed fan; scheme fitted) | none |
| F-01 | In [2], the two subbands form a single bilayer-like system, so "single band" was meant loosely. | yes, in F-01 (the source itself describes "two distinct Landau level ladders" from two subbands tuned by an electric field) | none |
| F-03 (M-6) | The paper demonstrates the principle; generalization is the usual framing of significance. | yes, in F-03 (narrower form stated) | none |
| C-07 | "Key role" is natural given that the crossing levels belong to different subbands. | yes, in C-07 | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Blocked by" listed for A-05, A-06 and C-07, although each also fails on its own evidence, so the rubric's "fails only because" condition is not met | lines removed | 03_scrutiny/group_A.md, group_C.md | A-05, A-06, C-07 | no |
| 2 | A placeholder source for card benchmarks (C-008) was listed in the synthesis, although no statement of the review relies on it | removed; citation verification set to all | 06_synthesis.md, run.json | none | no |
| 3 | Methods Topic 7 wrote a card id in citation-like brackets | rewritten as "(card C-AVAILABILITY)" | 05_methods.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was so marked) and no use of C-008.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Paper references not read in full ([1], [3], [4], [22], [27], [28] and background) are listed in the synthesis limits; no verdict rests on them.
