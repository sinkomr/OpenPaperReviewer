# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 (in E-01) | Kim et al. 2018 given as the basis of E-01 | full_text | error | other | wrong id in the E-01 basis; the literature statement is from Li et al.; basis changed to C-005 |
| C-009 | Fang et al. 2023 | metadata | could not open | — | stays unverified; no verdict rests on it |
| C-010 | Nguyen et al. 2025 | metadata | could not open | — | stays unverified; A-07 does not depend on its content |
| C-011 | Nienhuys and Sundström 2005 | none | could not open | — | entry added (was missing from the table); not opened |
| C-012 | JCGM 100:2008 | none | could not open | — | entry added; not opened |
| C-013 | Ueta et al. 1986 | none | could not open | — | entry added; book, not opened |
| C-014 | Song and Williams 1996 | none | could not open | — | entry added; book, not opened |

Valid: C-001 to C-008 (8 sources). The record lookup matched C-001 to C-010. Supporting quotations were found in the local texts; those of C-001, C-002 and C-007 are split across columns and were matched by eye. The C-005 abstract was fetched again from Crossref.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02, I-1 | ε ≈ 11 + 0.7i; pumped 49 - 41i | 10.9 + 0.66i; 48.9 - 41.3i | (3.3 + 0.1i)^2; add 38 - 42i | yes |
| C-02 | Δε values | Δε_im -42 at 1.6 ps, Δε_re about +38 | Fig. 3C and S8C viewed at 300-600 dpi | yes |
| B-14 | Eb 45.4 meV, k0 0.990, ν 0.27 ps^-1 | same | exact solution of three equations | yes |
| B-14 | ±0.003 ps^-1 moves Eb 38-55 meV | 37.6-54.6 meV | each rate shifted in turn | yes |
| B-14 | 0.27 ps^-1 (0.04 THz) | a rate of 0.27 ps^-1 compares with 0.27 THz | unit comparison | no, corrected |
| B-15 | about 43 meV; 33-55 meV | 41-43 meV; 31-52 meV | amplitudes 4.55-4.65, 5.95, 8.2; middle ±0.3 | no, corrected |
| A-10 | slope 0.75 ± 0.05 | 0.70-0.71 | pixel positions on Fig. S5A at 600 dpi, dashed line and points 22-154 kW/cm2 | no, corrected |
| E-02, E-03 | 44.3, 42.2, 47.1 meV | same | frequency × 4.1357 meV/THz | yes |
| B-18 | about 30 times | 35 | 4.28 µm / 0.122 µm | yes |
| B-13 | under 5 % | 4.6 % | 0.046 / 0.990 | yes |
| C-12 | dip 5 units, bars 6 | 55 ± 6 to 50 ± 1.5, then 57 ± 1 | Fig. 3C at 600 dpi | only in part, corrected |

## 3. Quotations

