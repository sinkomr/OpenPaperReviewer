# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-010 | R. Xu et al., Natl. Sci. Rev. 11, nwad313 | abstract (parts of the full text through a fetch tool) | could not open in full | — | access lowered from full_text, status unverified; no verdict rests on it |
| C-011 | D. A. Estyunin et al., APL Mater. 8, 021105 | metadata | could not open | — | stays unverified; no verdict rests on it |

Valid: C-001 to C-009, C-012 (10 sources). C-012 was added in this phase: the statement about the article number of ref. [24] had no entry. Record lookup on C-001 to C-011: 11 matches; C-012's record was found. The quotations of C-002 to C-009 were matched mechanically against the saved source texts; that of C-001 was checked by hand (two-column layout).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-3 | 1.2e19 cm^-3 | 1.22e19 | kF² = 2e·167/ħ = 5.07e17 m^-2; kF = 7.12e8 m^-1; kF³/(3π²) | yes |
| C-03 | h in place of ħ: 7.8e17; printed prefactor with h: 1.2e18 | 7.8e17; 1.16e18 | (2e·167/h)^1.5 = 2.30e25, divided by 3π² or 2π² | yes |
| C-04, I-3 | ratio 5.5 (11 if spin-split) | 5.5; 11 | 6.7e19/1.22e19; 6.7e19/6.1e18 | yes |
| B-05 | 179, 211, 192, 130 T | same | 1/[2(1/B1 − 1/B2)] for (43.5, 49.5), (43.5, 48.5), (43.2, 48.7), (40.8, 48.4) | yes |
| B-05, E-03 | EF 230–290 meV; bending 190–130 meV | 228–289; 189–128 | 258·√(f/167); 317 − (EF − 100) | yes |
| C-02, I-2 | 48.0 and 47.5 T; isotropic 44.4 T | 47.97, 47.44; 44.4 | 48.6/√(1 + tan²θ/4); 48.6 cos 24° | yes |
| D-01 | bulk bands near 250 and 310 T | 246, 307 | f = m*E/(ħe) with E = 317 and 237 meV | yes |
| E-02 | 2.2e19, 3.0e19, 1.4e19 cm^-3 | same | parabolic spin-degenerate bands; CB3 taken 7 meV deep at the low end | yes |
| D-06 | 0.148 me | 0.148 | 0.255 eV / (5.5e5 m/s)² | yes |
| D-03 | 258 meV | 258 | ħ·5.5e5·√(4π·4.04e16) | yes |
| A-05 | 6.1e19 cm^-3 | 6.12e19 | 1/(e·1.12·91e-9) | yes |

## 3. Quotations

All 35 claim texts were matched against `paper_raw.txt` with `build_claims.py --paper`: 17 exact, 9 as words only, 9 not found. The 9 not found (A-02, B-01, C-03, C-04, D-02, D-03, D-08, E-04, F-03) were compared by hand with the layout text and agree (line, column and page breaks, formulae). The numbers in the words-only matches were checked by eye. No claim text was changed. The extrema lines of Figs. 3 and 4 were looked at again in the source figures.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was edited to match the changes below.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-01, F-03, F-04 | Angle, mass, EF and the top-gate test agree on a surface state | yes, I-1 | none | — |
| C-02 | Minima stay fixed in B cos θ | yes, I-2: excludes only an isotropic pocket | none | — |
| D-06 | The Dirac relation between fB and m* need not hold for a bulk band | yes: 0.15 me is a bulk mass (p. 3) and any pocket size can have it | none | — |
| C-03, C-04 | The density argument is only "also compatible" support and is absent from the p. 5 summary | no | answered with evidence: it is the only stated evidence against a bulk pocket besides tilt | — |
| B-05 | Fig. 3b gives about 170 T, and only one and a half oscillations are claimed | no | severity lowered, Major to Minor | p. 3: "While only one and a half full oscillations are visible"; Fig. 3b extrema at 0.020 and 0.023 1/T. The surface reading, EF near the ARPES depth and upward bending remain across 130–210 T; the weakening of "more than 150 meV" is carried by E-03 |
| E-02, E-03 | p. 4: a more exact model would not change the result qualitatively | partly | answered with evidence: that sentence concerns the density of states, not the magnetic state | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | B-05 rated Major for a missing uncertainty | Minor; issue I-4 moved to section 4, I-5 renumbered I-4 | group_B, 06 | B-05, E-03 | no (severity only) |
| 2 | D-08 marked Contradicted although its sentence holds for Bi2Se3 values and only the carrier type of 21 nm is wrong | Partially Supported | group_D, ref_6, 06 | D-08 | yes |
| 3 | h/ħ explanation did not say that the printed prefactor also differs; ratio ignored a spin-split pocket | wording in C-03, C-04, I-3 | group_C, 06 | C-03, C-04 | no |
| 4 | C-010 recorded as full text, confirmed | abstract, unverified | citations.json, ref_34, 06 | D-03 | no |
| 5 | Ref. [24] statement had no citation entry | C-012 added | citations.json, 06 | — | no |
| 6 | F-03 block stated from recall that earlier edge or nonlocal transport work exists | removed; location note on the p. 5 wording added | group_F, registry | F-03 | no |

Final sweep: no source is marked as an error, so none is still in use.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-010 (ref. [34]) and C-011 (ref. [35]): only that the paper's ARPES agreement could not be checked against them (D-03, which rests on C-002 and C-004).
