# Verification log

Done in a fresh context: yes
Web access: yes

## 1. Sources

List only sources whose result is error or could not open; `citations.json` holds the rest.

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | JCGM 100:2008, named in `05_methods.md` | none | error (not opened, missing from the citations table) | other | dropped; statement marked as unverified judgement |

Valid: C-001 to C-010 (10 sources). Records: `verify_citations.py` reports 10 matches. Each recorded quotation was found in the downloaded text of the version read. Limits: the Supplementary Information of refs. [20] and [30] was not read; no positive statement of the review rests on it (B-01 is Cannot Evaluate for this reason).

## 2. Numbers

Recomputed independently: circle markers and red polylines of Fig. 2c,f read from the PDF's vector objects, axes calibrated on tick marks; unweighted least squares with Eqs. 6–7, m* = 0.22, T = 3 K.

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| D-03, I-1 | phase(V) − phase(M) = −(0.39 + 4.10 T/B)π | same | 0.88 − 0.49 = 0.39; 2 × 2.05 = 4.10 | yes |
| D-03, I-1, figure | offsets −0.71π, −0.82π, −1.07π at 12.7, 10.3, 8.2 T | 0.70–0.75π near 11–13 T, 0.83π near 10 T, 1.10π near 8 T | local sinusoid fit around each maximum | yes, to ±0.05π |
| D-03, I-1 | common F: Δφ 0.72, 0.73, 0.74π | 0.716, 0.726, 0.736π | refits at 157.05, 158, 159.1 T | yes |
| D-03, I-1 | common F gives "a clearly worse fit to one trace" | M rms/std 0.179 → 0.207 at 157.05 T; V 0.086 → 0.192 at 159.1 T | same refits | only at the upper end; corrected |
| D-03, Topic 2 | offset 0.07–0.085 T gives 0.55–0.59π | 0.066–0.087 T gives 0.54–0.575π | offset in B solved to equalise F, with Table I or refitted values | corrected |
| D-01 | rms/std 0.11 (M), 0.039 (V); refit 159.2 T, 0.51π | 0.11 and 0.036 are the red curve against an LK form; data minus red curve 0.137 and 0.087; data refit 159.44 T, 0.537π (M), 157.08 T, 0.876π (V) | as above | no; corrected |
| D-02 | window scan φ_M 0.54, 0.43, 0.95π; φ_V 0.87, 0.92, 0.72π | 0.537, 0.434, 0.950; 0.870, 0.925, 0.724 | same windows | yes |
| D-02 | dφ/dF = 0.19π per T; ±0.1 T | 2 × 0.095 = 0.19; free refits 0.16–0.17 | 2π/B at the centre | yes |
| D-04 | field-derivative terms 0.0026–0.0045π; amplitude route needs ∂lnA/∂lnF ≈ 35 | same | B/(2πF), F = 158 T; 0.11π ÷ (10/(2π·158)) = 34 | yes |
| E-01, E-03 | F(θ) 159.3–161.1 T; 9° for an ideal 2D surface | 159.29–161.07 T; 9.2° | Fig. 3c vector markers; arccos(157.05/159.10) | yes |
| E-02 | phase 0.58π at −10°, 0.63–0.70π elsewhere | 0.58; 0.63–0.70 | Fig. 3d vector markers | yes |
| Topic 5 | forced common T_D: M rms/std 0.11 → 0.25 | 0.179 → 0.254 | T_D fixed at 8.88 K | start value corrected |
| F-02 (old block) | 2.05 T accumulates 0.7π at 12 T | 0.34π | 2 × 2.05/12 | no; sentence removed |
| Topic 5 | T_D ratio 1.9 | 1.91 | 16.99/8.88 | yes |

The figure `figures/phase_offset.png` was viewed: signs (V_ME minus M), the line, the points and the 0.39π square agree with its caption. One caption phrase ("close to opposite") was narrowed.

## 3. Quotations

`build_claims.py` with the paper's text: 30 of 32 claim texts found exactly. C-06 and E-01 were not matched because a page break splits them; both were checked by eye and are verbatim (neither is Critical or Major). The new quotation in F-02 (Sec. III, p. 2) was checked by eye against the text.

## 4. Consistency

`claims.json` was rebuilt from the registry and blocks. The synthesis table was updated for D-04 and F-02. 32 claims: 16 Supported, 6 Partially Supported, 7 Unsupported, 1 Contradicted, 2 Cannot Evaluate; 2 Critical, 5 Major, 9 Minor.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action | Passage that answers the objection |
|---|---|---|---|---|
| D-03 | LK phases are defined at 1/B = 0; if the bonded ME sample's F is really shifted by strain, 0.39π is the right difference | partly: strain was listed under E-03 only | answered: added to D-03 and I-1 as the authors' best case; untested in the paper, and window and phase-chain problems remain; Critical kept | — |
| F-03 | The conclusions (p. 6) condition the calibration on independent orbital, spin and stress factors, and theory gives ±π/2 | yes | none; those conditions do not cover the frequency mismatch | — |
| D-02 | Quoted errors are fit errors and the claim is only "approximately" | yes (window scan) | none; Major kept | — |
| D-04 | The neglected terms include ∂A/∂σ and stress dependence of Φ, which could be large | partly | verdict lowered, Contradicted → Unsupported; Major kept | Appendix, p. 7, lists ∂A_r/∂σ_i among neglected terms. No data in the paper fix its size, so the attribution is unshown but not contradicted |
| E-03 | The text says only "plausible"; the ME sample may be mounted at another angle | yes (9° needed) | answered with an added note on out-of-plane tilt; Contradicted and Major kept | — |
| E-05 | Fig. 3d shows tilt does not move the phase, so the comparison is safe against tilt | yes: tilt is not the cause of the mismatch | none | — |
| A-06 | Established composite ME method [15, 19]; F within 1.3% of M | yes | none | — |
| F-02 | "Multiple frequencies" means overlapping oscillatory components, and there is one per probe | no: the block charged the inter-probe mismatch, already judged in D-03 | verdict lowered to Supported; severity Major → none | Sec. III, p. 2: a single-frequency system "avoids ambiguities associated with overlapping oscillatory components"; Fig. 2b,e shows one peak per probe |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | Red-curve residuals and refit values given as results for the data | data-based values | group_D, synthesis | D-01, D-02 | no |
| 2 | Additive-offset range; "clearly worse fit"; strain route missing | numbers and wording corrected | group_D, 05_methods, synthesis | D-03 | no |
| 3 | D-04 Contradicted although one neglected term is unbounded by the paper | Unsupported | group_D, synthesis, claims.json | D-04 | yes |
| 4 | F-02 judged a wider claim than written; 0.7π arithmetic wrong | Supported; I-3 and Sec. 9 rewritten | group_F, synthesis, claims.json | F-02 | yes |
| 5 | Forced-T_D start value 0.11 | 0.18 | 05_methods | — | no |
| 6 | JCGM 100 cited without being opened | dropped, entry kept as removed | 05_methods, citations.json | — | no |
| 7 | Citation verification "partial" with every relied-on source confirmed | "all" | synthesis, run.json | — | no |

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error.

## 7. Outcome

Citation verification: all.
Sources still unverified and the statements that rest on them: none among the sources relied on. Supplements of refs. [20] and [30] were not read (see section 1).
