# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source had an error or could not be opened.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001, C-002, C-003, C-004, C-005, C-006 (6 sources).

The record lookup matched C-001, C-002, C-003 and C-006. It flagged the year of C-004 (preprint 2025, journal 2026); the journal DOI record agrees with the reference as cited. C-005 was also checked against its journal DOI record. Quotations for C-001 to C-005 were matched in the downloaded texts and C-006 in its abstract. For F-01, the axes of the phase diagrams in Ref. [34] (arXiv) were looked at again: they cover electron filling only.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-07 | 146 nm at 15.5 mT | 145.7 nm | (2.068e-15 / (2π × 0.0155))^½ | yes |
| C-07 | 467 nm needs 1.5 mT | 1.51 mT | Φ0 / (2π × (467 nm)²) | yes |
| C-07 | about 200 nm at 8 mT | 203 nm | (Φ0 / (2π × 0.008))^½ | yes |
| C-07 | Fig. 2e low to about 8 mT | confirmed on the image | colour scale, 600 dpi | yes |
| C-06 | about 6 × Pauli field | 6.0 | 2 / (1.86 × 0.18) | yes |
| Methods, Topic 3 | 3.5 mT for 0.1° tilt | 3.49 mT | 2 T × sin 0.1° | yes |
| D-07 | U differs by about 9% | 9.2% | λ = a/(2 sin θ/2): 11.75 / 10.76 nm | yes |
| E-04 | expected 0.0867 per T; lines 7% shallow | 0.0867; 0.930 | 3e/h ÷ 8.37e11 cm^-2; 0.0806 / 0.0867 (slope not re-read) | yes |
| C-04 | g ≈ 0.95 | 0.95 | 0.023e12 / (e × 1 T / h) | yes |
| B-03 | 300 mK resistance 125–195 Ω at ν = -1.9 to -2.25 | about 140–200 Ω | Fig. 2b re-read at 600 dpi | no, corrected |

## 3. Quotations

All 42 claim texts were matched against a non-layout extraction: 39 exactly; B-06 and D-03 as words only (subscripts and superscripts); A-03 not matched because of a hyphen at a line break. All three were compared by hand and are verbatim. Claim locations agree with the text.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below. `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-03 | The paper says the resistance stays finite; it still falls by most of its value. | partly | severity lowered, Major to Minor | p. 3 states the finite residual; Fig. 2b and inset show R falling to 15–30 Ω for ν = -2.1 to -1.8, and Fig. 2b by about 80% at -2.13. The pocket and its midpoint Tc stand; the number needs a ν range. |
| B-04 | The dome is also seen in the critical current. | no | severity lowered, Major to Minor | Fig. 2f (p. 10): Ic shrinks toward ν = -2.3, so the shape stands; RN values and criterion dependence are a caveat. |
| B-06 | The value is quoted as approximate and a curve follows V ∝ I³. | partly | verdict raised to Supported, Major to none | Fig. 2d (p. 10): a measured curve follows the slope-3 line over about 5–9 nA. The claim says ≈; the missing window and uncertainty remain as a note. |
| B-09 | It is called only a signature, and Fig. S4 has more maps. | yes, B-09 | none | — |
| C-01 | The region stays resistive and grows with B∥, as a spin-polarized insulator would (p. 3, Fig. 3a). | yes: this is not an insulating temperature dependence | none | — |
| C-07 | Fig. 2e may be at another gate point; Fig. S6 holds the fits. | yes, C-07 | none | — |
| C-08 | The data are in the supplement. | yes: not posted | none | — |
| C-09 | A shorter ξGL conventionally means tighter pairs. | yes, C-09 | none | — |
| D-01 | νH − ν0 ≈ 2 at 0.4–0.6 T and divergences show reconstruction. | partly | answered in the synthesis: it holds at field, not at zero field | — |
| D-02 | 3.5 holds over the low-resistance part of the pocket (Fig. 2b, 2f). | no | block and synthesis corrected; rating kept, since polarization still does not follow | — |
| D-03 | A sign change at the resistance peak is what an incipient insulator gives; 2 holds on both sides. | no | verdict raised to Supported, Major to none | Fig. 3g and 3i (p. 11), p. 5: the divergence sits at the 0.6 T resistance maximum, with νH − ν0 about 2.0–2.5 around it. The claim says incipient. |
| D-04 | The data are in Fig. S12. | yes: not posted | none | — |
| D-05 | Fig. 2a shows the two regions exchanging with D. | yes, D-05 | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A limitation the paper states was rated Major | Severity Minor | group_B, synthesis | B-03 | no |
| 2 | Dome caveat rated Major; Fig. 2f support omitted | Severity Minor | group_B, synthesis | B-04 | no |
| 3 | Missing fit window and uncertainty treated as narrowing the claim | Supported; synthesis issue removed | group_B, synthesis | B-06 | yes |
| 4 | Sign change at the resistance peak read as against the claim | Supported | group_D, synthesis, methods | D-03 | yes |
| 5 | D-02 said 3.5 was a minimum near one edge only | Value holds on much of the pocket; objection is to the inference | group_D, synthesis | D-02, D-01 | no |
| 6 | 300 mK resistance range slightly off | About 140–200 Ω | group_B, synthesis | B-03 | no |
| 7 | A textbook author given from recollection, with no citation entry | Recollection removed | checklist, synthesis | none | no |
| 8 | Weak quotation for C-006; A-05 missing from its uses; record notes for C-004 and C-005 | Updated | citations.json, ref_39 | F-01, A-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. [39] (C-006) was read as an abstract only, which limits what can be said about its full text. Background references not used by the review were not opened.
