# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Record lookup (`verify_citations.py`): 7 matches, 1 without an identifier (C-007). No record mismatch.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Irwin & Hilton 2005 | metadata | could not open | none | kept as unverified; no Critical or Major finding rests on it |
| C-007 | Weber et al. 2024 (ref. [5]) | none | could not open | none | kept as unverified; one further arXiv title query and one web search found no copy |

Valid: C-001, C-002, C-003, C-004, C-005, C-008 (6 sources). The recorded quotations, and the statements resting on C-001 to C-004, were compared with the downloaded source texts. One description of C-004 was wrong (correction 1); the source and its citation are sound, so it is not counted as a source error.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-05, I-5: share of excess power from aliasing | 0.8 (0.6-0.9) | 0.79 (0.59-0.90) | (310² − 155²)/(310² − 73²); pairs (178, 263) and (132, 357) | yes |
| C-04, I-4: loop gain at α = 540 and 100 | 40-100; 7-19 | 39-100; 7-19 | Pbath/(G Tc) = (1 − (0.3/0.51)ⁿ)/n = 0.266 (n = 3), 0.241 (n = 3.5); times load fraction 0.3-0.7 gives 0.072-0.186 | yes |
| D-02: folded noise at 13.7, 18.8, 27.4, 55 kHz | 334, 273, 214, 165 pA/√Hz | 334, 273, 214, 165 | rerun of the folding script on the digitised Fig. 2b curve | yes |
| D-02: fastest rate at 1.3 µs and 41 rows | 18.8 kHz, Nyquist about 9 kHz | 18.8 kHz; 9.4 kHz | 1/(41 × 1.3 µs) | yes |
| D-02 and former I-6: row time for 70 kHz sampling | 0.35 µs | 0.348 µs | 1/(70 kHz × 41) | yes |
| E-04, E-05: NET changes | 10.6%, 6.9% | 10.6%, 6.9% | 1 − 0.894; 1 − 0.931 (Fig. 4 points) | yes |
| C-01: factor over design | about 5 | 5.4 | 541/100 | yes |

Values read from Figs. 2a, 2b, 3 and 4 that the Critical and Major findings use were checked against the figure crops and agree within the stated reading error. The stated 10-30% agreement in Fig. 2b was too tight (correction 3).

## 3. Quotations

`build_claims.py` matched 29 of 32 claim texts exactly and one (A-02) as words only. B-01 and C-06 were not matched because of line-break hyphenation; all three were checked by hand and are verbatim. The quotations in the synthesis's issue texts agree with the paper.

## 4. Consistency

No verdict, severity or confidence differed between the scrutiny blocks, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the registry and blocks. "Blocked by" lines were used where a claim also fails on its own missing evidence (correction 4).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 (Critical) | Figs. 2-3 show excess noise that differs with bias and detector, and §4 and ref. [8] report large α | yes, I-1: no detector or group has both, so no narrower correlation is shown | none | — |
| C-01 | §4 reports representative α measurements and ref. [8] backs them | yes, I-2: no value in the paper; the companion preprint covers unreleased test devices only | none | — |
| C-02 | the inverted stack is the one with large α | partly | answered with evidence (non-inverse devices in the companion preprint are about as steep) | — |
| C-04, C-06 | peaking at 0.26 Rn and an order-of-magnitude L support the chain | yes, I-4 | none | — |
| C-05 | bias dependence and α together are independent support | yes: α is not shown and other mechanisms also depend on bias | none | — |
| B-05, B-06 | Fig. 2b prediction matches the multiplexed data | yes, I-5: part of the excess is in band before multiplexing; no NET budget | none | — |
| D-02 | "roll-off" means its corner, which the fastest rate about reaches; §5 and §6 state the benefit without this clause | partly | answered with evidence (Fig. 2a, 0.26 Rn, peak near 15 kHz), so verdict kept; confidence High to Medium; severity Major to Minor | §5, p. 7 ("reducing the amount of excess high-frequency detector noise that aliases", with the settling-time limit) and §6, p. 8, also §2, p. 5. The conclusion that faster multiplexing reduces aliasing (D-01) stands as written; only the abstract's explanatory clause needs correcting |
| D-04, E-06 | ref. [4] demonstrated the rate strategy; the 10% refers to the approaches available | yes, I-6 (formerly I-7) | none | — |
| E-02 | the NET gain implies better stability | yes: no stability or scatter data are shown | none | — |
| E-04 | "approximately 10%" covers both receivers and Fig. 4 gives the values | yes, I-8 (formerly I-9) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The review said the companion preprint calls neither stack "inverted". Its Sec. 2.1 and 2.2 are headed "Inverse Stack" and "Non-Inverse Stack" | Described correctly; added that the step-only non-inverse flavours (medians 502, 658) are about as steep as the inverted control (541) | ref_8.md, group_C.md, 06_synthesis.md | C-02 | no |
| 2 | D-02 rated Major although the conclusions state the benefit correctly; the "corner" reading of "roll-off" was not addressed | Severity Minor, confidence Medium, reply answered; issue I-6 moved to the minor list and later issues renumbered | group_D.md, 06_synthesis.md, claims.json | D-02 | no |
| 3 | Fig. 2b agreement stated as 10-30%; the data exceed the prediction by up to about 35% | "within about 35%" | group_B.md, 06_synthesis.md | B-04 | no |
| 4 | "Blocked by" set on claims that do not fail only because of another claim | Lines removed; dependencies remain in the registry | group_B.md to group_F.md, claims.json | B-03, C-02 to C-06, D-04, E-06, F-01 | no |
| 5 | A-01 to A-04 had no basis entry | Basis lines added | group_A.md, claims.json | A-01 to A-04 | no |
| 6 | D-02 gave only the 1.3 µs settling time; ref. [4] also says about 1 µs | Both given (Nyquist about 9-12 kHz) | group_D.md, 06_synthesis.md | D-02 | no |
| 7 | Broken sentence in I-1; "Lowest sampled point is 400 mK" in E-03 (300 mK was also sampled) | Reworded | 06_synthesis.md, group_E.md | C-03, E-03 | no |

Final sweep: after corrections, no source is marked as an error, and a search of the phase files found none of the replaced wording.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-006 (Irwin & Hilton 2005): standard TES expressions behind A-01 and A-02.
- C-007 (ref. [5]): the purpose of the inverted process (A-06, Cannot Evaluate) and its link to sharper transitions (C-02, Cannot Evaluate, Major). C-02's verdict records that the evidence is not available; it does not rest on anything the source says.
