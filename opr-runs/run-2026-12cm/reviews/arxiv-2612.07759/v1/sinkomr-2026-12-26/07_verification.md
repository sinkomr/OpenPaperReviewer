# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records: all 11 entries match their DOI records (verify_citations.py).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Brodie et al. 2022 [15] | abstract | could not open | — | stays unverified; the saved page is a script check |
| C-007 | Naftaly and Miles 2007 [14] | abstract | could not open | — | stays unverified |
| C-008 | Zhai et al. 2022 [16] | none | could not open | — | stays unverified; B-04 rests on the paper's own Table 2 |
| C-009 | Strom et al. 1974 [17] | metadata | could not open | — | stays unverified |
| C-011 | Neu and Schmuttenmaer 2018 | metadata | could not open | — | stays unverified; labelled judgement in the checklist |

Valid: C-001, C-002, C-003, C-004, C-005, C-010 (6 sources). Quotations of C-001, C-002, C-003 and C-010 were matched against the saved full texts (C-001 apart from spacing inside brackets); those of C-004 and C-005 against the OpenAlex abstracts, fetched again. For C-005 the publisher copy, listed as open access, returned HTTP 403, and DOAJ is blocked in this session.

## 2. Numbers

Curve values were re-extracted from the vector paths with the review's script; they reproduce the values quoted.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01, I-1 | 101 µm | 101 µm | 0.300 / (25 × 1.19) cm | yes |
| A-01, I-1 | 125, 70, 35 µm; ratio 3.6 | 125.1, 69.7, 34.7; 3.6 | (n−1)d | yes |
| B-02 | 132 and 66 µm restore n = 1.53 | 131.5, 65.5 | 0.34×205/0.53; 0.28×124/0.53 | yes |
| B-02, I-1 | voids 32%, 43% | 32%, 43% | Lorentz–Lorenz ratios 0.679, 0.568 | yes |
| C-06, I-2 | κ/(n−1) at 3 THz 0.101, 0.139, 0.132 | same | curves | yes |
| C-06, I-2 | about 41 cm−1 | 41.5 | 61 × 0.68 | yes |
| C-01, I-4 | α(10 wt%) below pristine 1.10–1.70 THz | same | curve crossings | yes |
| B-04 | α of [16] ≈ 7.5 cm−1; 2.5 and 22 at 0.5 and 2 THz | 7.48; 2.56, 21.96 | α = 4πνκ/c from ε1, tan δ | yes |
| D-01 | β by window | same; 1.0–2.0 THz (1.44, 0.73) was missing | refit of Fig. 4(c) | corrected |
| A-02 | κ error 0.018, 0.012 | 0.018, 0.012 | r²c/(2πνd) | yes |
| A-03 | tan δ errors overstated 2.5–3 times | 2.6–3.1 | (δd/d)/n | yes |
| C-03 | within about 0.012 | 0.017 at 2 THz | 0.076 − 0.059 | corrected |
| Sec. 2, methods | transmittance reproduced to 0.001 | 0.003 (10 wt%, 1 THz) | 0.775 − 0.772 | corrected |
| D-04 | 1.91, 1.17 | 1.91, 1.17 | two-point exponents | yes |

## 3. Quotations

All 28 claim texts were matched with build_claims.py: 27 exactly; D-06 with numbers and symbols ignored (a page number falls inside the passage, p.11–12), checked by hand and verbatim.

## 4. Consistency

claims.json was built from the registry and the blocks; the synthesis table was updated with the same changes. The headline-claim list in 00_extraction.md used wrong ids (B-04, B-05, B-06, C-05 for B-01, B-02, B-03, C-06).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-01 | Read at the probed centre; pristine n matches bulk PMMA | no | answered: supports the pristine thickness only | — |
| B-02 | Same; a 20 µm error cannot restore n | partly | answered in block | — |
| B-03 | Differences far exceed the stated bands | yes, block and I-1 (only thickness scatter evaluated) | none | — |
| C-01 | Per unit optical path the increase holds throughout | no | answered in block and I-4: the claim is stated for α and κ | — |
| C-02 | Table 2's 0.12(2) spans the figure's 0.10; the rise holds either way | no | verdict Partially Supported → Supported, Major removed, confidence High → Medium | Table 2, p.9, gives the claimed values with an uncertainty that covers Fig. 4(b); the rise and its order are unchanged. The mismatch is kept as a Minor point in Sec. 4 of the synthesis |
| C-06 | The band stands out less in the doped spectra, in κ/(n−1) too | no | answered in block and I-2; 1 wt% overlap added | — |
| D-01 | β is stated to be effective for 0.5–2.5 THz and to depend on the range | no | verdict Partially Supported → Supported, Major removed, confidence High → Medium | Sec. 3.2, p.11: "β should be regarded as an effective exponent for this range"; the values reproduce and the exponent is lower in every window, so the conclusion stands. Window spread kept as a Minor point |
| D-06 | 1 wt% of additive cannot by itself give so large an excess | no | answered in block and I-3; verdict kept | — |
| E-01 | The claim is hedged ("suggest") and structural causes are listed as possibilities (p.8) | yes (hedge noted) | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | C-02 rated Major for a table–figure mismatch | see Sec. 5 | group_C, synthesis, claims.json | C-02 | yes |
| 2 | D-01 rated Major against a limit the paper states | see Sec. 5 | group_D, synthesis, claims.json | D-01 | yes |
| 3 | C-03 summary said "within 0.012" | 0.017 | group_C | C-03 | no |
| 4 | Transmittance agreement said 0.001 | 0.003 | synthesis, methods | B-01 | no |
| 5 | B-01 block attached a PMMA index to an abstract that does not give it | reworded: the value is the paper's transcription of [19] | group_B | B-01 | no |
| 6 | [36] listed as fully supporting; its card says in part | synthesis corrected | synthesis | — | no |
| 7 | Wrong claim ids in the extraction | corrected | 00_extraction | — | no |
| 8 | Authors' replies missing for Major findings | added | group_A, B, C, D; synthesis | A-01, B-02, C-01, C-06, D-06 | no |
| 9 | C-006 title shortened; C-005 note incomplete | completed | citations.json | — | no |

Final sweep: no source was found in error, so none had to be removed from the phase files.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: [15] (A-02 literature note; values in Table 2), [14] (D-04, Table 2 values), [16] (B-04, which uses the paper's own transcription; D-04), [17] (D-01 and D-04 background), Neu and Schmuttenmaer (checklist item P-15). No Contradicted verdict or Critical severity rests on an unverified source.
