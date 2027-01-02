# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| none | | | | | |

Valid: C-001 to C-011 (11 sources). `verify_citations.py`: 11 of 11 records match (titles of C-003, C-004 and C-006 compared by hand). C-009 was recorded without a journal; the arXiv record gives Phys. Rev. B 87, 220507 (2013), added. Full text re-opened in Phase 7 for the Major findings: C-006 (arXiv:cond-mat/0604501v1) and C-009 (arXiv:1305.3487v2). For the others the recorded quotation was checked against the statement attached to it. C-006 is a valid source, but the review had judged the paper's use of it too harshly (Section 6, row 4).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| C-02 normal-line slope | 3.4 mJ/mol K² | 3.39, passes through the origin | (6.79 − 4.18)/(2.00 − 1.23), pixels of Fig. 3c | yes |
| C-02 entropy | Sel = 4.07, γn = 3.37 | 4.13, γn = 3.41 | trapezoidal ∫Cel/T from 0.15 to 1.21 K, values read from the fit curve; divided by 1.21 | yes (within 2%) |
| C-02 "22% short" | 22% | 18% | 1 − 3.33/4.07 | no: corrected |
| C-04 jump | 1.22-1.28; 1.8-1.9 with 2.76 | 1.26; 1.57-1.8 | (9.4 − 4.17)/4.17; (9.4 − 4.17)/3.34 and (9.4 − 3.34)/3.34 | partly: range widened |
| C-02 fit curve | not stated | peak needs γ ≈ 3.4 | α-model, Δ0/kBTc = 1.68: jump 1.28; 2.28 × 4.17 = 9.5 | added |
| Fig. 3c inset | agrees with 2.76 above 1 K | 5.0, 7.5, 13.6 at 1.2, 1.5, 2.0 K for 2.76 (read: 5.2, 7.5, 13.5) | γT + 0.99T³ + 0.006T⁵ | yes, above 1.2 K |
| B-04 µ0Hc (BCS) | 9.4-10.4 mT | 9.41, 10.44 | Vm = 26.66 cm³/mol; µ0Hc²/2µ0 = 0.236 (γ/Vm) Tc², Tc = 1.2 K | yes |
| B-04 µ0Hc (no BCS) | not stated | 10.2 mT | U = ∫(Sn − Ss)dT from the Fig. 3c data, Sn = 3.42 T | added |
| B-04 κ and Hc1 | 2.4-2.7; 4.4-5.2 mT | 2.44-2.70; 4.4-5.2 mT | κ = Hc2/(√2Hc); Hc1 = Hc(ln κ + α(κ))/(√2κ), Brandt | yes |
| B-07 µ0Hc from λ, ξ | 13.6 mT; µSR 8-9 mT | 13.6; 8.2-9.2; with µSR ξ (56-60 nm) 14-15 mT | Φ0/(2√2πλξ) | yes, but incomplete: corrected |
| D-07, D-09, E-01 dirty-limit λ | 299 nm | 299 nm (ρ = 9.75); 175 nm (ρ = 3.34) | λ⁻² = πµ0Δ/(ħρ), Δ = 1.764 kB × 1.2 K | yes; 175 nm was not reported |
| D-06, D-09 | le 58, 20 nm; ξ0 ≈ 420 nm | 58, 20; 419 | ħkF/(ne²ρ); 0.18ħvF/kBTc | yes |
| C-03 | θD 158 K, λ 0.524 | 157.8, 0.524 | paper's Eqs. 1-2 | yes |
| E-06 | 1.89 | 1.887 | 0.187/(0.08617 × 1.15) | yes |
| G-01 | 1.15, 1.19, 1.11 | 1.146, 1.194, 1.116 | ratios of Table I | yes |

## 3. Quotations

