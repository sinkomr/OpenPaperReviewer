# Verification log

Done in a fresh context: yes
Web access: yes (record lookups run in this phase; source text read from the copies opened earlier in this run)

## 1. Sources

No source's result is error or could not open.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|

Valid: C-001 to C-012 (12 sources). `verify_citations.py` matched all 12 records (first author and year; titles with mathematical markup compared by eye). Each recorded quotation was found in the source text: seven mechanically, five (C-001, C-002, C-003, C-010, C-011) by hand because of column layout or hyphenation. C-001 Table II and Fig. 5 were re-read from page images. Published versions were not opened except C-004.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-03, I-1 | four surface parities all −1 | all −1 | XSb2 Π21: Γ−, N+, N′+, Y+, Z−, M−, M′−, L+; pairs differing by (111): Γ·L, N·M′, N′·M, Y·Z = −1 each; ν = (0;111) reproduced | yes |
| C-03 index basis | (20-1) ≡ Gν mod 2 | yes | paper primitive (1,−1,−1); Xu's a = a′+b′, b = −a′+b′ gives (1,1,−1); both ≡ (1,1,1) mod 2 | yes |
| E-01, I-2 | G ≈ 4000 S; 280 S; t < 0.2 nm | same | σ = 4e7 S/m × 1e-4 m; 0.07 × 4000 S; 10 e²/h = 3.9e-4 S, /0.07 = 5.5e-3 S, /σ = 0.14 nm | yes |
| E-01 bulk correction | 8e2 S/m, 2e-5 | 830 S/m, 2.1e-5 | e²/(2π²ħ) = 1.23e-5 S × sqrt(eB/ħ) = 6.75e7 m⁻¹ at 3 T | yes |
| E-03 surface sheet | 1e-6 of bulk at 100 e²/h | estimate was not generous | Drude: 2 × 3.87e-5 S × (4e10 m⁻¹/2π) × 1e-6 m ≈ 0.5 S; /4000 S = 1.2e-4 | replaced |
| B-05, I-5 | G = 1.24 Å⁻¹; Δkz 0.84–1.03 | same | d(20-1) = 5.07 Å; kz = 0.5123 sqrt(hν − 4.4 + V0): 54→84 eV: 0.96, 0.87, 0.84; 40→68 eV: 1.03, 0.90, 0.86 (V0 = 0, 15, 20 eV); marked energies checked on Fig. 3a | yes |
| D-05, I-6 | in-plane/normal ≈ 0.6 vs 0.02 | same | Fig. 4c: +2.0 and −1.25 mΩ, 2.0/3.25; Fig. 4d at 6 T: ≈13%/≈640% | yes |
| D-01 | 1440%, 850%, 840% | same | Fig. 4g at 7 T: σxx ≈ 4.1e6, σxy ≈ −0.9 to −1.0e6 S/m, ρxx = 23 µΩ cm, ρ0 = 2.44 µΩ cm | yes |
| D-02, E-06 | 39.4e6, 3.6e6 S/m, 7.1 µΩ cm, 920% | same | two-band formulae with the quoted n, µ | yes |
| A-02 | 2θ = 17.5° | 17.5° | d = 5.07 Å, λ = 1.5406 Å | yes |

## 3. Quotations

Claim texts matched with `build_claims.py` against the plain text: 29 exact, A-01 as words only, B-01 and B-03 not matched because figures and page breaks split them. All three were read by hand and are verbatim.

## 4. Consistency

No claim differed between its block, the synthesis table and `claims.json` before the changes below; `claims.json` was rebuilt afterwards. The figure file `figures/fig4b_4d.png` had clipped axis labels and was re-cropped.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-03 | Earlier work reports weak-topology states on this face; states are observed | yes: existence is not protection | none | — |
| E-01 | Same cusp shape is read as WAL in cited semimetals; thickness unstated | yes: size argument holds over any plausible thickness | none | — |
| E-03 | Surface states are seen by ARPES and the cusp appears only near in-plane field | partly | answered with evidence (classical surface conductance added) | — |
| E-07 | Follows from C-03 and E-01 | yes | none | — |
| E-10 | "Platform" is an outlook | yes: it rests on the failed premises | none | — |
| C-02 | Wording is "indicating", "suggesting"; dichroism can couple to spin [56]–[58] | yes: still presented as a headline result; geometry and final state not excluded | none | — |
| A-05 | Compensation is taken from the two-band fit, with ARPES agreeing on carrier types | no | finding withdrawn: verdict raised to Supported, severity removed | Sec. IV, "This near perfect electron-hole compensation agrees with the ARPES results"; Fig. 4g. Near compensation and large MR stand |
| B-01, B-02, B-04 | The streak at positive kx is vertical over more than one kz period | yes, acknowledged in I-4 | none: "entirely" and "open" still need fitted positions | — |
| B-05 | Free-electron final state is approximate | yes | none | — |
| C-04 | Surface states on these cuts were reported before | yes | none | — |
| D-01 | Fig. 4b itself shows the value | no | verdict and severity lowered (Contradicted/Major to Partially Supported/Minor) | Sec. IV, Fig. 4(b). Samples per panel are unstated; the large MR and E-06 stand with either value |
| D-05 | Claim describes Fig. 4d only | yes: Fig. 4c conflicts for the same orientation; one of D-03/D-05 data is wrong | none | — |
| E-02 | [62] does support the attribution | partly | severity lowered (Major to Minor) | Sec. IV cites [62] with [32] and rests on Fig. 4e; a citation correction changes no conclusion |
| E-04 | Wording is "influenced by"; [32] also reads it so | yes: no nodes shown, jetting not excluded | none | — |
| E-08 | Bulk role is shown | yes | none: the surface half is unshown | — |
| E-09 | Earlier work is acknowledged; transport impact is new | partly | severity lowered (Major to Minor) | Sec. IV, "Though the electronic and transport properties of TaSb2 [29, 32, 36] have been previously investigated"; Conclusions claim no priority |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A-05 faulted a link the paper attributes to transport | Supported, no severity | group_A, synthesis, claims.json | A-05 | yes |
| 2 | D-01 verdict and severity too strong | Partially Supported, Minor, Medium confidence | group_D, synthesis, claims.json | D-01 | yes |
| 3 | E-02 severity too high | Minor | group_E, synthesis, claims.json | E-02 | no |
| 4 | E-09 severity too high | Minor | group_E, synthesis, claims.json | E-09 | no |
| 5 | Surface conductance bound did not follow from the interference estimate | Drude estimate added | group_E, synthesis | E-03 | no |
| 6 | D-05 inconsistency relied partly on Fig. 4e | independent check added | group_D | D-05 | no |
| 7 | Figure crop clipped labels | re-cropped | figures/fig4b_4d.png | — | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Published versions of preprint-read sources were not opened; for [32] (C-005) E-02 rests on the preprint.
