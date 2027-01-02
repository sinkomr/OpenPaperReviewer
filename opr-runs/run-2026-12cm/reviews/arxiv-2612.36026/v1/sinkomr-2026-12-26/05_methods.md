# Phase 5: Methods deep-dive

## Topic 1: Samples and comparison design

**What the paper does.** Two vitreous silicas from different suppliers, both low in hydrogen, compared with one hydrothermal α-quartz crystal measured earlier [1] (§2). XRD of all three (appendix).
**What standard practice requires.** A comparison in which the effect should be absent or different, with the varied property isolated (C-CONTROLS).
**Assessment.** Sound for reproducibility between glasses: the two agree closely in λs, ff and lineshape. Gap: glass and crystal differ in structure, hydrogen, channels and measurement campaign at once, so differences cannot be assigned to one of them; the paper states this for hydrogen (§4).
**Claims affected.** E-04, E-05.
**What would close it.** A wet (high-OH) fused silica and a low-OH crystal.

## Topic 2: Relaxation fitting

**What the paper does.** Global biexponential fit with the initial amplitude constrained to a smooth curve rising toward T = 0; ff free (§3). Reduced χ² near 1.
**What standard practice requires.** The constraint stated, and shown that features survive other choices (C-PROCESSING). Ref. [1] used a constant amplitude [C-001].
**Assessment.** Gap: the curve's form and values are not given, and no alternative fit is shown. Slow rates of 0.02–0.07 s⁻¹ correspond to T1 of 14–50 s against an 8Li lifetime of 1.2 s and a 10 s window, so λs, amplitude and ff are likely correlated (reviewer's estimate). Fitting the convolution with the beam pulse is standard and sound.
**Claims affected.** D-05, D-06, D-08, E-01.
**What would close it.** Publish A0(T); refit with free and constant-per-sample amplitude; show the correlation matrix.

## Topic 3: Peak assignment and activation

**What the paper does.** Compares glass rates with the crystal's curves and reads a shifted diffusive peak (§4).
**What standard practice requires.** A maximum observed, preferably at more than one field, before a peak position or barrier is inferred; Ref. [1] did both for the crystal [C-001].
**Assessment.** Gap: one field, no maximum up to 300 K.
**Claims affected.** D-02, D-03, D-04.
**What would close it.** Data above 300 K or at lower field.

## Topic 4: Inverse Laplace transform and model selection

**What the paper does.** One Tikhonov-regularized transform (α = 6×10³, EMS, 225 K); stretched fits rejected in text.
**What standard practice requires.** Stability to α and the λ window; numbers for the rejected model (reviewer judgement).
**Assessment.** Gap: the low-λ weight runs into the window edge; no χ² for the stretched form. The biexponential itself is well supported by χ².
**Claims affected.** C-02, C-03.
**What would close it.** Transform at two or three α with a wider window; table of χ².

## Topic 5: Resonance, comb and shift

**What the paper does.** biLorentzian and asymmetric-Lorentzian fits; MgO field reference; demagnetization correction (§3).
**What standard practice requires.** Calibration reference and uncertainties on fitted widths (C-UNCERTAINTY).
**Assessment.** The shift calibration and correction are sound and reproduce (B-03). Gap: Table 1 has no uncertainties, RF amplitude not stated, hole-burning data not shown.
**Claims affected.** B-02, B-05, B-06, B-07.
**What would close it.** Uncertainties, B1 values and the hole-burning traces.

## Topic 6: Consistency of text and figures

**What the paper does.** Compares values read from Figs 4 and 6 in prose.
**What standard practice requires.** Text numbers that follow from the figures (C-CONSISTENCY).
**Assessment.** Gap: several sentences in §3 and §4 disagree with the figures (rate ratio, low-temperature fraction, freeze-out, caption axes). The plotted data themselves are consistent between figures.
**Claims affected.** A-07, C-04, D-07, D-08, D-09.
**What would close it.** Correct the sentences.

## Topic 7: Availability

**What the paper does.** No data or code statement; "homemade codes" (§2).
**What standard practice requires.** Data for the main results available or a reason given (C-AVAILABILITY).
**Assessment.** Gap.
**Claims affected.** None directly.
**What would close it.** Deposit run files and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 7 |
| P-2 | analysis reproducible from text | departs | Topics 2, 4; B-07 |
| P-3 | comparison sample | complies | Topic 1 |
| P-4 | alternatives tested | departs | D-03, E-01, E-03, E-05 |
| P-5 | robustness to fit choices | departs | Topic 2 |
| P-6 | abstract matches results | departs | B-06, D-02 |
| P-7 | independent evidence lines | departs | E-01, B-06 |
| P-8 | values beyond limits | complies | none found |
| P-9 | samples consistent everywhere | complies | A-01, A-02 (values only) |
| P-10 | numbers follow from figures | departs | Topic 6 |
| P-11 | figures match text | departs | A-07, C-03, D-09 |
| P-12 | panels show separate data | complies | Figs 1–4, 7 compared |
| P-13 | sample size stated | complies | two glasses; counts per run stated |
| P-14 | effect sizes with uncertainties | departs | B-02; Table 1 |
| P-15 | scatter fits error bars | departs | D-06 (sample differences exceed bars) |
| P-16 | calibrations described | complies | B-03, Topic 5 |
| P-17 | relaxation peak observed | departs | D-02 |
| P-18 | fit correlations examined | departs | Topic 2 |
| P-19 | ILT stability shown | departs | C-03 |

## Effect on verdicts

No verdict changed.
