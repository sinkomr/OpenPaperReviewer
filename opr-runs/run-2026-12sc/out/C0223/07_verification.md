# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

Records were looked up with `verify_citations.py`: 12 matched. C-007 gave a year mismatch only because it was identified by its 2020 preprint; its published DOI (10.1103/physrevb.103.134417) matches, and the table now uses it. Quotations of C-001 and C-003 to C-013 were found mechanically in the downloaded copies; the C-002 abstract was fetched again from Europe PMC. Access was not raised above what Phase 4 recorded.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-002 | Jeon et al. 2018 (Ref. 6) | abstract | error | unsupported | "cited for the opposite" was wrong: the abstract also states the singlet-pairing reduction. F-01 and reference record redone |
| C-004 | Inoue et al. 2017 (Ref. 11) | full_text | error | unsupported | used to say a coherence peak can be as narrow as the feature; Fig. 6 shows a broad one. D-01, D-02 redone |
| C-005 | Silaev 2020 (Ref. 13) | full_text | error | unsupported | "the width and size seen here" is not in the source; Fig. 3 peaks are broad and percentages are relative to the pumping part only. D-01, D-02 redone |

Valid: C-001, C-003, C-006, C-007, C-008, C-009, C-010, C-011, C-012, C-013 (10 sources).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-04, I-1: damping peaks in K | 5.2, 7.0, 7.7 | 5.20, 7.00, 7.70 | 0.946×5.5; 0.972×7.2; 0.975×7.9 (peak positions re-read from Fig. 3) | yes |
| C-04: 0.5 T tail ends | 5.48, 6.05, 6.71 K | 5.47, 6.05, 6.71 | 0.88×6.22; 0.92×6.58; 0.95×7.06; Tc(0.5 T) re-read from Fig. S3 | yes |
| C-04: caveat on the conversion | "onset uncertain by a few tenths" | does not enter | T = (T/Tc)×Tc with the same Tc | no, wording corrected |
| C-04: 70 nm transport at 7.7 K | normal above 0.22 T, zero below 0.1 T | tail between about 0.1 and 0.22 T omitted from the table | Tc(0.1, 0.2 T) about 7.93, 7.73 K | added |
| A-05 | 0.16, 0.27, 0.94 K | same | 6.38−6.22; 6.85−6.58; 8.00−7.06 | yes |
| Methods topic 2 | Tc offsets −0.9 to +0.9 K | −0.9 to +0.4 (0 T), −0.7 to +0.8 (0.5 T) | FMR minus transport | no, corrected |
| E-02 | ξ = 53.5 nm, √5ξ ≈ 120 nm | 119.5 nm | √5×16.9/√0.1 | yes |
| E-09 | µs ≈ 1.4 meV; ħω 83 µeV; below 0.1 % | 1.36 meV; 82.7 µeV; 0.044 % | 2·kB·7.9 K; h·20 GHz; 12 %×(82.7/1362)² | yes |
| E-09 | rgap = 1 gives a term about 7 times smaller | 7.1 | Eq. (S9) with Eq. (S8), h = 0.3 | yes |
| E-09 | amplitude not reproduced, factor about 8 or more | plateau 0.97 (no T dependence) to 5.5 (T⁻³, T/Tc = 0.8) against 0.123 | ħ = kB = Tc0 = 1, listed parameters | yes; depends on the unit convention, verdict does not rest on it |
| A-06 | ξ = 16.9 nm | 16.92 nm | √(Φ0/2π·1.15 T) | yes |

E-04, order of the effect. Checked from the pumped current m×dm/dt: the component along the static magnetization is of order θ², the transverse ones θ. The statement that vortex dissipation is θ⁴ holds. The energy comparison alone was incomplete, because the θ² longitudinal current is itself angular momentum lost by the magnet. The block now answers that: an added longitudinal sink changes only the longitudinal back-flow, so the linewidth change vanishes at small angle, provided spin relaxation is not slower than the pumping of order θ² and the coupling is only to the vortex-axis component. These assumptions are now stated; confidence stays Medium.

E-09 and Ref. 18. Fig. S6(a) was looked at again: the solid curve has no maximum and the low-temperature fall is dashed. Eq. (S9) is proportional to µs². The Ref. 18 sentence sits in its derivation of the inverse vortex spin Hall voltage and concerns the diagonal spin conductivity from superconducting fluctuations; the review's use matches that context. Ref. 18 also uses µs/Tc0 = 2.0 for illustration, now noted.

## 3. Quotations

