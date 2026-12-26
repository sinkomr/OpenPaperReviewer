# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Younus et al. 2024 (ref 51) | none | could not open | | keep as unverified; only F-05 (Cannot Evaluate, Minor) names it |
| C-008 | Ma et al. 2025 (ref 23) | none | could not open (retried; publisher HTTP 503) | | keep as unverified; no verdict rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources). `verify_citations.py`: 8 of 8 records match (C-005 and C-006 titles compared by hand; they agree). The quotations for C-001 to C-006 were found in the text of the arXiv copies (two-column layout and symbols needed a second extraction). One wording limit was added: ref 37 shows evenness in field only within 1 mT.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | η = 4.9 % | 4.86 % | (3.67−3.33)/7.00 | yes |
| B-02 | about 30 cycles in 1 h; 100 need 3.5 h | 28.8; 12 500 s | 3600×0.008; 100/0.008 | yes |
| C-03, I-2 | splits 0.05 mA at 3.7 and 7.2 GPa, 0.09 at 6.3 | same | 4.23−4.18; 3.50−3.45; 3.82−3.73; Fig. 2A image viewed | yes |
| H-01, I-2 | manual loads at most 1.2 %; after warm-ups 3 % or more | 0.6, −0.4, 1.2, 0.7; 5.0, 3.0, 5.1, 3.3 | ΔIc/(Ic+ + \|Ic−\|) from the read values | yes, within reading uncertainty |
| D-08 | unequal part 30-50 % of even part | 31 %, 52 % | ±50 Oe: 0.025/0.080; ±100 Oe: 0.017/0.033; Fig. 3D image viewed | yes (about) |
| D-04 | η about 3.0 % in Fig. 2A at 7.6 GPa | 2.95 % | 0.21/7.13 | yes |
| E-02, I-4 | about 2 K | 1.7-2 K | Fig. 3B: Ic 3.57 (1.6 K), 3.39 (3.4 K), 3.20 (4.0 K) | yes, if the weak spot is at bath temperature; condition added |

## 3. Quotations

All 53 claim texts were compared with the paper by `build_claims.py`: 44 exact, 9 not matched (C-04, C-05, C-06, C-07, C-11, D-04, D-09, G-06, G-08). All 9 were checked by eye against the text extraction, where caption and column lines interleave or symbols differ; each is verbatim and correctly located. C-04 is verbatim, but the quotation omits the sentence's opening qualifier, "Following the onset of the pressure-induced SDE" (see Corrections).

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the corrections; `claims.json` was rebuilt from the blocks.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| G-01 (Critical) | The claim is absence of *explicit* breaking; p. 6 defines implicit breaking and allows it or a non-equilibrium drive, so the alternatives the review raised are not explicit breaking | no; the review judged "time reversal is unbroken" | verdict lowered to Partially Supported, severity to Major, confidence to Medium | p. 6 (definition and requirement on q3) and p. 2 ("might be preserved"). What survives: the dominant asymmetry is not one the applied field reverses |
| G-03 (Critical) | "Paradigm" means breaking by a field or ferromagnet (p. 6), and neither is present | partly | answered with evidence; severity kept; confidence to Medium, since the reading of "paradigm" is a judgement | p. 2 already lists diodes without either; p. 6 model stays within the requirement |
| A-03 | Branch overlap is the stated test, and Device 5 lead swap (p. 5) excludes artefacts | yes (A-03, E-02) | none | — |
| C-03 | The 3.7 GPa split does not persist at 5.0 and 5.9 GPa; the sustained split starts at 6.3 GPa | no | verdict lowered from Contradicted to Partially Supported; confidence to Medium; severity Major kept, since "pressure-induced" leans on the onset | Fig. 2A (5.0 and 5.9 GPa traces) and p. 4; the 3.7 GPa split keeps the onset from being sharp |
| D-08 | The text calls the dependence symmetric (p. 5); the unequal part may be a field offset | yes | none | — |
| E-01, E-03 | The controls and other devices are in Figs. S6-S10 | yes (not supplied) | none | — |
| E-02 | The lead swap reverses polarity, and a 2 K Peltier difference is implausible | yes; temperature condition added to the estimate | none | — |
| F-02 | Low-pressure null and onset are shown in Fig. S11 (p. 5) | yes | none | — |
| F-03 | Fig. S11 holds the onset data | yes (not supplied) | none | — |
| F-10 | The lobes are unequal, so three-fold symmetry is broken; C1v (p. 6) is a polar group | no | verdict lowered to Partially Supported, confidence to Medium; severity Major kept, since no net polarization is measured and F-11 and the model use it | Fig. 4A (11.9, 15.9 GPa) and p. 6. What survives: a polar axis is symmetry-allowed |
| F-11 | Fig. S12 shows the alignment | yes (not supplied) | none | — |
| G-02 | No field and no ferromagnet is used | yes (strongest reading) | none | — |
| G-05 | The model is offered as a basic mechanism, with its microscopic origin left open (p. 6) | yes; that caveat does not cover the absent comparison with data | none | — |
| H-01 | Stress and thermal effects are acknowledged (p. 4); other devices are in the supplement | yes | none | — |
| H-03 | The claim is prospective | yes; control is still not shown | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | G-01 was judged as a stronger claim than written | re-judged under the paper's definition of explicit breaking; I-1, summary and assessment table rewritten | group_G, 06 | G-01 | yes: Unsupported/Critical/High to Partially Supported/Major/Medium |
| 2 | G-01 said an unswitched linearly coupled moment "would also give an even response", which does not follow | replaced by "is not excluded" | group_G | G-01 | with #1 |
| 3 | G-03 did not answer the narrower-paradigm reply | answered | group_G, 06, 05 | G-03 | confidence High to Medium |
| 4 | C-04 ignored the sentence's opening qualifier "Following the onset of the pressure-induced SDE" | re-judged from the stated onset | group_C, 06 | C-04 | yes: Partially Supported/Minor to Supported/none (confidence High) |
| 5 | C-03 called Contradicted although its own alternative allowed the 3.7 GPa split to be scatter | re-judged | group_C, 06 | C-03 | yes: Contradicted to Partially Supported; High to Medium |
| 6 | F-10 did not weigh the unequal SHG lobes | re-judged | group_F, 06 | F-10 | yes: Unsupported to Partially Supported; High to Medium |
| 7 | 2 K estimate lacked its condition | condition added | group_E, 06 | E-02 | no |
| 8 | Ref 37's field evenness stated without its 1 mT range | range added | group_G, group_E, 05 | G-02, E-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (ref 51), behind F-05 (Cannot Evaluate) and the reference note; C-008 (ref 23), behind the H-02 note that it was not read. No Critical or Major finding rests on either.