All 55 claim texts were matched against `paper_raw.txt`: 52 exact, 1 as words only (C-09), 2 not found (B-12, D-01). B-12 and D-01 were checked by hand and are verbatim across a page break and a hyphenated line break.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks; `build_claims.py` reports 0 problems. The synthesis Appendix A was regenerated from `claims.json`.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 | A pumped sample need not be passive; NiPS3 gain is reported (ref. 15); the raw maps show the changes without the extraction | partly | verdict Contradicted to Unsupported; severity Critical to Major | Fig. S8A, B (p. S23): the changes at 2.7, 5.7 and 8 THz are visible before extraction, so narrower forms of C-05 and C-09 survive; gain is not excluded, so the data do not contradict the claim |
| B-14 | E_A from a separate fit and the PL splitting agree | yes | none | — |
| E-01 | The 2.7 THz mode needs broken C-centering; the 8.0 THz change persists | yes, D-04 and block text | answered with evidence | — |
| E-02 | Claim is hedged; Note 9 treats A_g phonons and overtones | A_g wrongly said not to be discussed | text corrected; Critical kept, as no narrower form of a mechanism is shown | — |
| A-04 | Published optics are low-temperature; the onset redshifts at 300 K; the pump is above the gap anyway | partly | verdict kept (300 K curve of Kim et al. still peaks at 2.2 eV); severity Major to Minor | p. 5 and SI Note 3: the assignment is used to place 1.91 eV above the charge-transfer onset, which holds on refs 14 and 21 |
| B-08 | The 60 % is the decayed part of the bleach; the other 40 % decays over 1.6 ns | no | verdict Contradicted to Unsupported; severity Major to Minor | p. 6 and Fig. 2B: the arithmetic is consistent; only the destination and the PL comparison are open, and B-03 carries the identification |
| C-03 | Data at 1.6 and 2.9 ps agree within error | no | verdict Contradicted to Partially Supported; severity Major to Minor | Fig. 3C (p. 15): the minimum is loosely stated; the tie to localization is judged under D-04 |
| D-05 | Overtones are acknowledged; "neither alone" concerns linear coupling | no | verdict Contradicted to Partially Supported; severity Major to Minor | p. 9 and SI Note 9, p. S14: both state that q1 = q2 satisfies parity; E-02 carries the mechanism |
| E-03 | 45 ± 2 meV is an uncertainty, and 1.1-1.4 times it is compatible | no | verdict Contradicted to Supported; severity removed | SI Note 9, p. S14: the three sums are named as compatible with the value and its uncertainty |
| D-01 | Note 4 and Fig. S4B give the excited-state calculation and unfolded weights | no, the review said neither was given | verdict Unsupported to Partially Supported; Major kept | SI Note 4, p. S5-S6 and Fig. S4B (severity unchanged) |
| C-12 | The upturn exceeds the error bars | no | verdict Unsupported to Partially Supported; severity Major to Minor | Fig. 3C: the rise from 0.1 to 0.3 ps is resolved; the exclusion argument is judged under E-02 |
| B-18 | Response is linear in fluence, so depth should not change the sign | no | answered in part in the block and I-5; Major kept | — |
| A-09, B-01, B-03, B-13, B-15, B-16, C-05, C-06, C-08, C-09, D-04, E-04, E-05 | Claims are interpretive and supported jointly by three probes | yes | none | — |

A-10 (Contradicted, Minor) was rechecked on the figure and stands.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Excited-state method and unfolded weights said to be absent | described; D-01 re-judged | group_D, synthesis I-7, 05_methods | D-01 | yes |
| 2 | 60 % read as contradicting the 40 % that remains | B-08 re-judged | group_B, synthesis | B-08 | yes |
| 3 | A_g phonons said not to be discussed; overtone concession not credited | rewritten | group_D, group_E, synthesis I-3 | D-05, E-02 | D-05 yes |
| 4 | Compatibility within uncertainty called contradicted | E-03 re-judged | group_E, synthesis | E-03 | yes |
| 5 | Contradicted verdicts stronger than the data allow | lowered | group_C, synthesis | C-02, C-03 | yes |
| 6 | 5.7 THz dip said to be within error bars throughout | corrected | group_C, synthesis | C-12, E-02 | C-12 yes |
| 7 | Wrong citation id in E-01 | C-002 to C-005 | group_E, citations.json | E-01 | no |
| 8 | Slope, E_A range and frequency unit | recomputed | group_A, group_B, synthesis | A-10, B-14, B-15 | no |
| 9 | Fluence-linearity reply and 300 K optics not addressed | added | group_A, group_B, synthesis | A-04, B-18 | no |
| 10 | Four cited works missing from the citations table | added as unverified | citations.json, synthesis Appendix B | B-14 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-009 (the paper's cited support in A-04; the verdict rests on C-001 and C-002); C-010 (record only, A-07); C-011, C-012 (checklist items P-13 and P-15, unverified judgement); C-013, C-014 (books cited by the paper, no verdict rests on them).

Counts after verification: 15 Supported, 18 Partially Supported, 18 Unsupported, 2 Contradicted, 2 Cannot Evaluate; 3 Critical, 16 Major, 21 Minor, 0 Cosmetic.
