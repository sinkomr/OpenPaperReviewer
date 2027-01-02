# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Kuroda et al. 2017 | full_text (arXiv) | error | unsupported | Its 40(42) Ω^-1 cm^-1 is σzy, not σzx. B-04, B-13, C-03, synthesis and ref_23 corrected; status corrected |

Valid: C-001, C-003 to C-012 (11 sources). Record lookup: 12 of 12 match (titles for C-005, C-008, C-011 differ only by abbreviation or markup). Quotations for C-001, C-002, C-004 to C-011 found in the downloaded texts; C-003 (Europe PMC) and C-012 (OpenAlex) abstracts fetched again. C-011 (the paper's [18]) had not been used for the σ comparison; its Fig. 3 gives σzx about 40–55 and σzy about 60 at 300 K (read from the plot), and it is now used in B-04 and B-13.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-02 field angle | 7–10° | 7.2–10.1° | arcsin(0.10/0.8), arcsin(0.14/0.8) | yes; the geometry around it was wrong (row 1 below) |
| B-02 contact inclination | 10–17° | 10–17° | arcsin(1.7/10), arcsin(2/7) | yes |
| B-02, loop in Fig. S2b,c | 6–9° | 6–9° | arcsin(1/10) to arcsin(1.1/7) | yes |
| B-01 σyx | 12 | 11 | 2×10^-6 / (4.2×10^-4)^2 | yes |
| B-03 | 30%, 22% | 30%, 22% | 12/40, 12/55 | yes |
| A-04 B-type differences | 0.19, 0.23 Å | 0.186, 0.233 Å | (6x−5)a with x and a from C-001 Tables 1, 2 | yes |
| A-03, A-04 this crystal | 0.18 Å | 0.175 Å | 2.949 − 2.774 | yes |
| A-10 | 0.65%, 0.57% against about 0.09%, 0.07% | 0.65%, 0.57% | Tables S2, S3; Fig. 1f looked at again | yes |
| E-04 c moment | 0.25 (0.34) μB/f.u. | 0.253 (0.34) | 3×2.19×(0.194−0.271)/2; with 9.86°, 15.97° | yes |
| E-04 magnetization bound | 0.016 μB, fraction 6% | 0.018 from Fig. 2c; 0.065 if Fig. 1e χz were linear | 4.5×10^-2 × 8000 / 5585 | no: replaced by the remanence bound |
| D-06 | 1.7 standard errors | 1.67 | 11.2/6.7 | yes |

## 3. Quotations

All 43 claim texts were matched mechanically: 35 exact, 3 as words only (B-13, D-05, D-06), 5 not found (A-04, A-05, B-09, C-01, C-04). The five were checked against the page text and renders of pp. 2–4 and are verbatim; they break at a line hyphen, a figure, a column or a page, or contain symbols. The "Claim (verbatim)" lines in the scrutiny blocks quoted the evidence location and put the claim in parentheses; all were rewritten from the registry.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. E-04 was changed to Unsupported in the block, synthesis headline table, appendix and `claims.json`. No other verdict, severity or confidence differed.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 (Critical) | In-plane switching is at 0.14 T at most, far below 0.8 T; the signal has its own temperature behaviour | yes, after correction; Fig. S2b,c show a loop in the xy contacts with in-plane field | answered with evidence | — |
| E-04 (Critical) | H ∥ z selects the sign, so no structural transition is needed; small moments can go with large Hall responses | partly | verdict lowered to Unsupported (data do not show the mechanism, but do not refute the general "can"); severity stays Critical | p. 4 and Fig. 4e,f: a canted periodic state allows σyx. The headline still does not stand |
| E-05 (Critical) | The xy loop vanishes with the triangular order while local distortions persist | yes: mixing predicts the same; canting not measured below TN2 | none | — |
| E-06 (Critical) | DFT and local-structure data together support it | yes | none | — |
| A-04 (Major) | The breathing origin is only called possible | yes | none; the B-type contrast is stated as fact on p. 2 | — |
| B-04 (Major) | The baseline is the first report | yes: p. 3 cites [12, 18, 20, 23] | none | — |
| B-11 (Major) | M ∥ z shows no loop | yes: separate mount | none | — |
| B-13 (Major) | "Enhanced" means relative to the B-type work named on p. 2 | yes: kept as the narrower form | none | — |
| C-03 (Major) | A chemical-potential shift is plausible (C-001 estimates about 0.04 eV) | yes: no calculation for this crystal, and the premise fails | none | — |
| D-01 to D-03 (Major) | Fits reproduce the data at all temperatures | yes | none | — |
| D-04 (Major) | The text says the coplanar fit is inadequate | yes: it is not shown | none | — |
| D-05 (Major) | ξ describes only the noncoplanar correlations | yes: Eq. S1 has one moment with in-plane and canted parts | none | — |
| D-06 (Major) | The paper states that the posteriors are conditional | yes; the conclusion uses the result without that condition | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | A field tilt alone was said to project σzx, σyz into ρxy. With contacts in the kagome plane it cannot: the amplitude needs an inclined contact plane, the field tilt only sets the coercivity | Two-angle description; test revised; the loop in Fig. S2b,c added | group_B, 05_methods, 06_synthesis | B-02, B-11 | no |
| 2 | C-002 cited for σzx; it reports σzy | Comparison rests on C-001 and C-011; σyz comparison added | group_B, group_C, ref_18, ref_23, synthesis, citations | B-04, B-13, C-03 | no |
| 3 | E-04 bound rested on one magnetization scale; verdict too strong | Remanence bound; Unsupported | group_E, synthesis, claims | E-04 | yes: Contradicted to Unsupported |
| 4 | Claim lines in blocks quoted the location | Rewritten | 03_scrutiny | 21 blocks | no |
| 5 | Synthesis grouped B-08 with "follow the magnetization" | Reworded | 06_synthesis | B-05, B-08 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of C-002 for σzx. No source is marked as an error and still in use uncorrected.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. C-003 and C-012 were read as abstracts only; most others as arXiv versions. Not checked by measurement: contact alignment, field tilt, the magnetization units.
