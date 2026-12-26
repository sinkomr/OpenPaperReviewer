# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-004 | Fan et al., Nat. Phys. 2015 | full text (arXiv) | error | unsupported | E-03 cited it for loss of superconductivity above Tc; citation dropped from E-03. Its other uses hold |
| C-006 | Peng et al., Nat. Commun. 2014 | full text (arXiv) | error | misattributed | Article number is 5044 (Crossref), not 6044; the charge that the supplement misprinted it was removed |
| C-009 | Allan et al., Science 2012 | full text (arXiv) | error | unsupported | D-06 cited it for extraction blind to STS values; now stated as the reviewer's judgement |

Valid: C-001, C-002, C-003, C-005, C-007, C-008 (6 sources). C-007 and C-008 had no deep-dive; their abstracts and opening pages were read in this phase. The record lookup (`verify_citations.py`) matched all 9 identifiers; the C-008 title was compared by hand because the record carries MathML.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-05, I-2 | ARPES largest 12.4, smallest 8.7 meV, ratio 1.43 | 12.37, 8.66, 1.43 | f(90°) = 9.98+1.24+1.15; minimum at cos2θ = 1.24/4.60 | yes |
| D-05, I-2 | paper ratio 2.8 to 3.3; Δ2 40% above ARPES | 2.79 to 3.32; 42% | 17.60/6.32, 21.15/6.38; 17.60/12.37 | yes |
| D-05 | Δmin 2.4 meV below ARPES | 2.34 | 8.66 − 6.32 | corrected to 2.3 |
| D-02, I-1 | FFT bin 0.021 Å⁻¹; point spacing 0.012 Å⁻¹ | 0.0209; about 0.012 | 2π/300 Å; circle steps in the panel, 317 px per Å⁻¹ | yes |
| D-03, I-1 | 2kF about 0.46; q2 0.51 Å⁻¹ | 0.456 to 0.464; 0.511 | kF² = m*·(−E0)/3.81 eV Å²; rightmost cyan pixel | yes |
| D-02, I-1 | lower overlay mirrors upper in (e), (f) | midpoint spread 0.6 px | `C0201_an.py`, rerun and checked | yes |
| D-02 | upper branch within about ±1.3 meV of intensity on the unmarked side | −1.3 to +1.3 meV | same script; window ±6 meV | yes |
| A-03 | 4.24 Å, 8.7%, about 190 meV | 8.7%; 189 meV | 4.24/3.90; 0.34 × 50/0.09 | yes |
| D-10 | ratio grows about 19% | 19% | 3.315/2.785 | yes |
| E-04 | Zeeman 0.64 meV | 0.637 meV | 57.9 µeV/T × 11 T | yes |
| E-03 | 3.5 kBT ≈ 23 meV | 23.2 meV | 3.5 × 6.64 meV | yes |

The script's "nearest stronger intensity at least 6 meV further from EF" for the lower branch is the edge of its search window, which the wording "at least" covers.

## 3. Quotations

All claim texts were matched against the paper's text by `build_claims.py`: 40 exact, E-03 as words only, D-12 not found by the match. Both were checked by hand and are verbatim (a page number and a hyphenated line break intervene). Source quotations in the citations table were matched against the arXiv texts.

## 4. Consistency

