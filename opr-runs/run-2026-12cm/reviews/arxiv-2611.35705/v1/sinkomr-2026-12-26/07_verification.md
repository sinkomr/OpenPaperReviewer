# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-007 | Dreismann et al., Nat. Mater. 15, 1074 (2016) | metadata | could not open | — | kept as unverified; G-01 stays Cannot Evaluate |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-008, C-009 (8 sources). `verify_citations.py`: 9 records match; correction notices listed on C-002 (bundled with the copy read) and C-005 (not read). C-009 was added because the reference triage and synthesis name it. The record of the DOI linked for the paper's Ref. [26] returns HTTP 404 at Crossref.

Full-text quotations of C-001 to C-004 were matched against the downloaded copies; the abstracts of C-005, C-006, C-008 and C-009 were fetched again from OpenAlex.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-01, synthesis: measured balance points, +0.75/+0.5/0/−0.5/−0.75 T | −0.087, −0.036, −0.001, +0.017, +0.042 (±0.005) | −0.089, −0.036, +0.001, +0.016, +0.053 | independent colour-map inversion of Fig. 3b, best sign-step per row, median over rows | yes up to 0.5 T; at ±0.75 T the value depends on power (rows give −0.11 to −0.05 and +0.03 to +0.12): uncertainty corrected |
| F-02: simulated balance points | −0.091, −0.059, +0.060, +0.089 | −0.093, −0.059, +0.060, +0.086 | same method on Fig. 3e; power dependence −0.05 to −0.10 at 0.75 T | yes, with the same caveat |
| C-02, I-1: equilibrium reservoir imbalance | 0.0077; about 9% | 0.00767; 8.8% | 0.274 × 5.788×10⁻⁵ eV/T × 0.75 T = 1.189×10⁻⁵ eV; 2kT = 1.551×10⁻³ eV; tanh of ratio; 0.0077/0.087 | yes |
| D-02: two-branch ranges, 0 to 1 T | 1.5, 2.1, 0.8, 0.6, 0.4 mW | 1.5, 2.0, 0.8, 0.7, 0.4 mW | read from Fig. 2b against 7.5 mW ≈ 195 px; in P/Pth: 1.11, 1.17, 1.07, 1.07, 1.04 | yes, within ±0.2 |
| E-05: highest-power points of Fig. 4a | ρc 0.05–0.18, ρ0 to 0.36, linear to 0.3 | ρc 0.11–0.19, ρ0 to 0.36, linear to 0.32 | pixel extraction of red points (5th to 99th percentile); √(ρ0² − ρc²) | range of ρc corrected to 0.1–0.19 |
| E-05: intermediate-power branches | near ρc = ±ρ0 | ratio 0.85–0.88 for ρ0 > 0.4 | orange points, negative branch, median of \|ρc\|/ρ0 | narrowed: they keep a linear component |
| A-03 | E(5 T) = 1542.99 meV | 1542.99 | 1541.58 + 0.0564 × 25 | yes |
| D-01 | drop of 40% | 39% | 1 − 8.6/14.1 | yes |
| F-02 | ratio 5000 | 5000 | 1 ms / 200 ns | yes |
| Methods Topic 4 | about 5×10⁶ s⁻¹ | 5×10⁶ | 1 / 200 ns | yes |

The g fit (A-03) and the dip-test null quantile (B-05) were not recomputed; no Major finding rests on them.

## 3. Quotations

All 30 claim texts were matched against a plain `pdftotext` extraction: 23 exact, 2 as words only (A-01, E-05), 5 not found (A-03, B-04, C-02, C-05, G-04). The differences are superscripts, symbols and line breaks (for example ρpump); by hand, A-01, A-03, B-04, C-02, C-05, E-05 and G-04 agree with the paper and are correctly located.

## 4. Consistency

`claims.json` was built from the registry and the blocks by `build_claims.py`; no problems reported. Changed in blocks and synthesis table together: C-05, E-02, E-04, F-02, G-05.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 (I-1) | "Can oppose" is true: the model's m includes the field-driven asymmetry ξ, so net m can be positive; the simulated maps shift the observed way | no; the review wrongly argued that a positive net m could not give balance, since in [C-003]'s convention the direct bias favours the upper Zeeman level | verdict lowered (Unsupported to Partially Supported); argument rewritten; severity stays Major because the wording that the pump-induced imbalance compensates the splitting must change | p. 4, Model (ξ) and Fig. 3d–f: the net term can oppose Δ if the pump's share is under about 9%. It does not show that this is so |
| C-04 (I-1) | Field and ellipticity offset each other, and pump ellipticity acts through the reservoir by construction | yes | none | — |
| E-02 (I-2) | The sentence points to the theory section and the abstract says "relates" | partly | answered in the block; confidence lowered to Medium; severity Major | — (the summary states the mechanism unhedged) |
| E-04 (I-2) | Averaging a rotating Stokes vector necessarily lowers ρ0 | yes | confidence lowered to Medium | — |
| E-05 (I-2) | The sentence concerns limit cycles, not the highest powers | no | answered with evidence: model has limit cycles at 1.24 Pth, inside the measured range, and branch points there also keep a linear component | — |
| F-01 (I-3) | The supplement will accompany the journal version | yes | none | — |
| F-02 (I-3) | p. 4 claims only the "main features" | yes (strongest reading) | confidence lowered to Medium; uncertainty of ±0.75 T values stated | — |
| F-03 (I-3) | "Reasonably well" is already hedged | yes | none; low- and high-power regions both differ | — |
| D-02 (I-4) | The overall trend from 0.25 to 1.25 T is a narrowing | yes | none | — |
| D-03 (I-4) | The caption says panels are taken at the balance point | yes | none: no balance point is defined without bistability, and no value is given | — |
| G-05 (I-4) | Compensation is shown; "regime" is indicative | yes | confidence lowered to Medium, matching D-02 and D-03 | — |

No severity was changed.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Claim that a positive net reservoir imbalance could not give balance (a lower σ+ level taken to favour σ+) | Removed; the pump's share and the net term are now distinguished; unnecessary remark on precession about z removed | group_C, 05_methods, 06_synthesis | C-05 | yes: Unsupported to Partially Supported |
| 2 | Direct Zeeman bias listed without noting its sign in [C-003] | Noted | group_C | C-02, C-04 | no |
| 3 | Balance points at ±0.75 T given to ±0.005 | About ±0.015; asymmetry "about twice" now 1.7 to 2 | group_C, group_F, 06_synthesis | C-01, F-02 | no |
| 4 | Fig. 4a readings and description of the branches | ρc 0.1–0.19; branches keep a linear component; defence added | group_E, 06_synthesis | E-05 | no |
| 5 | Confidence too high for judgements experts might weigh differently | E-02, E-04, F-02, G-05 to Medium | group_E, group_F, group_G, 06_synthesis | E-02, E-04, F-02, G-05 | no |
| 6 | Reference triage still called the 2019 paper unverified; Raviv and Klein had no table entry | Updated; C-009 added | 01, 06_synthesis, citations.json | — | no |

Final sweep: no source is marked as an error, and no verdict or severity rests on the unverified C-007 except G-01 (Cannot Evaluate).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-007 (paper's Ref. [15]); only G-01, that strong fields were regarded as necessary.