All 43 claim texts were matched by `build_claims.py` against the paper text: 38 exact, 3 as words only (B-04, B-05, C-04), 2 not found (A-01, B-06). B-04, B-05 and B-06 and C-04 were compared by hand and are verbatim apart from line breaks and typesetting (B-06 keeps the paper's "plength"). A-01 is split in the text dump by a page number and is verbatim. Table I was compared with a page crop.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for C-02, C-04, D-01, E-03 and G-01; no other difference found.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| C-02 (was Major, Contradicted) | γn = 2.76 ± 0.51 covers 3.4 at about 1.3 standard errors, and the 0.1 T inset follows 2.76 above 1.2 K; no conclusion depends on the difference. | no | verdict lowered to Partially Supported; severity lowered to Minor; confidence Medium | Sec. V, p. 4 (the stated ± 0.51) and Fig. 3c inset. With γn = 3.4 the s-wave fit (Fig. 3c), weak coupling (Eqs. 1-2, p. 4) and dirty limit (p. 5, ξ0 > le) stand. |
| C-04 (was Major) | With the figure's γ the jump is about 1.25, still below BCS as the text says. | partly | severity lowered to Minor; verdict kept; confidence Medium | Sec. V, pp. 4-5: "lower than the BCS value of 1.43" and the gap 1.68(8) survive; only the number 1.12 needs correction. |
| D-01 (was Major) | Only the labels are swapped; the paper draws no conclusion from which direction is more resistive. | no | severity lowered to Minor | Sec. VI, p. 5 ("anisotropic nature of electronic properties") and Sec. V, p. 5 (ξ0 exceeds both mean free paths) hold under either assignment. |
| B-04 | The estimate assumes isotropic BCS; Hc2 might be wrong; resistivity with ρab = 3.34 (Table I) gives λ = 175 nm, agreeing with the magnetization. | partly | answered with evidence: Hc from the entropy integral needs no BCS relation; closing the gap needs Hc2 about half the measured value; the resistivity route is now stated as undecided | — |
| B-07 | The µSR fit's own ξ and λ also imply µ0Hc ≈ 14 mT. | no | answered: stated in B-07 and I-1; the case rests on specific heat and Hc2, and the µSR ξ conflicts with Hc2 (E-02). Severity kept | — |
| E-04 | Field dependence is real (C-006), so Meissner and vortex values may differ. | yes | none: C-006 finds zero-field-extrapolated µSR agrees with Meissner values, and two-field extrapolation here gives about 240 nm | — |
| G-01 | Resistivity differs by 2.9×, and "pronounced" is a matter of wording. | yes (resistivity is a normal-state property; the claim is about superconducting characteristics) | confidence High to Medium | — |
| G-03 | The paper hedges multiband with "likely" and notes the change is within error bars (p. 7). | partly | none: "anisotropic" is not hedged and no measurement shows it; nodeless and weak coupling stand, so Major | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Resistivity-based λ was presented as independent support for µSR, although the text's assignment gives 175 nm and supports the magnetization. The figure assignment had been favoured for matching µSR. | Both values stated; the estimate no longer used to decide. | group_B, group_D, group_E, 05, 06 | B-07, D-01, D-09, E-01, E-04 | no |
| 2 | C-02 overstated; "22% short"; error bar not weighed. | Verdict, severity, text and percentage revised. | group_C, 05, 06 | C-02, C-04 | yes (C-02) |
| 3 | Severity of C-02, C-04, D-01 exceeded the rubric test. | Lowered to Minor; moved to Section 4 of the synthesis; Major findings renumbered I-1, I-2. | group_C, group_D, 06 | C-02, C-04, D-01 | severity |
| 4 | [28] judged not to support the sentence, but it reports a rise of fitted λ with field in V and calls such field dependence established in conventional superconductors. | Citation verdict Supports in part; E-03 Partially Supported. | group_E, ref_28, 06, citations.json | E-03 | yes (E-03) |
| 5 | G-06 read [5] as cited for triple points; the sentence can list β-Bi2Pd as a separate example. | The finding now rests on [4]. | group_G, ref_5, 06 | G-06 | no |
| 6 | "Hc2 being underestimated would not close the gap" did not address the relevant case. | Replaced: Hc2 would need to be about half. | group_B | B-04 | no |
| 7 | C-009 recorded without journal or DOI. | Added. | citations.json, 06 | — | no |

Final sweep: no source is marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none in the citations table. Published versions were not opened where a preprint was read (see each note); C-005 was read as an abstract only. Standard relations used in estimates (condensation energy, anisotropic GL, ξ0) remain recalled, as the synthesis limits state.