No verdict, severity or confidence differed between blocks, synthesis table and `claims.json` before the changes below. `claims.json` was built from the registry and blocks after them.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | Fig. S4 gives the detail of the hybridization | no (S4 not discussed) | answered with evidence: guides only, drift starts before the crossing, no fitted splitting | — |
| C-08 | Band parameters change at I3, I4 and a band vanishes | yes, C-02, C-03, C-07 | none | — |
| D-02 | A gap-like ridge is visible at positive energy, also on the unmarked side; it goes at 77 K; one energy sign suffices | no; the block and I-1 understated the ridge | verdict lowered to Partially Supported; severity lowered to Major | Fig. 3(d)-(f), E > 0, and Fig. 4(c): a narrower form (a dispersing envelope consistent with BQPI) stands; resolved q1, q2 and end points do not |
| D-05 | "Agreement" means the same nodeless anisotropic form; gap sizes vary between samples | in part | answered: Sec. 4 claims agreement in amplitude and anisotropy, so the shared form is not a narrower form of the agreement claimed; kept Critical | — |
| D-06 | The visible ridge is compatible with the STS energies | no | answered: neither Δ1 nor Δ2 can be read from the ridge; kept Critical | — |
| F-01, F-02, F-08 | Reversible, repeated common trend; earlier work proposed the mechanism | yes | none | — |
| A-02 | Supplementary Note V and [26] exclude other causes | yes, F-06 | none | — |
| B-03, C-06 | Constant kF and gap growth with the dz2 rise | yes | none | — |
| B-05 | The kinks are distinct features on the coherence peak only at high current | yes (stripes and markers at lower current) | none; kI carries the verdict, kII is ambiguous as the block says | — |
| B-06 | Sec. 3: BQPI is less sensitive than local STS, so no I3 change in Fig. 5(b) | no | answered: figs. S3(b), (c) are STS and show none at I3; the S19 description was wrong and is corrected; kept | — |
| C-02, C-03 | Fig. S9 shows the trend survives a wider window | yes | none | — |
| C-04 | Constant kF with falling mass implies a band change | yes | none | — |
| C-07 | The contrast in Fig. 2(g) differs between I2 and I3 | in part | wording corrected; verdict kept | — |
| D-03 | A different kF, about 0.255 Å⁻¹, may have been used | yes (kF not stated) | none | — |
| D-07, E-05 | 77 K null and particle-hole-symmetric peaks | yes | none | — |
| D-09 | Figs. S3(b), (c) show the upturn at 4 nA in dense STS data | no (dismissed with a wrong reading of S19) | severity lowered to Minor; verdict stays Partially Supported | figs. S3(b), (c): the upturn near I4 is shown, so the conclusion stands with a caveat on Fig. 5(b) |
| E-02, E-04 | Fig. 4(b) and (h), (i) show the field effect | yes | none | — |
| F-04 | S3 break coincides with the I4 merger | in part | added to the block: timing is not a trigger; kept | — |
| F-05 | The paper calls the calculation qualitative | yes | none: the caveat does not supply the hybridization near M (checked fig. S15(c)) | — |
| F-06 | Note V covers gating, heating, matrix elements, damage | yes | none | — |

Severity changes: D-02 Critical to Major; D-09 Major to Minor.

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | "Maps show no sharp ridges; the case rests on the circles" overlooked a broad upper-branch ridge | D-02 reassessed; summary, plain-language text, I-1 and figure caption reworded | group_D, 05, 06 | D-02 (D-06 reasoning) | D-02 Unsupported/Critical to Partially Supported/Major |
| 2 | Fig. S19 described as rising smoothly against current; it steepens above 4 nA | Description and I-6 rewritten | group_B, group_D, 06 | B-06, D-09, F-04 | D-09 severity Major to Minor |
| 3 | Supplement charged with a wrong article number (5044 is right) | Removed; citation fixed | ref_S1, 06, citations.json | A-03 | no |
| 4 | C-004 cited for loss of superconductivity above Tc | Citation dropped | group_E | E-03 | no |
| 5 | C-009 cited for blind extraction | Restated as judgement | group_D | D-06 | no |
| 6 | Fig. 2(g) panels said to differ only in line style | Blob width difference added | group_C | C-07 | no |
| 7 | Axis-unit error stated the wrong way round | mV printed where V is meant, fig. S3(a), (f) | 06 | — | no |
| 8 | Δmin difference 2.4 meV | 2.3 meV | group_D | D-05 | no |
| 9 | Fig. S4, the supplement's hybridization figure, not discussed | Added | group_B, 06 | B-02 | no |
| 10 | "30 to 40 points per branch"; "outnumber the map energies" as decisive | "about 40 points at each energy sign"; an energy fit at each q is noted as a possible reply | group_D, 06 | D-02 | covered in 1 |
| 11 | C-007, C-008 access given as full text | Recorded as abstract | 06, citations.json | A-01, F-02 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. All sources were read as arXiv versions; published versions were not opened.
