# Phase 5: Methods deep-dive

## Topic 1: 51V NMR spectra and relaxation

**What the paper does.** Central-line spectra at 12 T along c at many pressures and temperatures (Figs. 2, 3, S2, S3, S8) and inverse-recovery T1 with a stretched multi-exponential (Figs. 4, S4-S7).

**What standard practice requires.** Fit function matched to the transition and spin; recovery quality shown. For V compounds, orbital and spin shifts separated before interpretation (unverified judgement).

**Assessment.** Sound for the spectra and relaxation: the recovery form for the I = 7/2 central line has coefficients that sum to 1, β stays near 1, and pressure coverage is dense. Gaps: no uncertainties on peak positions; the RbV3Sb5 ambient spectrum sits 0.23 MHz higher in Figs. 3f and S3a than in Fig. 2b without explanation.

**Claims affected.** A-01, C-01 to C-07.

**What would close it.** State field values per run and uncertainties.

## Topic 2: Pressure and Tc

**What the paper does.** Cu2O NQR manometer in the cell; Tc from the onset of the tank-circuit frequency shift (Figs. 9, S1).

**What standard practice requires.** Stated pressure and onset uncertainties (unverified judgement).

**Assessment.** Gap: neither is stated. The phonon frequency in the pressure formula has an impossible unit; Fig. S1 pressure labels differ slightly from the text.

**Claims affected.** A-04, B-01, B-06.

**What would close it.** Error bars on P and Tc.

## Topic 3: Line-shape modelling

**What the paper does.** Histograms of ν0 + Σ νi cos(qi(1−δ)·r + φi) over 12×80×80×3 sites, Lorentzian broadening, overlaid on one spectrum per compound (Figs. 5, 11).

**What standard practice requires.** A model whose phase assumptions match its wave vectors [C-009]; alternatives fitted to the same data with residuals and parameter counts.

**Assessment.** Gap, on three counts.

1. *Stated lattice too small.* The three wave vectors sum to (0,0,1); scaled by (1−δ) their phase sum is −2πδz, so on 12 layers and 80×80 cells the phases barely move and the recipe gives asymmetric, peaked shapes. A much larger lattice gives three independent phases, and the published histograms match that limit (integrated absolute difference of normalised areas: Fig. 5e 0.06 to 0.07 against 0.36 to 0.37 for the recipe; Fig. 5b 0.13 against 0.36 to 0.37). This is a fault of the description, not of the plotted shapes.
2. *Alternatives not excluded.* See the table.
3. *Amplitudes not determined.* Free fits of three independent cosines give ratios of about 2.6 to 3.3 : 1.4 : 1 (K) and between 1.2:1:1.4 and 1:1.3:1.3 (Rb), not 1:1:2 and 2:2:1.

Root-mean-square residual, in units of peak height, on traces digitised from Fig. 5c,f rendered at 600 dpi:

| Model (free parameters besides amplitude scale and offset) | KV3Sb5 0.69 GPa | RbV3Sb5 2.01 GPa |
|---|---|---|
| Independent triple-Q, stated amplitudes, centre and width | 0.042 | 0.036 |
| One Gaussian (centre, width) | 0.045 | 0.017 |
| Single-Q (amplitude, centre, width) | 0.034 | 0.023 |
| Double-Q (two amplitudes, centre, width) | 0.025 | 0.020 |
| Independent triple-Q (three amplitudes, centre, width) | 0.017 | 0.012 |
| Two Gaussians | 0.020 | 0.015 |
| Three Gaussians | 0.013 | 0.015 |

The first row has no fitted shape parameter; the others do. For KV3Sb5 the first row depends on the digitised frequency calibration at the 1 kHz level (0.030 with the centre free), so with a small shift the stated model beats one Gaussian there; for RbV3Sb5 it does not (0.040 with the centre free in an independent check). Baseline noise is about 0.004 (K) and 0.007 (Rb). The single- and double-Q fits need widths of 25-45 kHz, far above the paper's 2-2.4 kHz, so their success depends on allowing that width; the KV3Sb5 line without a density wave (1.28 GPa, 2 K) is about 30 kHz wide. An independent refit found lower residuals for the free K models (0.026, 0.015, 0.010), in the same order. Digitisation adds error that is small compared with these differences for the K right-side misfit, but not for differences of 0.005 or less. The fit used Monte Carlo phase sampling and least squares.

![Fig. 5 histogram, recipe and fits](figures/fig5_check.png)

*Left: the digitised Fig. 5(e) histogram of Wu et al. (arXiv:2609.22794v1) against the Appendix A recipe and three independent phases. Right: the digitised Fig. 5(f) trace with one Gaussian and with the stated-parameter independent triple-Q. Redrawn from the figure for comment.*

**Claims affected.** D-01 to D-07, E-01.

**What would close it.** Release code and raw spectra; fit all candidate models, including commensurate and disordered ones, across pressures.

## Topic 4: Knight shift and Korringa analysis

**What the paper does.** K(T) and 1/T1T at Pc2; α = 1 lines; a DOS calculation from shifted CsV3Sb5 bands (Fig. 6).

**What standard practice requires.** Independent orbital shift and hyperfine sign (unverified judgement; [C-012] is a V precedent for a shift that falls on cooling).

**Assessment.** Gap: K_orb is not reported, the sign of the hyperfine coupling is not stated although the analysis needs it to be negative, and the model is compared only qualitatively. The measured K(T) and 1/T1T are internally consistent between Figs. 6a, 6b and 6d.

**Claims affected.** F-02, F-03, F-05 to F-07.

**What would close it.** A K-χ analysis and an overlay of model on data.

## Topic 5: Phonon calculations

**What the paper does.** VASP and PHONOPY harmonic dispersions against pressure (Fig. 12).

**What standard practice requires.** Functional, k-mesh, supercell and relaxation stated; in supercell calculations only commensurate wave vectors are exact [C-013].

**Assessment.** Gap: none of these settings is given.

**Claims affected.** E-02, E-03, F-08.

**What would close it.** Full settings and a check of q resolution near M and L.

## Topic 6: Samples, replication and availability

**What the paper does.** Self-flux crystals; resistivity check; same crystals throughout.

**What standard practice requires.** Number of crystals stated; data and code available.

**Assessment.** Sound sample check; no crystal count, no data or code statement.

**Claims affected.** A-03, D-07.

**What would close it.** A repository with spectra and simulation code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties on quantities | departs | Topics 1, 2; B-01 |
| P-2 | Alternatives tested | departs | D-02, D-04, F-06 |
| P-3 | Evidence proportional to claims | departs | E-01, E-10, F-06 |
| P-4 | Internal consistency | departs | D-06, B-03, E-08 |
| P-5 | Processing repeatable | departs | D-07; Topic 3 |
| P-6 | Fit statistics, sample number | departs | D-05; Topic 6 |
| P-7 | Data and code available | departs | Topic 6 |
| P-8 | Line shape discriminates models | departs | Topic 3 |
| P-9 | Support beyond central line | departs | D-01 |
| P-10 | Orbital shift and hyperfine sign | departs | Topic 4 |
| P-11 | Phonon supercell stated | departs | Topic 5 |
| P-12 | Manometer and onset uncertainty | departs | Topic 2 |

## Effect on verdicts

The model comparisons of Topic 3 were made during Phase 3 and are reflected there. Phase 7 rechecked them and changed D-07's severity (see the verification log).
