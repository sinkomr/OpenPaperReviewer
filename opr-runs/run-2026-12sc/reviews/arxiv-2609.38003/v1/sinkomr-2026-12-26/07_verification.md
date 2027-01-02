# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-013 | Author Correction to reference [9] | metadata | could not open | none | kept as unverified background; nothing rests on it (publisher returned HTTP 503) |

Valid: C-001 to C-012 (12 sources). Records matched with `verify_citations.py`; each recorded quotation was found in the downloaded text. C-003 and C-004 were read again around the passages used. C-003 was cited correctly but its onset value (a 20 nm film at 200 K) had been applied without saying so; the statement was narrowed (corrections 1). C-013 was cited in Phase 1 and the synthesis without a table entry; added.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-04, I-2 | 18.7 and 19.2 µA against 29.1 µA, 35 % lower | 18.65, 19.15, 29.1; 34 to 36 % | Fig. 3b: (17.5+19.8)/2, (20.6+17.7)/2; Fig. 3a: (31.2+27.0)/2 | yes |
| B-05, C-06 | η −18, −11, −6 %; +16, +6, +8 % | same | Fig. 3d, new 350 dpi crop | yes |
| C-06, I-1 | R_even zero crossings ±1.3 to 1.45 T; +0.4 and −0.3 Ω at ±1 T | about −1.3 and +1.5 T; +0.4, −0.3 Ω | Fig. 4c | yes, within reading error |
| C-06 | at least ten times smaller | 13 or more | 1.3 T / 0.1 T | yes |
| B-07, I-5 | −3 %, −4 % at ∓1 T; up to 16 % | same | Ext. Data Fig. 4a | yes |
| B-07 | opposite signs from about 0.03 to 0.2 T | about 0.05 to 0.2 T | at ∓0.03 T: +2.5 % and +14.5 % | no; corrected |
| D-01, I-2 | 83 µT; 0.1° at about 50 mT | 82.8 µT; 48 mT | Φ0/(5 µm)²; 83 µT / sin 0.1° | yes |
| D-02 | µ0 M ≈ 0.8 mT, about nine times 83 µT | 0.76 mT, 9.2 | 3e-3 µB × 2.17e28 m⁻³ × µ0 | yes |
| A-02 | 2.7e-3 µB/Mn | 2.75e-3 | 1.08e13 µB / 3.9e15 Mn | yes |
| A-08 | BCS Tc 1.12 K | 1.12 K | 0.17 meV / (1.764 k_B) | yes |

## 3. Quotations

All 31 claim texts were compared with the paper's text by `build_claims.py`: 27 exact, 2 as words only (B-01, E-01), 2 not found (B-03, B-07). B-03 and B-07 were checked by hand: they are broken by superscripts and a page break, and are verbatim and correctly located (p. 4; pp. 4–5).

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` after the corrections below (checked by `validate_review.py`).

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-05 | R_even distinguishes opposite Néel states (ref. [22]) and shows two branches | partly | answered: geometry statement narrowed; R_even sign is not unique to ±L; no calibration | — |
| C-06 | "Polarity dependence" means only opposite values for opposite polarity; the diode film may switch at lower field | no | answered with evidence (block); verdict and severity kept | — |
| C-07 | Shared axis anisotropy plus history dependence | yes | none | — |
| D-01 | A superconductor-free film shows the same axis anisotropy, which flux would not track | yes (D-01, B-08) | none | — |
| D-03 | Symmetry, diode reversal and reference remanence together | partly | answered in block; mirror argument weakened; verdict kept on C-05, C-06, D-01 | — |
| E-03 | Bulk symmetry gives no spin splitting and the SQUID bound is small | yes | none | — |
| B-04 | The sentence compares the two prepared polarities, whose means agree | no | answered in block: common suppression is several times the asymmetry | — |
| B-05 | The sign does follow polarity; "continuously" is wording | partly | kept Major: the rubric's headline rule requires Major for a headline claim held only in narrower form | — |
| B-07 | "Qualitative dependence on axes" means structure for [100], flat for [010] | no | verdict lowered, Contradicted to Partially Supported; severity Major kept | Ext. Data Fig. 4a,b: polarity-dependent signs at 0.05 to 0.2 T for [100], none for [010]. The narrower axis anisotropy survives; reversal at 1 T does not |
| B-08 | The claim is hedged ("suggests") and the reference film shows the same axes | yes | none: chip tilt is not addressed by either | — |
| D-02 | The paper says only "disfavors", and the bound is far below one uncompensated plane | no | severity lowered, Major to Minor | p. 6 ("disfavors ... uncompensated magnetization") and Methods p. 7 (bound against 0.1 µB/Mn). The conclusion survives with a caveat about local fields |
| E-04 | "Provides a route" is a prospect | yes | none: the premise "is encoded in" is asserted | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Spin-flop onset of 1.5 T given without its film (20 nm) and temperature (200 K) | Range of about 1 to 2 T with films, temperatures and limits stated | group_C, ref_27, 06 | C-06 | no |
| 2 | Mirror argument presented as a symmetry conflict | Stated for a uniform L exactly along [100]; off-axis arrows in Ext. Data Fig. 5 and imperfections noted | group_B, group_D, 06 | D-03, B-07 | no |
| 3 | Longitudinal-signal statement did not say its model or the limits | Model, geometry used in the source, and other symmetry-allowed mechanisms stated | group_C | C-05 | no |
| 4 | "Sign changes more than once" on the blue branch of Fig. 3d | One opposite-sign point per branch; sign follows polarity from about 0.02 T | group_B, 06 | B-05 | no |
| 5 | Lower limit of polarity-dependent signs on the [100] bar | 0.05 T | group_B, 06 | B-07 | with 6 |
| 6 | B-07 rated Contradicted although the axis anisotropy recurs | Partially Supported | group_B, 06 | B-07 | yes |
| 7 | D-02 severity | Minor; moved to section 4 | group_D, 06 | D-02 | no (severity) |
| 8 | Correction notice to reference [9] had no citation entry | C-013 added, unverified | citations.json, 01, 06 | none | no |
| 9 | Duplicated wording in citation notes | Removed | citations.json | none | no |

Final sweep: after corrections, no phase file uses a source marked as an error (none is).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-013, the note in section 6 of the synthesis that reference [9] has an author correction. No verdict or severity rests on it.
The historical remark in A-04 is recollection, labelled as such.
