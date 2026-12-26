# Verification log

Done in a fresh context: yes (a separate agent with the phase files, not the reasoning that produced them)
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-003 | Huang et al. 2017 | full_text | error | unsupported | patched: wording in C-04, ref_42 and synthesis I-3 narrowed to what the source says; C-04 verdict unchanged |
| C-008 | Emtsev et al. 2008 | metadata | could not open | | kept, marked unverified |
| C-010 | Kern et al. 2023 | metadata | could not open | | kept as record only |
| C-011 | Heinz 2013 (book chapter) | none | could not open | | C-07 changed to Cannot Evaluate |
| C-012 | Fadley 1984 | none | could not open | | kept, marked unverified; B-10 does not rest on it |
| C-013 | Yeh and Lindau 1985 | metadata | could not open | | kept, marked unverified |

Valid: C-001, C-002, C-004, C-005, C-006, C-007 (6 sources).

Re-opened in this phase: C-001 (text downloaded in this run), C-003, C-005 (abstract), C-002 (abstract), C-007 (text). C-004 and C-006 were checked against their recorded quotation and URL. Record lookup: all identifiers matched except one rate-limited lookup (C-006), which was repeated and found the record. C-011 has no identifier. The −2.2 eV value was again not located in the text of C-007.

## 2. Numbers

V0 = 15.95 eV, φ = 4.16 eV, k∥ = 1.703 Å⁻¹, k_z = sqrt(0.26247 (hν − φ − E_B + V0) − k∥²).

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-07, I-2 | n = 3, 2, 1 | 3.493, 1.970, 0.611 Å | d = πn/k_z, E_B = 0 | yes |
| B-07, I-2 | n = 1 would give 1.16, 0.99 Å | 1.164, 0.985 Å | π/k_z | yes |
| B-07 | E_B = 1.25 eV gives 3.56 Å | 3.574 Å | same | no; corrected to 3.57 |
| B-07, I-2 | 3.48 Å orders at 50, 78, 112, 153 eV | 50.2, 78.1, 112.3, 152.7 eV | hν = ((πn/d)² + k∥²)/0.26247 + φ + E_B − V0, E_B = 1.25 | yes |
| B-07 (added) | 1.97 Å orders 3 and 4 | 86.5, 154.3 eV | same, E_B = 0 | added |
| B-07 | 54 eV gives 3.35 Å at n = 4 | 3.354 Å | E_B = 1.25 | yes |
| B-08 | 3.24 Å, n = 3 gives 31.5 eV; 1.2 σ | 31.5 eV; 0.25/0.209 = 1.20 | as above; sqrt(0.20² + 0.06²) | yes |
| B-09 | V0 = 16.2, 14.8, 10.0; 17.4, 16.1, 11.2; 20.5 eV | 16.15, 14.81, 9.95; 17.40, 16.06, 11.20; 20.45 | inverted formula | yes |
| B-10, I-2 | 1 rad moves d by 0.19 Å | 0.185 to 0.190 Å | 1/(2 k_z), k_z = 2.70 | yes |
| C-08 | about 115°; 108° needs V0 near 10 eV | 114.5°; 107.8° | θs = 180° − 2θi, E_B = 1 eV | yes |
| D-02, I-4 (now §4) | mask stripes overlap near −0.22 eV | half-width 7 × 0.065/2 = 0.23 eV from E_D ≈ −0.45 eV | stripes of width 0.065 Å⁻¹ at ±(E−E_D)/v overlap when 2\|E−E_D\|/v < 0.065 | yes |
| D-04 | 91 scans | 91 | (200 − 20)/2 + 1 | yes |
| C-01 | I_π falls by order 100 | about 30 from 27 eV, about 100 from 40 eV | read from Fig. 5(e) | partly; reworded |

Peak energies for B-03 (Fig. 3(f)) and the Fig. 5(f) ratios were re-read from the figures and agree.

## 3. Quotations

