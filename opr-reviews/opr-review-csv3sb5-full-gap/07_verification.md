# Verification log

Done in a fresh context: no (no sub-agent tool was available in this run; the verification was done by the same agent, re-reading each source file and the paper rather than relying on earlier notes)
Web access: yes

## 1. Sources

All 17 sources in `citations.json` were re-checked with `scripts/verify_citations.py` (17 matches, no notices reported). Each confirmed source's quotation was compared again with the downloaded full text (C-001 to C-007) or the arXiv abstract (C-008 to C-013, C-016, C-017).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-014 | Mu et al., CPL 38, 077402 (2021) | metadata | could not open (content not reached; record confirmed) | none | kept as unverified; F-01 rests on C-003, C-010, C-011, C-012 |
| C-015 | Duan et al., SCPMA 64, 107462 (2021) | metadata | could not open (content not reached; record confirmed) | none | kept as unverified; as above |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013, C-016, C-017 (15 sources).

One use was checked and found not supported by its source in the paper (not in the review): the paper cites [40] (C-005) for gap variation across Fermi-surface sheets; the source does not report this (D-08). The review describes C-005 correctly.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | high-RRR ratio ≈ 330 | ≈ 327 | 85 µΩ cm / 0.26 µΩ cm (Fig. 5(a) main panel and inset) | yes |
| A-01 | lower-RRR ratio ≈ 41 | ≈ 41.5 | 112 / 2.7 (Fig. 5(b)) | yes |
| A-06 | ≈ 7700 unit cells per 45×45 nm² | 7744 | (√3/2)(0.55 nm)² = 0.262 nm²; 2025 / 0.262 | yes |
| A-06 | ≈ 23 and ≈ 250 vacancies | 23, 248 | 0.003 × 7744; 0.032 × 7744 | yes |
| A-06 | counting uncertainty ≈ ±20% | 21% | 1/√23 | yes |
| A-06 | ratio ≈ 11 | 10.7 | 3.2 / 0.3 | yes |
| B-02 / C-01 | ZBC ≈ 4–5% in Fig. 2(f) | 3.7–4.7% | 4 nS / 107 nS; 5 nS / 107 nS | yes |
| C-01 | vacancies ≈ 7.5 nm apart | 7.5 nm | 10 intervals × 0.75 nm | yes |
| D-04 | 0.57 and 0.58 meV | 0.57, 0.58 | 2 × 0.285; 2 × 0.29 | yes |
| E-02 | √3/4 QBragg | √3/4 | Gα, Gβ at 120°: |Gα − Gβ| = √(1 + 1 + 1) G = √3 G; divided by 4 | yes |
| E-03 | window −0.29 to −0.01 mV | −0.291 to −0.009 mV | peak excursion √2 × 100 µV = 141 µV; −0.15 ± 0.141 | yes |
| E-05 | 1/4 QBragg at ≈ 93% of noise | 0.28/0.305 = 92% | Fig. 4(d) pixel reading (1.0 at 396 px, 0 at 918 px) | yes |
| E-05 | 1/4 QBragg ≈ 0.52 nm⁻¹ | 0.525 nm⁻¹ | QBragg = 2/(√3 a0) = 2.10 cycles/nm for a0 = 0.55 nm; / 4 | yes |
| E-06 | 0.2–0.5% of mean conductance | 0.21–0.48% | 0.3 × 0.7%; 0.6 × 0.8% | yes |
| ref_33 | ρ0 of [33] > lower-RRR batch | 5.4 vs ≈ 2.7 µΩ cm | C-006 text vs Fig. 5(b) inset | yes |
| 01 Part B | 46 records match | 46 | verify_citations.py summary | yes |

## 3. Quotations

All 45 claim texts were compared programmatically with `pdftotext` output of the paper (case and punctuation folded). 33 matched exactly; the remaining 12 differed only by layout artifacts (hyphenation across lines, the subscripts in CsV3Sb5, stacked fractions such as 3/4, and text broken across columns) and were checked by eye against the rendered pages: all verbatim and correctly located. Source quotations in `citations.json` were compared with the source texts: all verbatim.

## 4. Consistency

Verdict, severity and confidence of every claim were compared between the scrutiny files, Appendix A of the synthesis and `claims.json` (the latter generated from the scrutiny files). No differences. Group summary counts were rechecked; the group D summary had been miscounted during drafting and was corrected before this phase (6 Supported, 4 Partially Supported).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| B-06 | The text states that the U shape and shoulder were reproduced in every high-RRR sample and region, with multiple tips. | yes: the statement is accepted as an assertion; the gap is that counts, tips and spread are not reported | none |
| D-03 | The V shape "extends throughout the measured regions" of the lower-RRR sample and the U shape appears in every high-RRR region, so the difference is a sample property. | yes, in D-03: without the same tip on both batches, a tip difference cannot be excluded, as [C-001] shows such differences within one crystal | none |
| D-06 | "Need not imply" is a modal claim: one counterexample suffices, and the paper shows one; bulk work finds a full gap in crystals of similar RRR [C-003]. | yes, in D-06: the counterexample needs D-03 to hold, and "shows why" implies a mechanism the paper itself lists as unexplained; the thermal conductivity part is analogy. The review credits the tunneling part in the strongest reading | none |
| D-10 | "Intrinsic" qualifies only "full gap"; "with finite in-gap spectral weight" describes the observation. | yes, in D-10's strongest reading and synthesis 3.2: under this reading "intrinsic" for the full gap still depends on D-03 and on the bulk literature, and the title's ambiguity remains | none |
| Selectivity (B-03, D-05) | Bulk probes already exclude nodes; STM adds local evidence. | yes: D-05 is Supported on that basis; the point is kept as a limitation to be stated | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-03 was marked headline although its quantitative content (fivefold, 1 nm) is not in the abstract | headline set to no, with reason | 02_claims_registry.md, claims.json | C-03 | no |
| 2 | Group D summary count wrong (5 vs 6 Supported) | corrected | 03_scrutiny/group_D.md | none | no |
| 3 | Registry status note said 44 claims | corrected to 45 | 02_claims_registry.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error. (No source was marked as an error.)

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-014 ([22], Mu et al.) and C-015 ([23], Duan et al.), both cited only within F-01 ("Several bulk probes support a nodeless gap"), whose verdict rests on the four confirmed sources C-003, C-010, C-011 and C-012.
