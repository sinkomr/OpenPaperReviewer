# Verification log

Done in a fresh context: no. No sub-agent tool was available in this run, so the whole method, Phase 7 included, was run by one agent (allowed by SKILL.md). The checks below were made against the paper and the sources themselves, not from memory of the earlier phases, but a reader should know the checker is the author of the review.
Web access: yes

Run history: this is a resumed run. The first attempt was interrupted by a usage limit after Phase 0 was written (run.json, prompt.md and 00_extraction.md complete; checklist cards were being read for Phase 1, and nothing of Phase 1 had been written). On resumption the Phase 0 files were checked and found complete, and the run continued from Phase 1. Nothing was redone or lost.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Jeon et al., Nat. Mater. 20, 1358 (2021) | metadata | could not open (not attempted beyond the record) | n/a | kept as unverified; no verdict rests on it (D-02 is judged on Fig. 3b) |
| C-013 | Tinkham, Introduction to Superconductivity (1996) | none | could not open (book) | n/a | kept as unverified checklist benchmark; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (abstract), C-008, C-009, C-010, C-012 (abstract) (11 sources). Every record was rechecked with `scripts/verify_citations.py` on `citations.json`: 12 matches, 1 without identifier (C-013). Each supporting quotation was compared against the downloaded text or abstract. Each source's use in the review was rechecked against what it reports (04_references/).

## 2. Numbers

Φ0 = h/2e = 2.068 × 10^-15 Wb; ħ = 1.0546 × 10^-34 J s.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 | Φ0/0.25 T = 0.83 × 10^-10 cm²; ~4 nm over 2 µm | 8.27 × 10^-11 cm²; 4.1 nm | 2.068e-15/0.25 = 8.27e-15 m²; /2e-6 m | yes |
| C-04, C-05 | Φ0/0.09 T = 2.3 × 10^-10 cm²; 11.5 nm | 2.30 × 10^-10 cm²; 11.5 nm | 2.068e-15/0.09; /2e-6 | yes |
| E-01, B-08 | uniform-junction period ≈ 0.1 mT | 0.103 mT | 2.068e-15/(10e-6 × 2e-6) | yes |
| B-10, C-03 | central-lobe reading 0.85 T gives ~1.2 nm; field along current gives <1 nm | 1.22 nm; 0.83 nm | 2.068e-15/0.85/2e-6; 2.068e-15/0.25/10e-6 | yes |
| B-10 | magnetic length at 0.25 T ≈ 90 nm | 91 nm | sqrt(2.068e-15/0.25) | yes |
| E-01 | channel width ≈ 2 nm from 0.5 T envelope | 2.07 nm | 2.068e-15/(0.5 × 2e-6) | yes |
| B-01 | eIcRn ≈ 1.5-1.8 mV | 1.71 mV (0.19 mA × 9 Ω); 1.44-1.6 mV (0.08 mA × 18-20 Ω) | values read from Fig. 3a, 3b | yes |
| B-01 | Δ ≈ 1.4 meV for Tc = 9 K | 1.37 meV | 1.764 × 8.617e-5 eV/K × 9 K | yes |
| B-01, Topic 5 | D ≈ 8000 cm²/s needed | 8.4 × 10^3 cm²/s | E_Th = 1.5 meV/10.82; D = E_Th L²/ħ | yes |
| A-02 | ≈0.02 emu/g | 0.022 emu/g | 100 µemu / 4.55 mg | yes |
| E-08 | device flake ≈ 0.1 µg | 0.1 µg | 100 µm × 100 µm × 2 µm × 5 g/cm³ | yes after correction (was "0.1 mg"; see §6) |

## 3. Quotations

All 39 claim texts in `claims.json` were compared programmatically with a reading-order text extraction of the PDF (normalizing hyphenation, ligatures and symbols). 38 matched on the first pass; A-02 contained an extra "the" ("confirm the full ferrimagnetic compensation"), picked up from the adjacent column of the layout-mode text. Corrected in the registry, group_A.md and claims.json. Locations were checked by eye against the rendered pages. Short phrases quoted from the paper inside scrutiny blocks ("perfectly stable", "stable in subsequent cooling cycles", "critical current minimum at zero applied field", "Nb-CrSb-Nb") were found in the paper.