All 36 claim texts were matched mechanically against the paper's plain text: 33 exact, 1 as words only (D-08), 2 not found (A-01, D-01). The last three were compared by hand; each is verbatim, broken by hyphenation, symbols or a page break. All Critical and Major claim texts are among the exact matches.

## 4. Consistency

`claims.json` was built from the registry and blocks. The synthesis table was updated for every change below. No other difference was found. Group summary counts in Phase 3 were updated.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-05 | "Multiple resonances" means the three the freestanding model lacks | no | verdict lowered, Contradicted to Unsupported; Critical kept | Sec. IV A and V attribute only 27, 38 and 100 eV to the substrate. The interlayer origin is still not shown, because a model without other layers cannot confirm it |
| B-06 | Those peaks are absent from the freestanding model and a deep trLEED depth is needed | yes, B-06 | none | — |
| B-07 | n follows from matching known spacings; only Eq. (5) is needed | yes, B-07 (free n, missing orders) | none | — |
| B-08 | 3.49 Å agrees with 3.24 Å within uncertainty | yes, B-08 | kept Critical: with a free, unstated n the compatibility is not independent agreement | — |
| B-09 | The text presents the trend as an effective value | yes, B-09 | none | — |
| B-10 | Sec. IV A names phase shifts as future work | yes, B-10: the distances are still quoted to ±0.003 to ±0.06 Å | none | — |
| C-02 | The ratio rises at all five binding energies; polarization is discussed | yes, C-02 | none | — |
| C-04 | It is offered as an expectation | yes, C-04 | none | — |
| C-07 | The statement is Heinz's | no: the chapter was not read | verdict changed to Cannot Evaluate, confidence Low; Major kept | — |
| C-09 | Initial-state contributions are not excluded, as stated | yes, C-09 | none | — |
| D-02 | The paper says only that the feature coincides with the known energy | partly | verdict raised to Partially Supported; severity lowered to Minor | Sec. IV C ("near the energy of the known E2g EPC kink"); Sec. V draws no conclusion on coupling, so every conclusion stands |
| D-03 | The sentence is only an introductory aim | yes, D-03 | severity lowered to Minor (verdict unchanged) | Sec. V and the Abstract do not mention an optimal energy; removing the Sec. I sentence leaves every conclusion standing |
| D-05 | Sec. IV C says energies were insensitive to fit constraints | partly | answered in the block: neither constraints nor test are shown | — |
| D-07 | Flat dispersion and agreement with earlier work and DFT | yes, D-07 | none | — |
| E-01 | Replicas and interface states show the substrate | yes, E-01 (that narrower form is granted) | none | — |
| E-02 | It is offered as an extension to try | yes, E-02: the Abstract calls it a crucial framework | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Contradicted did not allow for the paper's narrower reading | Unsupported | group_B, synthesis, claims.json | B-05 | yes |
| 2 | Verdict rested on an unread chapter and judgement | Cannot Evaluate, Low | group_C, ref_46, synthesis, claims.json | C-07, C-09 text | yes (C-07) |
| 3 | Energy coincidence treated as unsupported | Partially Supported, Minor | group_D, ref_48, synthesis, claims.json | D-02 | yes |
| 4 | Severity above the rubric test | Minor; D-02 and D-03 moved from §3 to §4 of the synthesis | group_D, synthesis, claims.json | D-03, D-02 | no |
| 5 | Source C-003 described beyond what it says | narrowed wording; status corrected | group_C, ref_42, synthesis, citations.json | C-04 | no |
| 6 | 3.56 Å | 3.57 Å; 1.97 Å predicted orders added | group_B, synthesis | B-07 | no |
| 7 | "Order 100" fall in I_π | "tens to about 100" | group_C | C-01 | no |
| 8 | Duplicated "et al." in the sources table | removed | synthesis | none | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-008 (buffer-layer energies, D-05, D-07, D-08), C-010 (earlier photon-energy work, A-04), C-011 (scattering-factor trend, C-07), C-012 (phase-shift background, B-10, checklist), C-013 (cross sections, D-08, D-09). No Contradicted verdict or Critical severity rests on them.
