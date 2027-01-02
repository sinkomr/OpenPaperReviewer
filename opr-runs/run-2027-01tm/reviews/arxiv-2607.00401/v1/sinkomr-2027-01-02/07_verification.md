# Verification log

Done in a fresh context: yes
Web access: yes

Checked against the paper's PDF and text, its embedded figure images, the published version and Supporting Information, and the copies of the sources in the work folder. The arXiv record of Ref. [22] and the Crossref record of the Ref. [42] correction were looked up in this phase.

## 1. Sources

No source had an error in its attribution or a nonexistent record. Two were not verified in full.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-012 | He et al., Joule 5, 3057 (2021) | full_text (preprint) | could not open the values: no Nernst or Hall angle stated | — | kept as unverified; no verdict rests on it |
| C-014 | Correction to Ref. [42] | metadata | could not open (record only) | — | added to the table as unverified; no claim rests on it |

Valid: C-001 to C-011, C-013, C-015 (13 sources). C-013 (published version of the paper, with its SI), C-014 and C-015 (Ref. [22]) were missing from the table and have been added.

The record check reported four mismatches: C-002, C-003 and C-012 (preprint year against published year) and C-014 (the reference names the corrected article, not the notice's authors). All are explained in the notes in `citations.json`.

One statement needed a change although its source is correctly cited: the value of about 11 A m⁻¹ K⁻¹ (C-003) was used as a comparison without saying that C-001 disputes it (correction 2).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-01 | 82.4 %; 78 % | 82.4 %; 77.9 % | 2.9/1.59; 2.9/1.63 | yes |
| B-01 | gain of about 12 % over Ding's best crystal | about 14 % | 2.9/2.55 (peak read from Ding Fig. 8c) | no, fixed |
| I-1, E-04 | S_yx²/ρ 6.6 and 1.6 × 10⁻⁶ W m⁻¹ K⁻², ratio about 4 | 6.6; 1.6; 4.2 | 2.85²/1.23; 1.8²/2.05 | yes |
| I-1, E-05 | κ about eight times lower | 8.2 | (2.85²/1.23)/(1.35²/2.28) | yes |
| I-1, E-04 | ρα_yx ≈ S_yx − S_xx tanθ_H | ρα_yx ≈ S_yx + S_xx tanθ_H, with tanθ_H = σ_yx/σ_xx | x = 0.15, 80 K: 2.28 × 2.89 = 6.6; (−23.5)(−0.22) = 5.2; S_yx = 6.6 − 5.2 = 1.4 µV/K | no, sign fixed |
| E-02, I-3 | 9 of 13 opposite signs | 8 of 13 | Fig. 5 lower panel; the YbMnB2 Hall bar is positive | no, fixed |
| C-01, C-03 | sum at 80 K +0.13, −0.10, −0.24, −0.30, −0.30 | +0.11, −0.15, −0.25, −0.30, −0.30 | Fig. 4b | no, fixed |
| C-01, I-3 | α_xx −9 to −17 at 150 K | about −11 to −17 | Fig. 4a | no, fixed |
| D-03 | slopes +3.75, −0.41, −2.39, −3.62, −3.11; R² 0.97–0.999; residuals 0.39, 0.22 | +3.75, −0.41, −2.42, −3.66, −3.13; R² 0.96–0.999; residuals about 0.3, 0.2 | refit of pixel values read from Fig. 2a | slopes yes; R² and residuals fixed |
| D-06 | α/T at 40 K: 6.2, 4.5, 4.1, 1.9, −3.3 | 6.2, 5.1, 4.7, 1.9, −3.3 | Fig. 2a values at 40 K divided by 40 | two values fixed |
| D-07 | −1.9 × 10⁻² A m⁻¹ K⁻² | −1.9 × 10⁻² | 2.44 × 10⁻⁸ × (−7.8 × 10⁵) | yes; wording of the formula fixed |
| A-04 | 1030, 1460, 2050, 1410, 840 Ω⁻¹ cm⁻¹ | 1030, 1470, 2050, 1410, 840 | ρ_yx/(ρ_xx² + ρ_yx²) | yes |
| A-07 | Ref. [8] curve about −0.4 at 50 K | about −0.55 | Fig. 2a | no, fixed; conclusion unchanged |
| D-08 | measured 2.72 against calculated 1.45 (hole side) at 50 K | the same | Fig. 3e,f | yes |

## 3. Quotations

All 42 claim texts were matched against the paper's plain text with `build_claims.py`. Eight were flagged at the start and checked by hand. A-04, A-07, D-04, D-07 and D-13 were shortened or given an ellipsis where a symbol or line break interrupts the passage; A-08 gained the reference number "[31]" that had been dropped. B-01 and B-05 are verbatim in the PDF and are still matched only as words, because the text extraction displaces the superscript units. The final run finds 40 exactly, 2 as words only, none missing. Quotations from sources in `citations.json` were matched against the copies read.

## 4. Consistency

`claims.json` is built from the registry and the blocks. The synthesis table was compared with it after the corrections; no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-01 | Same crystal used for all coefficients; the gain is large within the batch | yes | none | — |
| C-01 | The relation is written with its prefactor, and the paper says a large sum with small α_xx gives a small ANC | no | verdict raised to Supported; severity removed (Major) | p. 7–8, Eq. (3) and "the ANC is equal to multiplying the Peltier conductivity αxx by the sum"; Fig. 4a; p. 8 on α at 10 K. The claim is that relation |
| C-06 | The paper's calculation has the intrinsic α change sign with µ | no | answered in the block; kept | — |
| C-08 | Removing the opposing term raises α in the series | yes | none | — |
| D-05 | The wording is only "suggesting" | no | answered: p. 2 states the intrinsic origin as revealed | — |
| D-06 | A factor of two is ordinary against DFT; the gap narrows by 100 K | no | answered in the block; confidence High → Medium | — |
| D-08 | Agreement at 80–100 K on the hole side | yes | none | — |
| D-09 | Calculations support an intrinsic part | yes | none | — |
| D-10 | Fe has one electron fewer, so µ must fall | yes | none | — |
| D-11 | The single-node picture is declared a simplified representation and the Conclusion does not use it | no | severity lowered (Major → Minor) | p. 8, "offers a simplified representation of the bands"; p. 10 Conclusion rests on the µ shift (D-10, still Major), not on the node |
| D-12 | The fitted intrinsic AHC falls while the ANC rises | partly | answered in the block; kept | — |
| E-02 | Fig. 5 still shows 8 of 13 entries with opposite signs | partly | count fixed; kept, since signs cannot be traced to temperatures or conventions | — |
| E-04 | "Nernst thermoelectrics" means the ANC here | yes | none; sign error in the supporting formula fixed | — |
| E-05 | Only "potential" is claimed, and κ was not measured | no | verdict Contradicted → Unsupported; severity stays Major | p. 5, "has great potential"; p. 11 reports no κ measurement, so the data cannot be inconsistent with a statement about merit |
| E-06 | The identity holds whatever the mechanism | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Sign of the formula linking S_yx, α_yx and tanθ_H | Corrected, with a worked value | 03 group E, 06 | E-04 | no |
| 2 | Yang's ≈ 11 used to say other undoped crystals reach higher, though Ding et al. call it an addition-for-subtraction error | Marked as disputed and dropped from the comparison | 03 group B, 04 ref_8 and ref_9, 06 | B-01, B-05 | no |
| 3 | Fig. 5 count of opposite signs | 8 of 13 | 03 group E, 06 | E-02 | no |
| 4 | Fig. 4b values at 80 K and the example built on them | Values and example replaced | 00, 03 group C | C-01, C-03 | see 8 |
| 5 | Range of α_xx at 150 K; D-03 fit statistics; two α/T values; Ref. [8] value at 50 K; Ding range and gain | Corrected as in section 2 | 03 groups A, B, C, D; 05; 06 | C-01, D-03, D-06, A-07, B-01 | no |
| 6 | D-12 said σ(E) varies smoothly at E_F; SI Fig. S6 has a maximum there | Reworded | 03 group D | D-12 | no |
| 7 | D-09, D-10, D-11 listed as blocked although each fails on its own grounds too | "Blocked by" lines removed (dependencies stay in the registry) | 03 group D | D-09, D-10, D-11 | no |
| 8 | C-01 rated against a caveat the paper states | Supported | 03 group C, 06 | C-01 | yes |
| 9 | D-11 severity; D-06 confidence | Minor; Medium. Issue I-5 moved to the minor list and I-6 renumbered I-5 | 03 group D, 06 | D-11, D-06 | no |
| 10 | E-05 Contradicted with κ unmeasured | Unsupported | 03 group E, 06 | E-05 | yes |
| 11 | Claim quotes not verbatim in the text | As in section 3 | 02 | A-04, A-07, A-08, D-04, D-07, D-13 | no |
| 12 | Three sources missing from the table; limits text said no published version was read | C-013 to C-015 added; limits updated | citations.json, 06 | — | no |
| 13 | Published version's data statement and abstract wording incompletely described | Added | 00, 05, 06 | — | no |

Final sweep: no source is marked as an error. A search of the phase files found no remaining use of the corrected values.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them:

- C-012 (He et al.): only the statement that no MnBi angle values were found in the preprint; Fig. 5's MnBi bars stay unchecked.
- C-014 (correction to Ref. [42]): only the note in the reference triage that a correction exists.

Not checked in this phase: figure readings that no Critical or Major finding rests on, beyond those in section 2, and the background references checked for their record only.
