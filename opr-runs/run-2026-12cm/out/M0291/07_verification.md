# Verification log

Done in a fresh context: yes
Web access: yes (shell APIs and WebFetch; several publisher hosts refused or unreachable)

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Miao et al. 2024 | abstract | could not open | — | stays unverified; H-03 stays Cannot Evaluate |
| C-011 | Wang et al. 2021 | abstract | could not open | — | stays unverified; B-07 stays Cannot Evaluate |
| C-012 | Newbury and Ritchie 2015 | abstract | error | unsupported | "standards" wording removed (A-02, methods Topic 1); peak fitting of the Mo/S overlap is supported |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-013 (9 sources). Records looked up for all 12 with verify_citations.py: all match. C-013 has a 2022 Author Correction (doi:10.1038/s41928-022-00839-2) that could not be read. C-010 is not used.

Re-read in this phase: C-002, C-003, C-006 (PMC pages); C-001, C-007, C-008, C-013 (saved arXiv texts, quotation matched); C-004, C-005, C-011, C-012 (OpenAlex abstracts).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, I-1 | triangle ±90° ratio "about 2.4" | 2.4 | 8900/3700 = 2.41; E2g 2600/1100 = 2.36 | yes |
| D-02 | crossed swings 14% and 18% | 13.8%, 18% | 2000/14500; 1400/7700 | yes |
| D-01 | reference A1g varies about 20% | 24% | (8200-6400)/7600 | yes, "about" |
| E-05 | local slopes give 33, 85, 86 meV | 32.9, 85.3, 86.4 | σ = FWHM/2.355; slope (E0-1.675)/σ² minus 2/1.675 | yes; "matching" softened (69±14 is 1.2 errors from 86) |
| G-04 | 10.2% and 16.4% | 10.17%, 16.43% | 5×1.14170/56.124; 5×0.12093/3.680 | yes |
| G-04, I-6 | 0.5% of 50 pA cancels the difference | 0.25 against 0.23 pA | 0.005×50; (0.164-0.102)×3.68 | yes |
| G-04 | averaged gate current rises 30-55 pA | about 33-60 pA | mean of forward and backward branches, Fig. S9 | yes within reading error |
| E-01 | areas 713, 130, 49; ratio 14.5 | same | sums of Table S1 | yes |
| E-02 | B/A 1.10, 1.89 | 1.10, 1.89 | 285.61/259.79; 66.12/34.94 | yes |
| G-01, G-02 | ratio 15.1; 0.558 not 0.556 | same | 0.55753/0.03684 | yes |
| E-07 | 1 µm would give 25 times the density | 25 | (5/1)² | yes |

Figures looked at again: Fig. 4 (all panels), Fig. 2a, Figs. S8, S9. One extraction value was wrong: tricorn forward gate current at 0 V is about 14 pA, not 25; no finding depends on it.

## 3. Quotations

All 44 claim texts were matched with build_claims.py: 32 exact, 9 as words only (numbers in those of B-03, B-05, B-06, D-02, D-03, H-01 checked by hand), 3 not found (B-02, B-08, E-02). The three span page breaks or symbols and were found verbatim by hand.

## 4. Consistency

claims.json was built from the blocks; synthesis Appendix A was updated for D-03 and E-05. No other difference was found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-04 | The triangle is not claimed anisotropic; star E2g/V3 close at ±90°, the reference E2g is flat, a 0° repeat was taken (SI S2.1) | partly; repeat had been missed | answered with evidence: repeats disagree; one star series; Critical kept | — |
| D-02 | E2g/V3 flat, A1g/LA(M) 90° are what Fig. 4 shows | yes | scatter of the flat bands added | — |
| D-03 | The pattern is plainly in Fig. 4h,j, in both channels and both modes, and closes | no | verdict raised from Unsupported to Partially Supported; Major kept | — |
| B-03 | The SI states that positions are spectral maxima; A1g does not move | yes | none | — |
| B-08 | V3 and E2g behave alike in Fig. 4, unlike VS2 rules | yes | none | — |
| E-05 | SI S3.3 defines Etail as broadening of the observed profile, not an Urbach energy | partly | answered; confidence High to Medium; Major kept, since a rise across morphologies is shown only from triangle to tricorn | — |
| F-02 | Arrows mark co-located features on the same scan areas | yes | none | — |
| F-03 | The wording is "suggesting" / "may", and atomic composition analysis is named as future work (Discussion p.14) | yes | none: headline claim holding only in narrower form is Major under the rubric | — |
| G-03 | The paper says the ratio is not an intrinsic conductivity ratio | partly | answered: abstract and conclusions attribute the reduction to V regardless | — |
| G-04 | The paper says polarity is not established and leakage may contribute | yes | none: the caveat does not cover the stated trend | — |
| H-01 | ToF-SIMS, EDS, Raman and DFT together point to Mo-V-S | yes | none | — |
| H-02 | V-induced quenching is established elsewhere (C-006, C-007) | yes | none: that supports V, not the structural changes, as cause | — |
| H-05 | Ref 9 reports the same sequence with rising V supply | yes (unverified source) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Review said no repeat was shown; SI S2.1 gives a repeated crossed reading | wording corrected; repeat scatter added as evidence | group_D, 05_methods, 00_extraction, synthesis | D-02, D-03, D-04 | no |
| 2 | D-03 judged the plotted pattern as not established at all | Partially Supported, narrower statement given | group_D, synthesis | D-03 | yes: Unsupported to Partially Supported |
| 3 | E-05 confidence High on a judgement experts might weigh differently | Medium; authors' reply added | group_E, synthesis | E-05 | no |
| 4 | C-012 credited with a standards requirement | removed | group_A, 05_methods | A-02 | no |
| 5 | Gate current at 0 V misread | 14 pA | 00_extraction | none | no |
| 6 | Refs 9 and 13 described as not read | "read in abstract only" | synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (Miao et al.): the edge-energy mechanism (H-03, Cannot Evaluate) and the precursor-series support for A-01 and H-05. C-011 (Wang et al.): whether 322 cm-1 is a VS2 value (B-07, Cannot Evaluate).
