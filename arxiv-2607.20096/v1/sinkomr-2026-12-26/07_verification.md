# Verification log

Done in a fresh context: yes (a separate agent with the phase files and the review's outputs, not its reasoning)
Web access: yes (record lookup on all ten sources; source texts read from the copies downloaded in this run)

## 1. Sources

No source has the result error or could not open. Valid: C-001 to C-010 (10 sources). Records matched by `verify_citations.py`; each recorded quotation was found verbatim in the arXiv text. Opened again for the statements behind findings: C-001 (InOx b and T0, crossover form), C-004 (Table I), C-005 (Eq. 1), C-006 (λ(0) = 582 nm at 3 nm). One error was in the synthesis table only (venue of C-006), see section 6.

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| B-03, I-1: Fig. S14 readings at 0.5 and 0.8 K | data -0.04e-3, -0.15e-3; TLS +0.025e-3, +0.05e-3 | data -0.03e-3, -0.12e-3; TLS +0.017e-3, +0.037e-3 | ticks are 0.075e-3 apart and labelled rounded; data then agree with (T/20.9)^2.79 | no, corrected |
| B-02: TLS shift from [C-005], 5.4 GHz | +3.3e-5 (0.5 K), +6.7e-5 (1 K) | same | digamma form, relative to 40 mK | yes, but about 1.4-2 times the plotted curve |
| B-02: exponent after subtraction | 2.3 (5.4 GHz), 2.1 (3.7 GHz) | 2.30, 2.11; plotted curve: 2.41-2.46 | log-log fit 0.5-2 K | partly; range now given as 2.1-2.5 |
| B-04, I-2: sum overshoot at 3 K | about 60 % | 58 % | (4.4 + 6.8)/7.1 | yes |
| C-04: DC and M-B Tc | 7.8/6.1, 9.8/9.1, 10.5/11.4, 11.7/12.2 | same | Fig. 3c at 900 dpi | yes |
| C-07: T0 from Fig. S9 | 44 K (25 nm) | 44 K, but the data are the 5 nm data | vector markers of S9 against Fig. 3a | no, argument redone |
| C-07: T0 of sister 2.8 nm modes | 35 K or 80 K | 33 K (inset); 86 K (main panel, taken as mis-scaled) | T0 = T·y^(-1/b); S8b main ×10 against Fig. 3a gives ratio 10.0 | partly, corrected |
| C-07 (new): T0 implied by Fig. 3 data | — | 32 K (5 nm), 50 K (7 nm) | at 2 K with Table I b; Table I pairs give 2.2-2.6 times the data | new |
| C-02 (new): b of the Fig. 3a fit lines | — | 2.79, 3.11, 2.86, 2.34 | fit to vector paths; 2.8 and 25 nm reproduce Table I | new |
| C-08: fits to Table I | 0.185Θ + 10.1 K; 0.21Θ | same | least squares; variants give offsets 16 and 18 K | yes |
| A-07: Lk from [C-004] | 0.89 nH/□ | 891 pH | µ0 / (1.41 mm^-1) | yes |
| A-06, C-13: 25 nm Lk and Θ/Tc | 15.2 pH/□, 44 | same | 1.378 pH × 129 / 11.7 | yes |
| A-05: T10, T50, T90 in Fig. 1b | 7.47, 7.89, 9.9 K | consistent | 300 dpi | yes |
| E-05: Qi of 5 nm and 2.8 nm | 1.1-1.5e4; 0.6-1.6e4 | 1.1-1.5e4; 0.9-1.6e4 | Figs. S11, S10, 4a | lower end corrected |
| C-10: excess over power law at 2.7 K | 35 % | 40 % | 4.7/3.3 | corrected |
| C-11: 25 nm shift at 1 K | 1.3e-5 | 1.6e-5 | Fig. 3 markers | corrected |

## 3. Quotations

All 41 claim texts were matched with `build_claims.py`: 39 exactly; C-04 and C-14 as words only, checked by hand and verbatim apart from symbol extraction.

## 4. Consistency

After the changes below, `claims.json` was rebuilt from the blocks and the synthesis table updated; no difference remains.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| B-02 | The predicted TLS dip at 0.1-0.2 K is absent, so the model, and the correction, overstate TLS | no | answered with evidence; range widened; verdict and Major kept, because b is not secured either way | — |
| B-03 | The contribution is indeed not resolved: no dip appears | no | confidence lowered to Medium; Contradicted kept, since the predicted shift is not small beside the data below 1 K | Fig. S14b answers only the "no dip" point |
| B-04 | Eq. (4) is phenomenological and each term dominates its own range; the joint fit may use other M-B parameters | yes (Alternatives) | none | — |
| B-05 | The attribution is worded as an association and rests on published theory | partly | none: a substantial conclusion lacks a discriminating test | — |
| C-04 | Three of four films agree within about 10 % and Tc(M-B) rises with thickness | partly | verdict lowered to Partially Supported; Major kept (2.8 nm film) | Fig. 3c, upper panel: the narrower agreement holds |
| C-05 | A term compensating the power law would not track transport Tc | no | verdict lowered to Partially Supported; severity lowered to Minor | Fig. 3c upper panel and Fig. 3a: the activated high-temperature regime stands; the joint-fit gap is carried by B-04 |
| C-07 | The averaged points in Fig. 3c come from films not shown | yes | none; evidence rewritten | — |
| C-08 | Every 2.8 nm value is far above any proportionality, whatever the scatter or TLS correction | no | verdict lowered to Partially Supported; severity lowered to Minor | Table I, Fig. 3c lower panel, Fig. S7 insets: non-proportionality holds; only slope and offset are unfixed |
| C-12 | p.5 calls the ratio "a useful parameter for classifying the crossover" and asks for more samples | no | answered in I-4; Major kept: abstract and summary do not carry the caveat | — |
| D-01 | "pointing to", "possible explanation", "may narrow" | partly | answered in I-5; Major kept: the abstract states it | — |
| E-05 | The 5 nm loss shows no TLS-like power dependence (End Matter), so the TLS statement holds | no | answered in I-6; Major kept: "substantially higher Qi" still fails at 5 nm | — |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Fig. S9 was treated as independent 25 nm data; it repeats the 5 nm data of Fig. 3a | Arguments resting on a second 25 nm mode removed; duplication reported | group_C, synthesis, 00_extraction, 05_methods | C-01, C-07, C-11 | no |
| 2 | Missed: Table I's 5 and 7 nm (b, T0) do not reproduce Fig. 3; Fig. 3a lines have other b | Added | group_C, synthesis, 05_methods | C-02, C-06, C-07 | no |
| 3 | Fig. S14 readings used rounded tick labels | Readings, exponent range and wording corrected | group_B, synthesis, 00_extraction, ref_SM15 | B-02, B-03 | no (B-03 confidence) |
| 4 | "Mis-scaled main panel or inset" left open | Main panel identified as the likely error | group_C, synthesis | C-07, C-14 | no |
| 5 | C-08 said scatter could remove the offset; the paper's values cannot | Rewritten | group_C, synthesis | C-08, C-09 | yes (C-08) |
| 6 | Defence pass, C-04 and C-05 | Verdicts and severity as in section 5 | group_C, synthesis | C-04, C-05 | yes |
| 7 | Synthesis gave C-006 as PRL 106, 047001 | PRL 107, 217003 | synthesis | — | no |
| 8 | Small readings (2.8 nm Qi, 2.7 K excess, 25 nm shift) | As in section 2 | group_C, group_E, synthesis | C-10, C-11, E-05 | no |
| 9 | Citation verification marked partial although all cited sources were opened | Set to all | run.json, synthesis | — | no |

Final sweep: no source is marked as an error, so none remains in use.

## 7. Outcome

Citation verification: all (arXiv versions; published versions not opened).
Sources still unverified and the statements that rest on them: none. The paper's own reference list was only partly checked (Phase 1).
