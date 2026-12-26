# Verification log

Done in a fresh context: yes
Web access: yes (some hosts blocked by the network policy)

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | Powers [36], unpublished talk | none | could not open | none | kept as unverified; no verdict or severity rests on its content |

Valid: C-001 to C-009 (9 sources). Quotations were matched against the copies downloaded in this run; the C-004 abstract was fetched again from OpenAlex.

Record lookup: C-004, C-005, C-007, C-008, C-009 match. C-003 matched against its journal DOI (the arXiv record is dated 2022, the published article 2023). Crossref has no record for the JACoW DOIs of C-001, C-002 and C-006; their title pages were read in the downloaded papers.

[25] (an unpublished talk) is named in the synthesis only as not opened; the review relies on nothing in it. The F-01 literature search has no table entry; it was not repeated, and F-01 stays Cannot Evaluate with Low confidence.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-07, I-1: Rs,min | 0.62 nΩ | 0.619 nΩ | 2 × 1401 × 1.579e-12 × 1.4e-5 / 1e-4 | yes |
| E-07, I-1: heater power and r | 9.8 mW; 0.9986 | 9.80 mW; 0.99857 | 50 × (1.4e-5 / (2 × 50 × 1e-5))²; 1 − 0.014/9.8 | yes |
| E-07: 95% value with 0.5% | about 6 nΩ | 6.0 nΩ | Eq. 24 and Eq. 30 | yes |
| E-07: 95% value with Table IV | not stated | 4.4 nΩ as printed; 0.66 nΩ if offset is 8.4 μA | u(I) = (300e-6 I + offset)/√3 at I = 14 mA | added |
| E-07: with 1.4 mK | about 1.8 nΩ | 1.73 nΩ | 28 mW/K × 1.4 mK in Eq. 29 | corrected to 1.7 |
| E-01 | 8.3% | 8.28% | ½√(15² + 7²) | yes |
| E-02 | 17.9% | 17.9% | √(16.6² + (0.5 √1.81 / 0.1)²) | yes |
| E-02: P1 at 5 mT, 4 K | r 0.993; about 100% | r 0.9931; 102% | ΔP = 26e-9 × 2.5e-5 / 4.43e-9; PDC1 = 21 mW from FIG 9 | yes |
| I-3 table | differences up to about 50% | 23–53% | ratios of the tabulated values; figures looked at again | yes |
| D-02, I-4 | 15.8, 17.3, 17.5 K; about 9–19 K | same; 9.1–18.6 K | refit script rerun | yes |
| D-02, D-04 means | 17.0 K, 37.2 K; 9.5%, 7.6% | 16.97, 37.23; 9.5%, 7.6% | arithmetic | yes |
| C-02, C-03 | 14.1 MV/m; 0.15 W | 14.1; 0.147 W | 60/4.26; 181e-9 × 3.6e-3 / 4.43e-9 | yes |

## 3. Quotations

All 35 claim texts were matched by script against the extracted text: 30 exactly, 2 as words only (B-01, E-02), 3 not found (C-01, E-05, F-02). All five were checked by hand against the text; they differ only by line breaks, hyphenation and symbols.

## 4. Consistency

`claims.json` was built from the registry and the blocks by script; no mismatch with the synthesis table remains after the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The budget is set by the whole assembly, which the paper says; the limits come from measured heater data | no | severity lowered, Major to Minor | Sec. III B, p. 7 ("including the substrate material, geometry, interfaces, and mounting conditions") and Eq. 25, p. 13: field limits rest on measured responses, so conclusions stand once the explanation is corrected |
| C-01 | Two samples cross-check each other; FIG 13 and 14 may be different runs | yes (different samples; no difference stated) | none | — |
| C-07 | The heater reached 9 K, near the Tc of Nb | no | answered in the block; confidence High to Medium | — |
| D-08 | "Additional" validation of the temperature dependence only | yes | none | — |
| D-09 | Gaps agree with literature and single cells within errors | yes | none | — |
| E-01 | 8.3% refers to the adjusted couplers (p. 11–12) | yes; abstract and Table V carry no caveat | 400 MHz bars added to the evidence | — |
| E-02 | 18% covers instrument terms under stated inputs | yes | 400 MHz bars added to the evidence | — |
| E-06 | The method is stated and inputs can be looked up | yes (floor, Qk and formula absent) | none | — |
| E-07 | 0.5% is conservative; Table IV values are smaller; DC errors correlate | partly | answered with evidence | — |
| F-02 | A first uncertainty estimate on a working platform | yes | none | — |

E-03 (Contradicted, Minor): the text may mean values calculated from Eq. 24, so confidence went from High to Medium.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-02 rated Major although no conclusion depends on the explanation | Minor; moved from Main problems to Minor points; later issues renumbered | group_B, synthesis | B-02 | no |
| 2 | "FIG 20 equals Rs,min" was stated generally; the 400 MHz panel is well above it at low field | limited to 10 mT, 2 K and the difference noted | group_E, synthesis | E-07 | no |
| 3 | E-07 did not consider Table IV | 4.4 nΩ as printed, and the reading under which the claim would hold, added | group_E, synthesis | E-07 | no |
| 4 | JN1 400 MHz bars above 8.3% and 18% were not mentioned | added | group_E, synthesis | E-01, E-02 | no |
| 5 | 1.8 nΩ rounding | 1.7 nΩ | group_E | E-07 | no |
| 6 | E-03 omitted the 42% bars at 806 MHz from its summary; confidence too high | summary and confidence changed | group_E, synthesis | E-03 | no |
| 7 | C-07 reply not addressed | defence added; confidence Medium | group_C, synthesis | C-07 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (Powers [36]), the source the paper gives for the 7% RF-power uncertainty. The review says only that it was not read (E-01, E-02).
