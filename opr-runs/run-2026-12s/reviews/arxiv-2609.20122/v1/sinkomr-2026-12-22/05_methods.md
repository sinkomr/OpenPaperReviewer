# Methods deep-dive

## Topic 1: Time zero, phase and propagation through the sample

**What the paper does.** Common delay-stage origin; t = 0 at the THz peak measured by EOS in GaP (pp. 2–4). Sample 100 µm, co-propagating pump and probe.

**What standard practice requires.** A time zero tied to the sample position and, for a thick transparent sample, a model of pump–probe velocity mismatch. With ε0 ≈ 20.6 and ε∞ ≈ 4.85 [C-003], n(THz) ≈ 4.5, n(800 nm) ≈ 2.2 (phase index used for the group index), walk-off ≈ 0.78 ps.

**Assessment.** Gap. The walk-off is 0.65 of a period. For a uniform-depth detection, the depth average delays the apparent phase by π f Δt ≈ 2.0 rad (≈ 120°) and reduces the amplitude by sin(2.0)/2.0 ≈ 0.44. These are estimates that ignore dispersion, absorption, reflections (the internal echo arrives after 2nL/c ≈ 3.0 ps) and the probe's group index. A phase of 29° versus 90° or 180° cannot be interpreted without this.

**Claims affected.** A-02, D-01, D-03, E-03.

**What would close it.** In-situ time zero, a propagation calculation, or a thinner sample.

## Topic 2: Mechanism controls

**What the paper does.** One pump field, one polarization, temperature as the only varied parameter shown.

**What standard practice requires.** A variable that separates field-linear (Zeeman) from field-squared or electric drives: polarity reversal, fluence, polarization (unverified judgement; [C-005] supports only that selectivity was demonstrated in NiO).

**Assessment.** Gap. No trace above TN is shown, although the range is listed as 7–120 K; 101 K is a partial null.

**Claims affected.** D-03, E-04.

**What would close it.** THz polarity flip and field-strength series; a 120 K trace.

## Topic 3: Fitting and figure consistency

**What the paper does.** Single damped-sinusoid fits; fit phase quoted for Fig. 4a.

**What standard practice requires.** One stated model and convention, fit range, fixed parameters, uncertainties.

**Assessment.** Gap. The frequency fits are sound and reproduce from the plotted data. The Fig. 2a and Fig. 4a fits differ in phase by roughly a quarter period; the quoted 29° does not match the stated cosine formula; the Fig. 4a curve fixes 0.84 THz where the trace fits best at 0.80 THz. The 93 K lifetime reads 27 ps from the drawn fit and 20 ps in the text. The Fig. 4a trace is much less noisy relative to its signal (0.07 vs ≈ 0.6) than the Fig. 2a 9 K trace (0.028 vs 0.046); averaging or smoothing is not stated. Its relation to the 9 K trace is not stated.

**Claims affected.** C-02, C-03, D-01.

**What would close it.** Raw traces, scripts, and a table of fit parameters with intervals.

## Topic 4: Spectral analysis and linewidth

**What the paper does.** FFT and FWHM "from fits to the Fourier spectra".

**What standard practice requires.** Widths quoted only if resolved by the record, or a time-domain decay rate (unverified judgement: Fourier resolution).

**Assessment.** Gap. FFT bins are ≈ 29 GHz; FWHM values of 38–64 GHz are flat within errors and cannot reflect lifetimes of 20–80 ps (1/(πτ) = 4–16 GHz). Window, zero padding and line shape are not stated.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** A longer record, or decay rates from the time domain only.

## Topic 5: Temperature dependence

**What the paper does.** Ten temperatures, compared with Ref. 26 data and two curves.

**What standard practice requires.** A stated fit with parameters when a model is called a good description.

**Assessment.** Sound for the frequencies (clear peaks, small errors); gap for the model comparison, which departs by up to 0.08 above 80 K (Fig. 3a plots temperature error bars only). The paper's data and Ref. 26's points also differ there (0.86 vs 0.77 at 86 K), which is not discussed.

**Claims affected.** B-05, B-07.

**What would close it.** A fit to the present data; a thermometry check.

## Topic 6: First-principles model

**What the paper does.** Exchange, SOC and dipole energies; linear modes (p. 5).

**What standard practice requires.** Code, functional, U, structure, k mesh, and comparison with earlier values [C-004].

**Assessment.** Partly sound: the upper mode follows from the quoted numbers, and J2 and the dipolar anisotropy agree with earlier work. Gap: computational details are absent, the cited Ref. 37 is on a different material, and the two J1 labels appear exchanged.

**Claims affected.** F-01, F-03, F-05.

**What would close it.** A methods section or supplement.

## Topic 7: Data, code, sample and replication

**What the paper does.** Data on request; one crystal; number of scans not given.

**What standard practice requires.** Deposited data for headline traces; scan number and reproducibility; domain state of an antiferromagnetic crystal.

**Assessment.** Gap.

**Claims affected.** C-01, E-03.

**What would close it.** A repository, scan counts, and a statement on domains.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis and computation repeatable | departs | Topics 3, 6 |
| P-3 | Uncertainties on headline values | departs | B-05, C-03; Topic 3 |
| P-4 | Time zero and calibration | departs | Topic 1 |
| P-5 | Null measurement | not enough detail to tell | Topic 2 |
| P-6 | Alternatives tested | departs | D-03, E-03 |
| P-7 | Processing steps stated | departs | Topic 3 |
| P-8 | Robustness to fit choices | departs | D-01; Topic 3 |
| P-9 | Conclusions match results | departs | E-01, E-04 |
| P-10 | Internal agreement | departs | D-01, B-07, F-01 |
| P-11 | Panels consistent | departs | D-01; Topic 3 |
| P-12 | Replication and scatter | departs | C-01; Topic 7 |
| P-13 | Velocity mismatch | departs | Topic 1 |
| P-14 | Excitation channel tested | departs | Topic 2 |
| P-15 | Linewidth resolution | departs | Topic 4 |
| P-16 | Exchange constants compared | departs | F-01 |

## Effect on verdicts

No verdict changed.