All 37 claim texts were matched by `build_claims.py`: 32 exact, 1 as words only (B-02, checked: the numbers agree), 4 not found. A-03 had been cut mid-word ("linear rela") and was completed to "relation"; the extraction splits that word around an equation. D-04, E-04 and E-09 were checked by hand against the text and are verbatim; a figure caption, a hyphen and symbols break the plain match.

## 4. Consistency

`claims.json` was rebuilt from the registry and the blocks. The synthesis appendix was regenerated from it. No other differences were found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-04 (Critical) | the two setups' temperatures differ, so normalized axes are the fair comparison | yes: offsets change sign, no calibration; 70 nm overlap at some fields now said | answered with evidence | — |
| E-02 (Critical) | p. 4: vortices are tilted and the mechanism acts on the in-plane part | yes; wording softened from "no in-plane component" to "no estimate" | kept | — |
| E-04 (Critical) | the pumped longitudinal current is angular momentum the vortices absorb | no | answered with evidence (E-04) | — |
| E-10 (Critical) | three independent supports agree | yes | kept; summary updated for D-01 | — |
| F-03 (Critical) | FMR clearly responds to superconductivity | yes: that is not vortex dynamics | none | — |
| D-01 (Critical) | p. 1 defines the conventional picture as freeze-out, and p. 3 excludes coherence peaks by width | no; the review's answer (D-02) was wrong | verdict Contradicted to Partially Supported, severity Critical to Major | p. 1, "Accordingly, the opening of the superconducting gap … suppresses the quasiparticle population": the narrower statement, no excess from freeze-out, stands |
| D-02 (Major) | published peaks are broad | no | verdict Contradicted to Supported | p. 3 width sentence, borne out by Refs. 8, 11, 13 |
| E-09 (Critical) | the model is corroboration; the headline claims rest on the correlation | partly | severity Critical to Major, verdict unchanged | abstract: the vortex inference is drawn from coincidence and disappearance, not the model, so no headline claim falls through this finding alone |
| E-06 (Major) | Refs. 30 and 31 are cited jointly and 31 reports coupling | partly | severity Major to Minor | p. 4, joint citation [30, 31]: the corroboration survives on Ref. 31 |
| F-01 (Major) | reduction below Tc is widely observed, and p. 1 also notes enhancements | partly | verdict Contradicted to Partially Supported, severity Major to Minor | p. 1, "theoretical work has predicted … can enhance spin absorption": no conclusion rests on the miscitation |
| B-05 (Major) | the onset was measured on the FMR samples with the same thermometer | no | severity Major to Minor | p. 7, Fig. S2 and Note 2: clear for 70 nm; a caveat for 30 and 45 nm |
| D-05 (Major) | "discussed in the Supplemental Material" refers to the sharp onset, which is discussed | no; the review said the discussion was missing | text corrected, rating kept | — |
| A-01, A-03, A-04, B-01, B-02, C-03, C-05, C-06, D-04, E-07, E-08 (Major) | usual replies from Figs. 2, 3, S1 to S4 | yes, in their blocks; A-03 now notes Ref. 23's thin-film result | none | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Coherence peak said to be as narrow and large as the feature; the sources show broad peaks | D-02 and D-01 redone; synthesis, reference records 11 and 13, citations redone | group_D, ref_11, ref_13, 06, citations | D-01, D-02, E-10 | yes |
| 2 | p. 4 sentence "Surpassing αn requires vortex motion" was not registered | added as D-06 (Contradicted, Major) | 02, group_D, 06 | D-06 | new claim |
| 3 | Ref. 6 said to be cited for the opposite of what it reports | narrowed | group_F, ref_6, citations, 06 | F-01 | yes |
| 4 | E-04 did not meet the obvious reply and left out an assumption | derivation extended, assumptions stated | group_E, 06 | E-04 | no |
| 5 | E-09 severity did not pass the Critical test | Major | group_E, 06 | E-09 | no |
| 6 | E-06 and B-05 rated higher than the test allows | Minor | group_B, group_E, 06 | E-06, B-05 | no |
| 7 | "Discussion that is not there" misread the sentence | rewritten | group_D, 06 | D-05 | no |
| 8 | Onset uncertainty attached to the kelvin conversion; 70 nm tail at intermediate fields omitted | corrected | group_C, 06 | C-04 | no |
| 9 | Ref. 23 quoted without its thin-film result | added | group_A, ref_23, 06 | A-03 | no |
| 10 | Tc offset range, truncated claim text, "by eye" | corrected | 05, 02, group_A | A-03, A-04 | no |

Final sweep: after corrections, a search of the phase files found no remaining use of the three erroneous statements. No source was removed.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none. Ref. 6 was read as an abstract only. Refs. 10, 12 and 14, cited by the paper with D-02's sources, were not opened; D-02 says so.
