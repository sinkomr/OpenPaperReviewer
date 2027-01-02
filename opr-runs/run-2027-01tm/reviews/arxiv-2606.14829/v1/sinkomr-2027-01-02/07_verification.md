# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List of sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Středa (1982) | abstract | could not open | — | stays unverified; only the checklist uses it, no finding rests on it |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007, C-008, C-009, C-010, C-012 (11 sources).

How checked: record lookup on all 12 (11 matched; C-002 flagged on first author, compared by hand with the copy's title page: correct, Shuichi Murakami). For the Major and Contradicted findings the copies were reopened: C-001 (abstract and the single-parameter gap-closing argument), C-002 (abstract and the 2D/3D contrast in the text), C-003 (the θ₂ ≈ 3.3° overlap passage), C-004 (Extended Data Fig. 4, read from the page image: about 20 kΩ at ν = 2, E = 0.02 V/nm, rising to about 33 kΩ at 2 T in-plane, no dip near E = 0), C-005 (abstract quotation). For C-006 to C-010 and C-012 the recorded quotations and access levels were kept; they were not reopened at the publisher in this phase.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-05, n_M at 3.65° | 4.35 × 10¹² cm⁻² | 4.354 | a = 0.328 nm, L = a/(2 sin θ/2), n = 2/(√3 L²) | yes |
| C-05, n h/eB | 5.7 … 16.3 | same | n = 0.43 n_M; plateau fields re-read from Fig. 2c: 13.55, 10.1, 7.95, 6.55, 5.6, 4.75 T | yes |
| C-05, excess over N | "near 3 (2.5–3.3)" | 2.1–3.3 | fan slopes of Fig. 2d give n_M h/e ≈ 170 T (4.12 × 10¹²): excess 2.1–2.4; 3.65°: 2.7–3.3; 3.70°: 2.9–3.8 | no, corrected |
| C-05, line "3" at 14 T | slope 3 gives ν = −1.77 | B needed ≈ 24 T for ν = −1.57 | 0.43 × 170 T / 3 | yes in substance |
| C-02, hole lines against 3.65° | agree to 5–10 % | all about 6 % steeper in density | line ends read from Fig. 2d at 600 dpi | restated |
| C-06, Zeeman count | 3, 9, 15, 21 | same | K levels (n+1)ħω, K′ levels nħω, each three-fold: one group of 3, then groups of 6 | yes |
| E-08, intercepts | 3.29–3.32° | 3.294, 3.322 | linear fits to arrow and star values | yes |
| E-03/E-06 peak values | ED Fig. 7 | same within reading error | page image | yes |
| B-02 | 15 and 10.5 kΩ; 11.5 and 5.3 kΩ | same | Fig. 1f, ED Fig. 7f; ED Fig. 6a reads about 14 and 11 | yes |
| D-01 | 2.0→1.4; 2.9→3.2 kΩ | same | Fig. 3c, ED Fig. 5c | yes |
| D-02 | factor 4.7 | 4.7 | 16/3.4 | yes |

## 3. Quotations

All 38 claim texts were matched mechanically: 15 exact, 3 as words only, 20 not found (mathematics and symbols). Checked by hand for the Major and Contradicted findings: B-02, C-05, E-06, E-09, F-03 (F-03 and E-06 against page images, confirming C2x); all verbatim. Not checked by hand: B-01, B-03, B-05, C-01, C-02, C-03, C-04, C-08, D-02, D-03, D-04, E-01, E-03, E-07, F-04, F-05, F-06, F-07. Quotations from C-001, C-002, C-003 agree with the copies.

## 4. Consistency

`claims.json` was built from the registry and the blocks. The synthesis table was updated for A-03, B-02, D-01 and E-03; the validator confirms agreement.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-03 | p. 6 already says an extended phase needs a protecting symmetry, so broken inversion is only part of the argument | no | answered in the block; confidence High → Medium | — (the proposed symmetry fails, F-03) |
| B-02 | "nearly" covers 20 %; ED Fig. 6a reproduces Fig. 1f; nonlocal and in-plane data show edges | partly; ED Fig. 6a was missing | answered with evidence; confidence High → Medium | — |
| C-05 | odd Rxy values are calibration-independent; a poorly conducting pocket holds the extra density | no | answered in the block; magnitude of offset corrected | — |
| C-06 | only "consistency" is claimed | no | claim text moved to the assertive p. 2 and Conclusion form (π Berry phase); p. 4 wording noted as supported on the hole side | — |
| D-01 | true in the 3.65° device the sentence is about; second device's rise is slight | no | headline flag removed; severity Major → Minor | p. 5 and Fig. 3c (3.65° device, falls on cooling); the Conclusion rests on the fans and phase diagram, not on the sign of dR/dT |
| E-03 | 3.89° may need a larger field; no conclusion uses it | no | headline flag removed; severity Major → Minor | Fig. 5 and p. 5: the boundary is drawn from Ec up to 3.65° only |
| E-06 | a further transition at larger field is possible | no | answered in the block | — |
| E-08 | "≈" and agreement with the zero-field bracketing and theory | yes in part | none | — |
| E-09 | the diagram covers the measured range | yes (I-4) | none | — |
| F-01, F-02 | Dirac reading is the simplest that gives six-fold half-integer levels | yes (I-1) | none; Zeeman alternative qualified | — |
| F-03 | protection holds at small field where gaps are below the broadening | yes (Alternatives) | strengthened with an argument at zero field | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Electron-side excess stated as "near 3" with range 2.5–3.3, and an "odd offset" inference drawn from it; both depend on the angle calibration | Range 2.1–3.3; inference removed; authors' reply added | group_C, 05, 06 | C-05 | no |
| 2 | Fan slopes' disagreement with the 3.65° density understated | Recorded as about 6 %, noted under calibration | group_C, group_E, 05, 06 | C-02, E-08 | no |
| 3 | Zeeman alternative omitted that it needs a band edge at ν = −2 with no gap above broadening | Added | group_C, 06 | C-06, F-01 | no |
| 4 | C-06 judged a "consistent with" sentence Partially Supported while saying consistency holds | Claim text changed to the π Berry phase assertion | registry, group_C, 06 | C-06 | no (claim changed) |
| 5 | A-03 implied C2T of the kind p. 6 proposes would permit an extended phase | Restated: a symmetry acting at every momentum | group_A | A-03 | no; confidence lowered |
| 6 | F-03 treated C2xT as adequate at zero field | Added argument that it does not pin crossings there either | group_F, 06 | F-03 | no |
| 7 | Ref. 39 described as "within about 15 %" without a recorded basis | Reworded to its own "nearly quantized" | group_B | B-02 | no |
| 8 | ED Fig. 6a's agreement with Fig. 1f omitted | Added | group_B, 06 | B-02 | no |
| 9 | Ec described only as a resistance maximum | "maximum or plateau onset" | group_E, 06 | E-06 | no |
| 10 | D-01 and E-03 flagged as headline claims | Flags removed; Major → Minor; moved to minor points | registry, group_D, group_E, 06 | D-01, E-03 | severity only |

Final sweep: no source is marked as an error; a search of the phase files found no remaining use of the withdrawn statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Středa 1982), used only to frame checklist item P-8; the findings use the relation as the paper writes it.
