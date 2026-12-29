# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-008 | Devi and Singh 2021 | metadata | could not open | none | stays unverified; B-10 does not rest on it; the moments are attributed to the paper's own statement |
| C-009 | van der Zaag et al. 1992 | abstract (states no result) | could not open | none | stays unverified; B-13 rests on C-010 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-010, C-011, C-012, C-013, C-014 (12 sources).

Records: `verify_citations.py` gave 14 matches of 14 (six titles with mathematical markup were reported as not comparable by title; first author and year agreed). Supporting quotations were found in the downloaded full text (C-001, C-002, C-004) or in the OpenAlex abstract (C-003, C-006, C-007, C-010 to C-014; C-005 after removing its LaTeX spacing). The reference-record check of Phase 1 (48 of 49) was not repeated.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-4: Tf inputs | ZF200 49.47–51.45 K; ZF500 37.18–40.25 K | 49.48–51.45; 37.16–40.21 K | marker positions in the PDF vector graphics, calibrated on the axis ticks; inset also viewed at 600 dpi | yes, within 0.05 K |
| C-04, I-4: ZF200 best fit | TSG 43 K, zν 15, residual 0.007 against 0.08 | 43.4 K, 14.8 from the hand readings; 45.2 K, 11.1, log10 τ0 = −12.55 from vector positions; rms 0.0067 against 0.072 at 48.6 K | grid over TSG, linear least squares of log10(1/f) on log10[(Tf − TSG)/TSG] | partly: corrected to 45 K, 11 |
| C-04, I-4: ZF200 noise range | 19–48 K (±0.1 K, central 68%) | ±0.05 K: about 40–47 K; ±0.1 K: below the grid's lower end to 48 K | 600 Monte Carlo refits each | no lower bound at ±0.1 K: corrected |
| C-04: ZF500 | 33–36 K, zν 3–8 | 33.4–36.0 K, zν 3.2–6.9 | same | yes |
| C-04: fit at Table I TSG | zν 3.6, 5.4 | 3.64, 5.37 | TSG fixed | yes |
| E-01: Arrhenius τ0 | 1e-49, 1e-25 s | 1.4e-49, 2.5e-25 s | ln τ against 1/Tf | yes |
| C-03: shift parameter | 0.022, 0.045 (ln: 0.010, 0.020) | 0.0217, 0.045 (0.0095, 0.020) | ΔTf/(Tf Δlog10 f) | yes |
| B-10, I-3: particle moment | 512 f.u., 545 µB; 3.6 nm; ZF500 about 28,000 µB | 512 f.u., 543 µB; 3.6 nm; 28,200 µB | V(f.u.) = a³/8; Ms = M(5 T)/L(mB/kT) = 1.06 and 0.81 µB | yes |
| B-08: M(5 T), 200 to 300 K | 1.5 to 0.8; 0.82 to 0.39 µB | same | Fig. 2c,d viewed | yes |
| E-01, I-1: FC/ZFC split | about 33 K, 20 K | about 33–37 K, 20–22 K | Fig. 1 viewed at 900 dpi | yes, within the stated ±3 K |
| D-05: canting angles | 50.7°, 46.4° | same | Fig. 5b viewed | yes |
| B-04, I-2 | 4.1 and 4.0 µB; 29% | 4.1, 4.0; 29% | 10(1−x); 2.2/1.7 | yes |

## 3. Quotations

All 38 claim texts were compared by `build_claims.py`: 28 exact, 7 as words only, 3 not found (B-05, D-02, D-07). The three were checked by hand on the page images and extracted text (Sec. III, Sec. III, Fig. 5 caption): the wording is the paper's; the mismatch comes from formulae and symbols. E-03's location "Sec. III/IV" was corrected to Sec. IV. The other words-only matches (A-01, B-08, B-12, C-04, D-04, D-05, E-06) differ by symbols and numbers in extraction.

## 4. Consistency

