# Verification log

Done in a fresh context: yes
Web access: yes

Record lookup (`verify_citations.py`): 22 of 23 entries match; C-021 has no identifier. Claim check (`build_claims.py`): 59 claims, 0 problems.

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-009 | Cai et al., J. Appl. Phys. 2025 (ref. 59) | abstract | error | unsupported | The review had said it does not bear on pressure or the paper's statement. Its abstract links stronger interlayer forces to higher lattice thermal conductivity. F-03, ref_59 and synthesis reworded; F-03 verdict unchanged |
| C-011 | Sun et al., J. Comput. Chem. 2019 (ref. 51) | abstract | could not open (the statement is not in the abstract) | — | Marked unverified; E-01 rests on Fig. 4a alone |
| C-014, C-017, C-019, C-022 | refs. 55, 46, 26, 53 | metadata | could not open | — | Stay unverified; no verdict rests on them |
| C-016, C-023 | refs. 45, 49 | abstract | could not open (statement not in the abstract) | — | Stay unverified |
| C-018, C-020, C-021 | Werthamer et al.; refs. 18, 42 | none | could not open | — | Stay unverified; C-018 is a recalled relation used only as a comparison in B-02 to B-04 |

Valid: C-001 to C-008, C-010, C-012, C-013, C-015 (12 sources). Re-read in this phase: C-001, C-003, C-004, C-007, C-008 (text), and the abstracts of C-002, C-005, C-006, C-009, C-010, C-011, C-012, C-013, C-015.

## 2. Numbers

Figures were re-rendered at 320 to 600 dpi.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-02 | rho at 8.7 GPa about 38 (5 K), 16 (300 K) | 37.7, 16 | read off Fig. 1a, b | yes |
| A-02 | positive slope only at 28.1 GPa | also over part of the range at 15.3 and 20.2 GPa | read off Fig. 1a | no, corrected |
| A-03, A-04 | onset about 2.7-2.9 K; residuals at 10.6, 12.6, 28.1 GPa | same | Fig. 1b | yes |
| A-06 | 3.35 K at 12.6; 3.05 K at 14.9; 0.5 K near 20 GPa | 3.35; 3.05; 0.51 | Fig. 6a; solid run interpolated: 2.77 - (1.6/3.6) x 0.25 = 2.66; 3.17 - 2.66 | yes |
| A-08 | open symbols at Fig. 1 pressures | same | Fig. 6a against Fig. 1 legend | yes |
| A-09, A-02 | about two orders, 6.3 to 8.7 GPa | 94 | 1.5e3 / 16 | yes |
| B-02 | 4.3 T at t = 0.59; 7.1 T orbital | 4.27; 7.13 | (1-0.352)/(1.352) x 8.9; 0.69 x 3.2 x 3.23 | yes |
| B-03 | 6.1 and 5.9 T | 6.07; 5.89 | 1.84 x 3.3; 1.84 x 3.2 | yes |
| B-04, B-05 | 6.08, 6.8, 6.15 nm | 6.09, 6.81, 6.15 | sqrt(Phi0 / (2 pi Hc2)) | yes |
| C-04, C-05 | about three orders; 6b against 6c factor 2-3 | 1.1e3; about 3 | 1.6e-6/1.4e-9; 1.2e4/3.8e3 at 8.2 GPa | yes |
| D-05 | new peaks near 64, 89, 100 cm-1 | 64, 88, 100 | Fig. 3a, 19.8 GPa | yes |
| D-15, I-4, synthesis section 2 | Raman changes between 9.1 and 12.3 GPa | smooth through 12.3; 145 cm-1 band fades by about 14 | Fig. 3a | no, corrected |
| D-09 | 20.2 GPa pattern resembles shifted 11.4 GPa pattern; Rp 0.96 % | same | Fig. 3c | yes |
| E-03, E-04, E-05 | gap 0.04 eV; edge lowered 0.58 eV | about 0.05; 0.58 | Fig. 4a: -0.28 to -0.33; 0.31 + 0.27 | yes |

## 3. Quotations

All 59 claim texts were matched against the paper text: 52 exact, 3 as words only (D-15, E-01, E-05), 4 not found (A-05, D-13, D-16, E-07). All seven were checked by hand. They differ only through symbols and line-break hyphens, and are verbatim. The short quotations in the Major blocks ("gradually changes from a semiconductor to a metal", "emerges at ~ 9 GPa") are in the text.

## 4. Consistency