## 4. Consistency

`claims.json` is generated from the verdict lines of the Phase 3 files. The synthesis Appendix A is generated from `claims.json`, so verdict, severity and confidence agree by construction. The headline table (synthesis §9) was compared by hand with the verdicts and agrees. The group summaries were recounted and agree.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| E-07 (Critical) | Anisotropy, a ~10 nm channel spacing, long-range supercurrent and magnetization together point to domain walls, and the pressing method gives transparent contacts in many materials. | yes, E-07 and E-01: the nm-scale paths are accepted. The pressing method's record in other materials does not show uniform contact here. The tesla-scale envelope itself shows non-uniform current, and nothing distinguishes walls from contact filaments | none |
| B-07 | The authors did check the repeatability and report it. | yes: the verdict is Unsupported (not Contradicted) because no numbers are shown | none |
| B-08, D-03 | Fluctuations are stable, so they are field-controlled; Nb is s-wave. | yes: undersampling and lead vortices give stable, field-dependent scatter too; no sweep-direction test | none |
| B-10 | "Fraunhofer-like" is meant loosely: a central peak with side lobes. | yes: Partially Supported accepts the narrower reading; the problems are the 0.25 T period and the abstract's "standard" | none |
| C-01 | The inset shows linear B(N) for both orientations. | yes: the minima come from an unstated smoothing; no uncertainty | none |
| C-03 | Any reading gives nm thickness. | yes: the review agrees (Partially Supported), noting the face-contact geometry | none |
| C-05 | Ref 70 shows AFM domains can be small. | yes: ref 70 gives no ~10 nm size; its examples are mostly micron-scale | none |
| D-01 | Equal suppression fields in both orientations show the leads do not dominate. | yes: equal end-point fields say nothing about pattern shape at low perpendicular field | none |
| D-04 | Ti2MnAl is a low-carrier spin-gapless semiconductor, so D is small and ξ << L. | partly: plausible, but not measured. The cited ref 69 shows long junctions still carry supercurrent, and the large IcRn points the other way | none; confidence Medium |
| D-05 | The effects disappear above the Ti2MnAl-specific scale of 3.4 K. | yes: that shows the supercurrent passes through Ti2MnAl (accepted); it does not isolate which property shapes Ic(B) | none |
| A-02 | A tiny, linear M(H) up to 15 kOe shows compensation. | yes: accepted as near-compensation; "full" is not quantified and not measured at transport temperatures | none |
| A-04, E-08 | The loop appears only at one angle, so it is not an artefact. | yes: A-03 accepts the observation for that reason; the domain-wall interpretation is still untested and measured on other flakes at 80-150 K | none |
| E-01, E-03, F-04 | As E-07. | yes | none |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-02 claim text had an extra word ("the") | Text made verbatim | 02_claims_registry.md, 03_scrutiny/group_A.md, claims.json | A-02 | no |
| 2 | E-08 gave the device-flake mass as "of order 0.1 mg or less" | Recomputed as about 0.1 µg | 03_scrutiny/group_E.md | E-08 | no |
| 3 | Statements about refs 24/25, 60-62 and 28/67 in Phase 3 initially read as if checked | Ref 24 abstract opened (C-012); the others are marked as not opened, with no verdict resting on them | 03_scrutiny/group_B.md, group_D.md, group_E.md | B-08, D-02, E-01 | no |
| 4 | Claim count in the registry header said 33 | Corrected to 39 | 02_claims_registry.md | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (no source was found in error).

No tier, verdict or severity was changed to satisfy the validator.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref 28, Jeon et al. 2021) is named only as the paper's support for its Nb-short argument in D-02, and the D-02 verdict rests on Fig. 3b instead. C-013 (Tinkham textbook) is named as an ad hoc checklist benchmark for P-24/P-25, and no verdict rests on it. C-007 and C-012 were read as abstracts only.
