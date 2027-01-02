# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

No source has result error or could not open.

Valid: C-001 to C-009 (9 sources). Records of all nine matched by `verify_citations.py` (C-008's title compared by hand). Recorded quotations were matched against the downloaded copies; C-002 and C-007 were confirmed by eye, where accents and line breaks defeat the match. The copies used for C-009 and the Fig. 3 of C-003 were opened for the physics checks. Added to the notes of C-009 and C-003: the two further statements now relied on.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| E-06, I-1 | ωτ = 120–1200; (ωτ)⁻² suppression | ω = 1.22e15 s⁻¹, ωτ = 122–1215 | arithmetic agrees; but (ωτ)⁻² is not the scaling of the circular term, which is ωτ²/(1+ω²τ²) → 1/ω | no (physics), corrected |
| E-09, I-1 (new) | 1.3 nA per nm of D | 1.30 nA | I = 40 µW/(π (2.25 µm)²) = 2.5e6 W/m²; E0² = 2I/cε0 = 1.9e9; e³DE0²/(2ħ²ω) = 2.9e-4 A/m at D = 1 nm; × 4.5 µm | new |
| E-05 | 1.4e13 photons/s, 2.3 µA, 1.3e-3 | same | 40 µW × 0.046 / 1.28e-19 J; × e; 3 nA / 2.3 µA | yes |
| A-03 | 0.23 V/nm | 0.232 | n_s = 2.56e16 m⁻²; e n_s / 2ε0 | yes |
| B-07 | 45–170 % at ν = −2 (Vph −6 to −22 µV) | −6.5 to −23 µV on an enlarged crop; 43–155 % | 10 µV / Vph | yes, within the stated ±3 µV |
| I-3, C-03 | about 5 % linear residual | 5.2 % for 3° retardance error | sin 3° | yes |
| E-01, E-03, E-04 | values of Fig. 1b at ν = −2: −44, −28, −11, +7, +25 | same to reading accuracy | Fig. 1b image | yes |
| E-02 | opposite signs over about −1.5 to −1.1 for γ ≤ 105° | the upper end depends on γ (−1.0 to −1.3) | Fig. 1b image | reworded |

## 3. Quotations

Claim texts of all 51 claims were matched against the paper text by `build_claims.py` (49 exact). E-06 and F-05 were not found mechanically (symbols, line-break hyphen) and were checked by hand: both verbatim and correctly located.

## 4. Consistency

No difference between blocks, synthesis table and `claims.json` was found before the changes below; `claims.json` was rebuilt from the blocks afterwards.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| E-06 | S3.d calls δf(A) the first-order (oscillating) term; and the equilibrium dipole (S.20–S.21) gives a dc current anyway | no | answered with evidence (first reply); severity Critical → Major (second) | Eqs. (S.20)–(S.21), S3.c: the dipole term exists without pumping. Its frequency factor as printed is wrong for circular light (C-009), so a route to the conclusion survives that the paper's mechanism does not supply |
| E-07 | The proportionality to D is not needed if the standard intraband term acts | no | severity Critical → Major | same as E-06 |
| E-09 | A flat-band dipole gives circular current at 0.8 eV directly; Sec. II words it as a suggestion | no | verdict Unsupported → Partially Supported; severity Critical → Major | Eqs. (S.20)–(S.21), Fig. 1b, Sec. II p. 2: a possible, partly consistent contribution survives; "reveals" does not. Magnitude rests on the reviewer's estimate and C-003, not on the paper |
| D-01 | The stack differs top and bottom, which removes in-plane C2 and C2v | no | verdict Contradicted → Partially Supported; severity Major → Minor | Fig. 2a; Sec. IV p. 4, "asymmetric encapsulation by hBN and WSe2": for this device C1h or C1 is the complete list, so the conclusions stand |
| E-02 | Sec. II says a background takes positive fillings all positive | partly | answered in the block; kept Major | — |
| E-03 | The sign change near −2 refers to the spread over γ | partly | answered in the block; kept | — |
| E-05 | Sec. IV p. 6 itself grants large interband contributions | yes | passage cited; kept | — |
| E-01 | The agreement is claimed only as qualitative | yes | none | — |
| C-03 | Low-coherence source; null plateau; central lobe | yes | none | — |
| C-08 | Neutrality step and plateau track transport | yes | none | — |
| D-03, D-04, F-05 | Conditional on CPGE; C1 offered as an attribution | yes | D-04: in-plane C2 removed as an alternative; severity kept | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | The intraband dipole term was treated as suppressed by (ωτ)⁻²; its circular part falls as 1/ω, independent of τ | Text corrected, size estimate added, Critical findings re-rated | group_E, 06, 05, ref_37, citations.json | E-06, E-07, E-09 | E-09 yes; severity of all three |
| 2 | D-01 ignored the top-bottom asymmetry of the stack | Re-judged; former main problem I-4 moved to minor points | group_D, 06, 05 (Topic 5, P-15) | D-01, D-04 | D-01 yes |
| 3 | E-02 gave one filling range for all angles; Sec. II caveat not answered | Reworded and answered | group_E | E-02 | no |
| 4 | E-03 and E-05 defences not stated | Added | group_E | E-03, E-05 | no |
| 5 | F-05 said the dipole assignment "fails" | "is not established" | group_F | F-05 | no |

Final sweep: no source was marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among those the review cites. References of the paper that the review does not rely on were not read.
