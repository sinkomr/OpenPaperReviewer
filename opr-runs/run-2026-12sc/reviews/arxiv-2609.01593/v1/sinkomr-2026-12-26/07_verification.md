# Verification log

Done in a fresh context: yes
Web access: yes

Records were looked up with `verify_citations.py` (8 of 8 match). Sources were checked against the arXiv copies already downloaded in this run; no new download was needed.

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-006 | Candido et al. | abstract | could not judge the specific construction | none | kept as unverified; no verdict rests on it |
| C-008 | Michaelson (ref [29]) | metadata | could not open (no open copy) | none | added as unverified; no verdict rests on values recalled from it |

Valid: C-001, C-002, C-003, C-004, C-005, C-007 (6 sources).

C-004: Crossref records a correction on the published article. It was not opened; the statement used (a design range of 0.33–0.67) was read in arXiv v4.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02, B-04 | 1-nm Re about 64 meV | 64.4 meV | n = 2eF/h = 8.85e11 cm^-2; E(1+E/0.45 eV) = ħ²k²/2m0*, m0* = m*/(1+2E/0.45) | yes |
| B-04 | Al 85, Sn 99, Ta 40, Nb 40, V 38, Re6 32, Re3 40 meV | 84.6, 99.2, 39.6, 40.4, 37.7, 32.4, 39.9 | same | yes |
| E-05 | B2 0.29 ps; Re 6 nm 0.20–0.26 ps | 0.289; 0.198 (lower end) | τ = m*µ/e | yes |
| E-06, I-3 | Sn lower end 0.8% above B2 | 0.83% | 12.2/12.1 | yes |
| I-3, Topic 3 | references differ by 22% | 22% | 12.1/9.9 | yes |
| F-04, I-3 | reference difference 0.32 meV | 0.323 meV | (ħ/2)(1/τ_B1 − 1/τ_B2) | yes |
| F-04 | ceilings with B2: 0.16, 0.28, 0.28, 0.54, 0.52, 0.50 meV | 0.156, 0.276, 0.280, 0.542, 0.523, 0.502 | (ħ/2)(1/τ_hyb − 1/τ_B2) | yes; the departure from the paper's values is up to 13% (Al), wording corrected |
| F-04, I-3 | with B1, Al, V, Nb negative | −0.17, −0.05, −0.04 meV | same with B1 | yes |
| F-02 | Sn Γ_int 3.8 meV | 3.85 meV | ħ/2τ_q | yes |
| D-05 | 74.6°, 75.3° | 74.6°, 75.3° | arccos 0.266, 0.254 | yes |
| G-01 | α up to about 4.4 meV nm | 4.1–4.4 | ħ²Δn/m* · √(π/2n), Δn = 9.1e9 cm^-2, m* 0.042–0.040 | yes |
| F-07 | "0.07 with Z = 0.54" | 0.074 | 0.040/0.54 | rounded too hard; corrected |
| A-03 | B1/Sn ≈ 480, B1/Nb ≈ 21, low field 3–5 | 485, 21, 4.3–4.4 | from the values read off Fig. 2a | yes |

## 3. Quotations

All 46 claim texts were matched against `paper_raw.txt`: 42 exact, 2 as words only (B-03, F-06, because of numbers and symbols), 2 not found (C-03, D-07). All four were checked by hand and are verbatim; the mismatches come from a page break with a figure caption, hyphenation and symbol extraction.

## 4. Consistency

`build_claims.py` reports no problem. Verdicts, severities and confidences in the synthesis table were updated with the blocks for the changes below. Claim id C-008 was used in three blocks for the source listed as C-007 in the synthesis; corrected.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | 1-nm Re is reported openly and is read as a thickness effect (a boundary condition a few nm above the interface); the classes describe six metals | no: the block said the paper offers no explanation | block corrected; confidence lowered to Medium; severity stays Major, because the abstract's statement needs a thickness qualifier | — |
| C-02 | The intermediate value is reported, and "not universal" holds all the more with a third value | no | severity lowered to Minor | p. 2, the Re thickness series sentences ("at 1 nm it moves to 18.3 T … a boundary condition a few nanometres above it"). The conclusion that the level is not universal stands; only the count needs a qualifier |
| D-02 | Five of the six metals have tilt data and all give the same product; Nb is not expected to differ | yes, "Strongest reading" | none; added that p. 4 "beneath every film" is equally broad | — |
| D-07 | The paper itself limits the argument to the wide-band case and says corrections could shift both | partly | severity lowered to Minor; moved from the main problems to the minor points | p. 4, "Corrections beyond that limit … could shift both. We resolve no such shift at the 10% level." D-01 and D-02 do not rest on the explanation, and the abstract and conclusion do not repeat it |
| E-03 | The data are in the SI; Fig. 2f shows the model following the envelopes | yes: the SI is not available, and envelope fits do not show temperature reproducibility | none | — |
| E-05 | p. 4 compares all films with B1 only, and B1 and B2 set the spread | yes | none | — |
| E-06 | Sn is at least as clean as both references, and the sp lower bounds are highest (p. 4) | yes: the margin over B2 is 0.8% and Al straddles B2 | none | — |
| F-04 | p. 5 limits the ceilings to unchanged disorder, and B2 gives the more conservative bound | partly | caveat added to the block; confidence lowered to Medium; severity stays Major, because the caveat concerns film-induced change, not chip-to-chip spread | — |
| F-05 | The buried state sits behind a barrier and its ceiling is several times lower | yes: ceilings do not order true values; the expectation is marked as speculation | none | — |

Headline findings keep the severity the rubric's headline rule requires.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | D-05 was Contradicted from the range of the fundamental-branch data; the range of the interface tilt data is not shown | Cannot Evaluate | group_D, synthesis, 05_methods | D-05 | yes |
| 2 | E-04 was Contradicted without allowing for the SI sweep over [1, 4] named in the next sentence of the Methods | Partially Supported, confidence Medium | group_E, synthesis, 05_methods | E-04 | yes |
| 3 | D-07 rated Major although the paper states the caveat | Minor | group_D, synthesis | D-07 | no (severity) |
| 4 | C-02 rated Major although its conclusion stands | Minor | group_C, synthesis | C-02 | no (severity) |
| 5 | B-02 said the paper does not explain the 1-nm Re value | reply added; confidence Medium | group_B, synthesis | B-02 | no |
| 6 | B-09 confidence High with no uncertainty on F | Medium; caption wording noted | group_B, synthesis | B-09 | no |
| 7 | F-04 omitted the paper's caveat and understated one rounding difference | added; confidence Medium | group_F, synthesis | F-04 | no |
| 8 | F-07 rounding | 0.074 | group_F | F-07 | no |
| 9 | Wrong citation id C-008 for Schuwalow | C-007; C-008 now denotes Michaelson | group_B, group_C, synthesis | B-01, C-01, C-02 | no |
| 10 | Ref. [21] sheet said no notices | correction on record noted | ref_21, citations.json | F-07 | no |

Final sweep: no source was marked as an error, so none remains in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-006 (abstract only), the remark that the ρ_xx construction follows ref. [46] (E-01, whose verdict rests on the algebra); C-008 (record only), the provenance of the work-function values (C-01, which takes the values as the paper quotes them).