Before this phase's changes, no claim differed between scrutiny block, synthesis table and `claims.json`. After them, `claims.json` was rebuilt from the blocks and the synthesis table updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-04 | The disorder comparison is with ZF1300, where disorder has diminished | yes: the narrower form is the comparison with ZF1300; the sentence also covers ZF200 against ZF500 | none | — |
| B-06 | The sentence speaks only of particle-volume blocking, which the data contradict | no | verdict raised to Supported, severity removed | Sec. III: the sentence names "blocking temperatures proportional to the particle volume", and later assigns the moments to "entities within the particles"; the claim holds as worded |
| B-08 | Only "standard" superparamagnetism is said to be contradicted | yes: the abstract uses the H/T analysis against a superparamagnetic origin, and a temperature-dependent moment would give the same non-collapse | none | — |
| B-10 | Similar moments were acknowledged as reported before; the argument also rests on the size trend | no | severity lowered to Minor | Sec. III, "Previous studies on ZnFe2O4 have nevertheless reported m values of the same order of magnitude"; the departure from whole-particle behaviour stands on B-06 and B-11 |
| B-11 | "Conventional" means one moment per particle, growing with its volume | no | verdict raised to Supported, severity removed | Sec. III, the sentence itself and "entities within the particles"; a falling moment does contradict that model |
| C-01 | Sec. III attributes the behaviour to collective relaxation of interacting particles | partly | severity lowered to Minor; verdict kept for "clearly" | Sec. III, "As an alternative means to describe magnetic dynamics … strongly interacting systems"; the spin-glass conclusion is judged at E-01 |
| C-04 | Fig. 4b shows linear fits with zν in the usual range | yes: at 48.6 K the ZF200 points fit ten times worse than at 45 K, and no errors are given | numbers corrected; severity kept | — |
| D-05 | Competing interactions act on every spin, and [22, 23] support freezing | yes: nothing separates core from surface | none | — |
| D-08 | "Varying inversion" refers to low against high calcination | yes: the paragraph is about the samples in the spin-glass region, where x is 0.59 and 0.60 | none | — |
| E-01 | "Spin glass behaviour" includes collective freezing of interacting moments; the frequency shift excludes independent particles | yes: that part is granted; the H/T half and a spin glass proper are not shown | none (headline claim, narrowed: Major) | — |
| E-02 | "Linked" asserts only association, and ZF1300 has bulk TN | yes: size changes together with inversion and ZF1300's x is not measured | none | — |
| E-03 | The ground state is glassy at 4 and 17 nm with equal x, and size-independent | yes: that narrower form is granted, so not Critical; Tf, m and M differ at equal x | none | — |
| E-04 | The claim says "spin glass characteristics" and states its caveat | no: the objection asked more than the wording claims, and E-05 with like wording was Supported | verdict raised to Supported, severity removed | Abstract, "characteristics" and the caveat on residual superparamagnetism; frequency shift (Sec. III) excludes dynamics set by independent blocking |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-06 judged against a broader claim than written | Supported, Medium confidence | group_B, synthesis, claims, ref_13, methods | B-06 | yes, from Partially Supported (Major) |
| 2 | Same for B-11 | Supported, Medium confidence | same | B-11 | yes, from Partially Supported (Major) |
| 3 | Same for E-04 | Supported | group_E, synthesis, claims, methods | E-04 | yes, from Partially Supported (Major) |
| 4 | B-10 severity too high | Minor; I-3 rewritten around B-08 | group_B, synthesis, claims | B-10 | severity only |
| 5 | C-01 severity too high | Minor; removed from I-1 | group_C, synthesis, claims | C-01 | severity only |
| 6 | ZF200 fit values and noise range | 45 K, zν 11, τ0 below 1e-12 s; ranges restated | group_C, synthesis | C-04 | no |
| 7 | C-05 said Jönsson gives the particle time as far longer than 1e-13 s | wording matched to the source | group_C | C-05 | no |
| 8 | C-004 listed as used for B-10, where it is not cited | list corrected | citations, ref_13 | B-10 | no |
| 9 | E-03 location | Sec. IV | registry, group_E | E-03 | no |
| 10 | Wording in Phase 5 (frequency shift; "No verdict changed") and a stray sentence in synthesis section 8 | fixed | methods, synthesis | — | no |

No source was marked as an error, so none needed to be swept from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 ([41]): the 530–739 µB values, reported only as the paper's own statement (B-10). C-009 ([4]): only the remark in B-13 that its abstract states no result. No Critical or Major finding rests on either. Books [6], [44], [51], [53] were not read.
