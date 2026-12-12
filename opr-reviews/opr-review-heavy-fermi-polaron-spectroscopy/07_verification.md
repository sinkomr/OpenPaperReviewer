# Verification log

Done in a fresh context: no. This session had no tool for spawning sub-agents, so the whole method, including this phase, was run by one agent, as SKILL.md allows. To compensate, every quotation was checked mechanically against two independent text extractions of the PDF, every number was recomputed by script, and all eleven citation records were re-checked with `verify_citations.py`.
Web access: yes

## 1. Sources

| Citation id | Source | Access reached | Result | Error type | Decision |
|---|---|---|---|---|---|
| C-011 | Karpov et al., arXiv:2607.15616 | metadata | could not open (not opened; record only) | — | kept as unverified; F-04 rests on the paper's Fig. 13, not on C-011 |

Valid: C-001, C-002, C-003, C-004, C-005, C-006, C-007 (full text, arXiv versions), C-008, C-009, C-010 (abstracts) (10 sources). For each, the record was confirmed by `verify_citations.py` (11 of 11 match) and the quoted passage was located in the text read in this run. C-005 supports the method only; the review says so wherever it is used (D-02, ref_33.md).

## 2. Numbers

| Where in the review | Value stated | Recomputed | Calculation | Agrees? |
|---|---|---|---|---|
| A-01 | M/m = 22.1 | 22.10 | 132.905/6.0151 | yes |
| A-02 | 1.54 µK; τ_F 4.97 µs | 1.536 µK; 4.974 µs | h·32 kHz/k_B; ħ/(h·32 kHz) = 1/(2π·32 kHz) | yes |
| A-02, E-01 | E_F/h = 32.2 kHz at 4.0e12 cm⁻³; 6.9 kHz (0.33 µK) at 4.0e11 | 32.16; 6.93 kHz | ħ²(6π²n)^(2/3)/(2m_Li), m_Li = 6.0151 u | yes |
| A-06 | k_F R* ≈ 0.02 | 0.0213 | 65.2/3060 | yes |
| A-07 | p_Cs/p_F = 2.05(16); recoil 0.19 E_F | 2.049 ± 0.162; 0.190 | √(22.1·0.19); ±½·0.03/0.19 relative; (2.05)²/22.1 | yes |
| B-06 | ξ = 0.3046 | 0.3046 | 0.42² + 0.5²/2 + 0.08²/2 | yes |
| B-07 | FWHM 1.65/τ → 0.138, 0.224 E_F | 1.648/τ; 4.43 kHz, 7.17 kHz | numerical FFT of Blackman window, half-power full width; /32 kHz | yes |
| B-05, B-08 | correction +20% (α=0.3), +28% (0.35), +83% (0.5), ejection | 0.359, 0.448, 0.915 | α/(1−(α/0.64)^1.74)^(1/1.74) | yes |
| B-02, E-05 | τ_F about 4.5 times longer at low density | 32.2/6.93 = 4.6 | ratio of E_F | yes |
| C-07, §3.2(a) | Fig. 5 band ≈ 12.5% of E_FDA: half-widths 0.02, 0.07, 0.23 E_F at x = −1, 0, +1 | 0.125·0.18 = 0.023; 0.125·0.55 = 0.069; 0.125·1.85 = 0.23 | E_FDA/E_F read from Fig. 5: −0.18, −0.55, −1.85 | yes (matches band read from figure) |
| C-07 | δ needed: −17% at x=−1, +8% at x=+1 | −0.17; +0.08 | theory shift δ·f; need +0.03 at f=−0.18 → δ=−0.167; need −0.15 at f=−1.85 → δ=+0.081 | yes |
| C-07 | same-sign result also holds including shift of 1/(k_F a) | factor f − x f′/2 ≈ −0.26 at x=−1, ≈ −0.85 at x=+1 | x ∝ E_F^(−1/2); slopes f′ ≈ −0.16 (x=−1) and −2.0 (x=+1) read from Fig. 5 | yes (both negative) |
| D-02 | step 0.05–0.17 beyond crossing | 0.20−0.15 = 0.05; 0.32−0.15 = 0.17 | crossing ≈ +0.15 read from Fig. 5 | yes |
| D-08 | Boltzmann factor 0.77 | 0.769 | exp(−0.05/0.19) | yes |
| E-05, Topic 2 | 20–30 mG → 5–7 kHz → 0.7–1 E_F at low density | 4.8–7.2 kHz; 0.69–1.04 | 0.24 kHz/mG × 20–30 mG; /6.93 kHz | yes |
| F-05 | Δ_M/E_F = 0.09 | 0.0905 | 2·6.0151/132.905 | yes |
| §2 | verdict counts 33/14/2/1/1 | 33/14/2/1/1 | counted from claims.json | yes |

## 3. Quotations

