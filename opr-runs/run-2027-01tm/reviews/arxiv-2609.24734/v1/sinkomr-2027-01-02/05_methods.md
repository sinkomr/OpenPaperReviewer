# Phase 5: Methods

## Topic 1: Device, geometry and sample count

**What the paper does.** One dual-gated hexalayer device aligned to the top hBN (Fig. 1a; p. 4). Contact geometry, channel size, excitation current and probe assignment are not in the main text.

**What standard practice requires.** Geometry and probes, since Rxx values are compared with h/2e².

**Assessment.** Gap. Without the geometry Rxx cannot be converted to resistivity or tested against quantization, and the sign of Rxy cannot be checked. The twist-angle determination from full filling is sound (A-01). The D sign convention conflicts with Fig. 1a (A-04).

**Claims affected.** A-04, B-03, C-07.

**What would close it.** A device image with probes, the measurement circuit, and the D formula.

## Topic 2: Magnetotransport processing and consistency between data sets

**What the paper does.** Symmetrizes Rxx and anti-symmetrizes Rxy in B (Figs. 2–4).

**What standard practice requires.** Symmetrization is standard; raw sweeps in both directions are needed where hysteresis is argued to be absent.

**Assessment.** Sound processing, with two gaps. Overall Hall sign differs between Fig. 2 and Figs. 3–4. Zero-field Rxx at nominally equal conditions differs: 13.4 kΩ (Fig. 2c) against 12.07 kΩ (Fig. 2e) at ν = 2.12, 30 mK. No raw data shown.

**Claims affected.** B-03, C-07, E-02.

**What would close it.** Raw up and down sweeps; the sign convention; an explanation of the 10 % difference (cool-down, filling calibration or drift).

## Topic 3: Temperature-dependence fits

**What the paper does.** R0 + AT² below the resistance maximum and a logarithm above (Fig. 2e); A with error bars (Fig. 2f).

**What standard practice requires.** A stated window, residuals, and a demonstration that A is stable [C-014 for the meaning of A].

**Assessment.** Gap. The refit of the plotted data reproduces A for a window to about 4.5 K, and shows strong window dependence; ν = 2.12 and 2.17 rise on cooling below 1–2 K. Denser points below 1 K than between 2 and 6 K leave the decisive range thinly sampled. The data themselves are clean and cover three decades in T, which is a strength.

**Claims affected.** C-01, C-04, C-06.

**What would close it.** R − R0 against T² with the window marked; A against window.

## Topic 4: Hall analysis

**What the paper does.** RH = Rxy/B, fit to RH0 + A* exp(−ηB^β), and nH = 1/(eRH) (Fig. 3c,d).

**What standard practice requires.** Comparison with multi-carrier forms; caution in reading nH where RH crosses zero; oscillation-based Fermi-surface sizes [C-002, C-010].

**Assessment.** Gap. β ≈ 2 is expected by symmetry; the nH divergence is the zero of RH; fit parameters are not given.

**Claims affected.** D-05, D-06, F-03.

**What would close it.** Parameters and residuals for competing forms; Fermi-surface areas.

## Topic 5: Controls and alternative states

**What the paper does.** Argues by text against semimetal, isospin-ordered and antiferromagnetic states; points to moiré-distant data in the supplement.

**What standard practice requires.** A measurement that separates each alternative; field-angle dependence.

**Assessment.** Partly sound: the non-monotonic Rxx excludes constant-parameter two-carrier transport (E-01), and in-plane field data are said to exist (unavailable). The other alternatives are not tested in the main text.

**Claims affected.** E-02, E-03, D-10, F-01.

**What would close it.** The moiré-distant control in the main text; B∥ and B⊥ maps compared with each candidate state.

## Topic 6: Evidence for local moments and a Kondo scale

**What the paper does.** Infers both from transport alone.

**What standard practice requires.** An independent Kondo or coherence scale and a Fermi-surface change across breakdown [C-002, C-003].

**Assessment.** Gap.

**Claims affected.** F-01, F-03, F-05, D-01.

**What would close it.** Compressibility or entropy near ν = 2; quantum oscillations; a g-factor.

## Topic 7: Availability

**What the paper does.** No data or code statement in v1; Supplemental Material cited with a "[url]" placeholder.

**Assessment.** Gap for this review: the supplement could not be obtained.

**Claims affected.** A-03, B-04, B-05, C-03, C-06, D-10.

**What would close it.** The supplement and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | C-04, D-02 |
| P-3 | Instruments and geometry described | not enough detail to tell | Topic 1 |
| P-4 | Control without the effect | not enough detail to tell | B-02, D-10 |
| P-5 | Alternatives tested by measurement | departs | Topic 5 |
| P-6 | Processing and fits robust | departs | Topics 3, 4 |
| P-7 | Evidence for tier-3 claims | departs | F-01, D-04 |
| P-8 | Conclusions matched to results | departs | F-01, F-02 |
| P-9 | Values consistent across figures | departs | Topic 2 |
| P-10 | Device count and repeats | departs (one device, repeats not stated) | Topic 1 |
| P-11 | Scatter fits measurement | not enough detail to tell (noise not stated) | Topic 3 |
| P-12 | Fermi-surface change shown | departs | D-06, F-03 |
| P-13 | Zeeman scale against kB T* | departs | B-06 |
| P-14 | Quantization tests | departs | C-07 |
| P-15 | Hall anomaly separated | departs | D-05, D-07 |
| P-16 | T² window and KW ratio | departs | C-04, C-05 |

## Effect on verdicts

This phase changed no verdict. Phase 7 later re-rated B-03, C-05, D-04, D-05, E-03 and F-03 (see 07_verification.md).
