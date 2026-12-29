# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were checked with `verify_citations.py` (11 of 11 match; the 2016 Nature paper carries a correction, not read).

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-005 | Ledwoch et al. 2022 | metadata | could not open | — | stays unverified; no finding rests on it |
| C-008 | Maier 2013 | abstract | could not open (statement not in abstract) | — | unverified; added to the table |
| C-009 | Fu et al. 2014 | metadata | could not open | — | unverified; added to the table |
| C-010 | Chen and Maier 2017 | abstract | could not open (statement not in abstract) | — | unverified; added to the table |
| C-011 | Koganei et al. 2014 | metadata | could not open | — | unverified; added to the table |

Valid: C-001 (quote found in the preprint text), C-002 (PubMed Central page reopened), C-003 (quote found in the XML text), C-004 (quote found in the preprint text), C-006 and C-007 (abstracts opened in this phase) (6 sources).

C-002: the 478 mAh/g, 88 % and 25 mA/g statements are in the page. The "0-2 V" window the review gave is not in the page text read and was removed.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-04, areal density | 38 Na/nm² per face; 6× NaC6 | 38.2; 6.0 | graphene 38.2 C/nm² per layer; N layers, x = N/2 gives 76 Na/nm² on two faces | yes |
| D-04, limits | 8 /nm² close-packed; 600 µC/cm²; x = 3N | 8.0; 611; 3N | hexagonal cell 2√3 r², r = 0.19 nm; 38.2 × 1.602e-19 C | yes |
| C-03, per composite mass | 38 and 16 mAh/g | 37.8 and 15.6 | × 0.20 (80 wt% composition assumed at 25 °C) | yes |
| C-01, Fig. S4-7 | 1-2 mAh per g graphite | 0.9-2.0 | 100 µA × 1.2-2.0 h over 0.10-0.14 g graphite | yes |
| E-03, conductivity | 1.3e-2 S/cm; ≥9× | 1.2-1.3e-2; 8-9× | Q 6.7 mAh/g, slope 2.5-2.8 /V, 0.58 g graphite/cm³, σ = D·C | yes, within reading error |
| E-03, 25 °C extrapolation | (added) 2e-4 S/cm; 70× | 1.8e-4; 74× | Arrhenius through the 200 and 100 °C SPS points | added |
| D-07, F at E = 0 | 0.39, 0.52, 0.22 V | 0.394, 0.518, 0.223 | 2(kT/e) ln Q | yes |
| D-03, Table S2-1 column | mAh/g ÷ 3.6 | 15, 21, 53 (table 14, 22, 53); correct 194, 277, 680 | × 3.6 | yes |
| Fig. 2a readings | 0.0075, 0.059 (0.043-0.083), max at 73 vol% | same; 31 vol% point 0.034 (NaC29, table NaC27) | read from 300 dpi render | yes; one small mismatch added to A-06 |
| D-06 | "two orders of magnitude" less capacity | about 40× for 50 nm sheets, and 50 nm is only an upper bound | 189 / 5 | no; corrected |
| E-02/E-03, τ and L | L 0.31-0.32 cm; τ 120-150 s at 25 °C | L 0.31-0.32 cm; τ 110-140 s | τ = 4L²/(π²D) | τ corrected |
| D-05, γ ratios | 4.4, 10.6, 1.9 | 4.35, 10.6, 1.92 | | yes |

## 3. Quotations

All 38 claim texts were matched by `build_claims.py`: 35 exact, 1 as words only (D-05, symbols; checked against p. 8), 2 not found and checked by hand (A-08, chemical formulae on SI p. 16; B-04, broken across pp. 3-4). Both are verbatim.

## 4. Consistency