All 51 claim texts in `02_claims_registry.md` (and so in `claims.json`) were compared with the paper by script: each quote was split into overlapping four-word windows and every window searched in two text extractions of the PDF (raw and default pdftotext), after normalising punctuation and hyphenation. All windows were found except at three kinds of place, each checked by eye: line-end hyphenation across a column break (B-04 "re-sponse", C-05 "hori-zontal"), deliberate ellipses (C-01, D-08), and superscripts flattened in E-01 (10^4, 10^12). No claim text was found to be altered or mislocated. Quotations from sources (citations.json) were checked against the downloaded source texts.

## 4. Consistency

Verdict, severity and confidence were compared for all 51 claims between the scrutiny blocks (parsed by script), the synthesis Appendix A and `claims.json`; no differences. Headline claims with Partially Supported verdicts carry Major severity (B-02, B-05, C-07, D-03, D-09, E-05), as the rubric requires.

## 5. Defence pass

| Finding | Strongest reply for the authors | Answered in the review? | Action |
|---|---|---|---|
| C-07 (agreement "within uncertainties" vs systematic deviations) | Each ejection point lies within or at the edge of the E_F band in Fig. 5, and other uncertainties (1/(k_F a), T) would widen it. | yes, in C-07: the band test is per point with a different E_F each; a common E_F cannot remove a sign-changing pattern, and the other uncertainties are not quantified in the paper | none; confidence kept at Medium because the full uncertainty budget is unknown |
| D-03 / D-06 / D-02 (molaron interpretation vs T=0 theory) | The claim is explicitly hedged ("may", "might"); the T=0 mass-gap theory is the only theory with the dressed dimer, and it reproduces the shape of the step. | yes, in D-03: the hedged reading is accepted as "points to finite-mass physics"; the review keeps Partially Supported because the paper's own thermal-population estimate (D-08) argues against a sharp T=0 feature and Chevy explains part of the signal | none |
| D-07 (dimer "essential … at finite temperature") | Fig. 10a shows the only dimer-inclusive theory reproducing the step while finite-T Chevy (bare dimer) does not. | yes: that comparison is at T=0 for the dimer-inclusive theory; nothing at finite T isolates the dimer | none |
| B-02 (equilibrium) | Stationarity plus agreement with the FDA equilibrium prediction (Fig. 2, Fig. 4) is strong evidence; the waiting time was optimized for every dataset ("as exemplified in Fig. 2"). | yes, in B-02: the procedure is stated but its outcome is shown for one condition; the detailed-balance test is deferred to Ref. [35] | none |
| B-05 (spectral-function extraction) | All comparisons are in α-space with identical treatment of theory, so the conclusions do not depend on the correction. | yes: the review states this and judges only the extraction claim as narrower | none |
| E-05 (high-T shift) | The shift is reported as an observation and explicitly called "only partially understood". | partly: the observation is accepted relative to the stated zero; the review asks for the reference calibration, which the paper does not describe | none |
| B-08 (Contradicted) | "Strongly interacting regime" may mean only the immediate vicinity of unitarity. | yes: even at −0.03 and −0.01, α ≈ 0.35 > 0.3 in Fig. 4 | none; severity Minor |

## 6. Corrections made

| # | What was wrong | Correction | Files changed | Claims affected | Verdict changed? |
|---|---|---|---|---|---|
| 1 | n_Cs/n_Li range first read as 0.06–0.16 | re-read Fig. 11 at 250 dpi: 0.04–0.17 | 00_extraction.md, group_E.md, 06_synthesis.md | E-02 | no |
| 2 | Fig. 12b values first read approximately | re-read at 250 dpi; values updated | group_E.md | E-05, E-06 | no |
| 3 | Fig. 4 peak α near resonance first given as ≈0.5 | re-read at 220 dpi: 0.5–0.55 at +0.32/+0.41/+0.69 | group_B.md | B-08 | no |
| 4 | C-07 argument first used a linearised E_F shift with only the 1/(k_F a) route | rewritten to use the band construction visible in Fig. 5 (pure rescaling), with the other route as a check; conclusion unchanged | group_C.md | C-07 | no |
| 5 | A-07 recoil estimate was garbled | replaced by p²/(2M) = (p/p_F)²(m/M)E_F ≈ 0.19 E_F | group_A.md | A-07 | no |
| 6 | F-04 cited [48] without a citation id | linked to C-011 and marked unverified | group_F.md | F-04 | no |

No tier, verdict or severity was changed to satisfy the validator.

Final sweep: after corrections, a search of every phase file found no remaining use of a source marked as an error (none was marked as an error).

## 7. Outcome

Citation verification: partial.
Sources still unverified and the statements that rest on them: C-011 (Ref. [48], record only) — the remark in F-04 that much lower T/T_F is experimentally challenging. No verdict rests on it.