`claims.json` was rebuilt from the blocks after the corrections. The synthesis appendix rows for the changed claims were updated to match; group summaries A and D were recounted.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| A-02 | Conduction is finite at 3 K, the samples superconduct, and the text says the change is gradual | no | answered with evidence; confidence Medium; Major kept, since the stated 8.7 GPa metallization still needs narrowing | — |
| A-05 | Zero resistance, field suppression, two runs, Tc and Hc2 unlike bulk Sb | yes, in B-09 and I-2 | none | — |
| A-06 | Both runs show a dome; 3.3 K is the highest value measured | partly | answered (point near 15 GPa is equal); confidence Medium; Major follows the headline rule | — |
| B-09 | S5-S6, not available, may exclude other phases | yes | none | — |
| C-03 | Onset may lie near the sign change, since 6.3-8.7 GPa was not sampled | no | answered in block; confidence Medium | — |
| D-09 | Raman change, XRD merging (S9), enthalpy and phonons (S11) support C2/m-II | yes: supplement unseen, P21/n not compared | none | — |
| D-15 | XRD finds C2/m where superconductivity occurs; ref. 43 agrees | yes | Raman wording corrected | — |
| D-16 | "~7 GPa" is approximate; Fig. 6a shades superconductivity from about 7 GPa; no data between 6.3 and 8.7 GPa | no | verdict lowered from Contradicted to Unsupported (nothing in the paper is inconsistent with an onset near 7 GPa); Major kept for the causal conclusion | p. 14 ("emerges at ~ 9 GPa") and Fig. 6a: onset is unsampled, so the claim is unshown rather than refuted |
| E-04 | 0.04 eV is comparable to kT; E_F sits at the band edge in Fig. 5a, b | no | answered in block; Major and Contradicted kept | — |
| E-06 | The crossover is measured; the defect argument is only an explanation | no | severity lowered Major to Minor | Abstract and Conclusions state the crossover with no mechanism (Figs. 2b, 6b), so it survives |
| F-02 | Outlook discussion; no power-factor result is claimed as a conclusion | no | severity lowered Major to Minor | Abstract and Conclusions: no power-factor statement; only "insights" for future study |
| F-03 | Same; ref. 59 supports the mechanism by analogy | no | severity lowered Major to Minor | as for F-02 |
| F-05 | Fig. 6 assembles the measured data | yes | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Ref. 59 described as not bearing on the statement | Supports in part, by analogy; C-009 corrected | group_F, ref_59, citations, synthesis | F-03 | no |
| 2 | Review said a gap underestimate by semilocal functionals would allow a band overlap; an underestimate means a larger true gap | Sentence reversed or removed | group_E, synthesis I-1 | E-04 | no |
| 3 | "Positive slope only at 28.1 GPa" | 15.3 and 20.2 GPa also rise over part of the range | group_A, synthesis | A-02 | no |
| 4 | Raman "changes between 9.1 and 12.3 GPa" | Smooth there; 145 cm-1 band fades by about 14 GPa | extraction, group_D, methods, synthesis | D-15, D-16 | no |
| 5 | "Uniform hardening is not evident" above 20 GPa | Modes do stiffen 19.8-34.3 GPa; new lower modes appear | group_F, group_E | F-03, E-12 | no |
| 6 | A-03 judged Contradicted though the drop is under way at 1.9 K | Partially Supported | group_A, synthesis | A-03 | yes |
| 7 | D-16 judged Contradicted | Unsupported | group_D, ref_43, synthesis | D-16 | yes |
| 8 | E-06, F-02, F-03 rated Major | Minor; synthesis Major items reduced from seven to five | group_E, group_F, synthesis | E-06, F-02, F-03 | no |
| 9 | C-011 marked confirmed though the abstract does not state the point | unverified | citations, synthesis | E-01 | no |
| 10 | Confidence High where judgement or partial access applies | Medium | blocks, synthesis | A-02, A-06, B-06, C-03, D-07 | no |

Final sweep: after corrections, a search of every phase file found no remaining use of the old description of C-009 or of the other corrected statements.

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (ref. 51, E-01's cited comparison); C-014 (ref. 55, part of the background to F-02); C-016, C-017 (refs. 45, 46, the fit formula, B-02); C-018 (recalled orbital-limit relation, the 7.1 T comparison in B-02 to B-04); C-019, C-023 (refs. 26, 49, D-02); C-020, C-021 (refs. 18, 42, F-04); C-022 (ref. 53, E-06). No Critical finding exists, and no Contradicted verdict rests on an unverified source. Figure readings are by eye.