`claims.json` is built from the registry and the blocks; the synthesis appendix table was regenerated from it. No mismatch remained.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | 189 mAh/g per carbon is of the order of typical hard carbon | no | answered with evidence | — |
| E-03 | interfaces conduct far faster than the bulk ceramic | partly | answered with evidence (extrapolated 25 °C value) | — |
| F-01 | several observations together meet the job-sharing criteria | partly | answered with evidence | — |
| C-02 | Table S2-1 itself lists NaC28 at 25 °C; the high capacity survives at that level | no | verdict lowered (Contradicted → Partially Supported), severity Critical → Major | Table S2-1 (S2) and Fig. 2b: 78 mAh/g is still far above graphite, so the statement survives with a smaller number |
| E-04 | a self/chemical factor cannot plausibly erase five or more orders at 300 °C | no; the review's particle-versus-pellet time argument cut the other way and was removed | verdict lowered (Unsupported → Partially Supported), severity Critical → Major | p. 6 and Fig. 4a: Deff 2e-5 to 1.2e-4 at 300 °C against refs. 20, 21; holds if E-02 holds, not at 25 °C |
| A-06 | Table S4-1 supports NaC50, the cautious reference | no | verdict lowered (Contradicted → Partially Supported), severity Major → Minor | p. 3 and Table S4-1: the composite excess is computed against the higher value and survives |
| B-02 | Fig. 2b's 300 °C curve ends at NaC12, and the error bar reaches it | no | claim trimmed ("comparable to hard carbon" left to C-03); verdict lowered (Contradicted → Partially Supported), severity Major → Minor | Fig. 2b and Fig. 2a: capacity conclusions are judged under C-01 and do not depend on this sentence |
| D-02 | the law holds at 1-10 mA, where overvoltage is small | no | verdict lowered (Contradicted → Partially Supported), severity Major → Minor | Fig. S4-4a and caption: slopes 0.54 and 0.50; the GITT analysis does not depend on the 20-50 mA data |
| D-06 | "less than 50 nm" is an upper bound; thinner sheets give more capacity; flattening is treated in SI 1 | no | verdict lowered (Contradicted → Unsupported); severity stays Major | p. 6 and SI 2 (sheets down to single layers), p. 5 and SI 1 |
| D-04 | p. 5 calls the magnitudes very approximate | yes: the problem is the stoichiometry itself | none | — |
| D-01 | the paper claims only compatibility | partly | kept Major; p. 5 "Clear evidence" added to basis | — |
| D-05 | γ may scatter with microstructure (p. 5); extreme OCV points are affected by background | yes for γ; no region of Fig. 2g shows 0.5 | none | — |
| D-07 | the paper says only "tendency" | yes | wording added | — |
| B-01 | the 0 vol% point of Fig. 2a may be a processed control | no | added to the block; kept Major (not stated; metal not excluded) | — |
| C-01 | titration confirms a large Na content | no | answered with evidence; "3.5-fold spread" removed (different protocols) | — |
| E-02 | the three examples imply one consistent length | yes | none | — |
| E-06 | wires were reversed | no | answered with evidence | — |
| F-02, F-03, G-03, G-04 | full cell is called preliminary (p. 8); titration and coulometry agree | yes: the Summary's "practically useful" ignores the caveat | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Verdicts and severities the paper partly answers | see section 5 | scrutiny, synthesis, claims.json | A-06, B-02, C-02, D-02, D-06, E-04 | yes |
| 2 | "Blocked by" used where the claim fails on its own | all entries removed | scrutiny, claims.json | D-06, E-03, E-04, F-01, F-02, G-03, G-04 | no |
| 3 | "two orders of magnitude" in D-06 | restated | group D | D-06 | with #1 |
| 4 | "0-2 V" not found in the source text | removed | group C, ref_HC | C-03 | no |
| 5 | τ range at 25 °C | 110-140 s | group E | E-03 | no |
| 6 | Figure/table match overstated | NaC29 vs NaC27 noted | group A | A-06 | with #1 |
| 7 | Refs. 9, 10, 12, 22 named in the review but missing from the citations table | added C-008 to C-011 | citations.json, references | D-01, D-03, E-05 | no |
| 8 | Ref. 15 and ref. 17 recorded as not read | abstracts opened | citations.json, ref_17, groups E and G | E-02, G-03 | no |

Final sweep: no source was found to be in error, so none is in use as one.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-005 (the second hard-carbon diffusion reference; E-04 says it was not opened); C-008, C-009, C-010 (the paper's theory sources for exponents and γ; D-01 and D-03 say the formulae were not checked); C-011 (anisotropy of β″ conduction; E-05). No Critical or Major verdict depends on them.

Changes of severity: C-02 and E-04 Critical → Major; A-06, B-02 and D-02 Major → Minor.
