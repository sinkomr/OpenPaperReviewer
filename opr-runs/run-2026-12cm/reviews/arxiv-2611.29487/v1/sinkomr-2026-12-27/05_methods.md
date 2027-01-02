# Phase 5: Methods deep-dive

## Topic 1: SdH Fourier analysis

**What the paper does.** δRxx = Rxx/Rmon − 1, FFT, frequencies converted to densities (Figs. 4, 7).

**What standard practice requires.** A frequency resolution 1/Δ(1/B) well below the separation read off the spectrum, a stated window and background, and stability of the peaks to both (first principles of Fourier analysis; C-003 also reports band-pass filtering and Lifshitz–Kosevich fits).

**Assessment.** Sound at positive Vg, where the sums reproduce the Hall density. Gap in the overlap region: separations are 1.4–1.6 times the resolution, the windows hold about two to four periods, and Rmon, window function and padding are not stated. The conversion n = f e/h is not written out.

**Claims affected.** C-02, C-03, C-04.

**What would close it.** Spectra for several windows and backgrounds, or two-term Lifshitz–Kosevich fits with uncertainties, and temperature dependence.

## Topic 2: two-carrier fitting

**What the paper does.** Fits RH(B) and Rxx(B) over 0.005–0.2 and 0.005–0.3 T; quotes 5–15 % errors (p. 3, Fig. 5).

**What standard practice requires.** Residuals and parameter uncertainties, and the validity of field-independent parameters.

**Assessment.** Sound in showing two fit ranges, the fitted parameters and a stated caveat on n. Gap: deviations near zero field (about 30 % at −1.75 V), no derivation of the errors.

**Claims affected.** B-04, C-04, D-03.

**What would close it.** A residual plot and a covariance analysis.

## Topic 3: gate calibration and consistency between figures

**What the paper does.** Plots densities against Vg (Figs. 3, 6, 8) and labels traces by Vg (Figs. 4, 5, 7).

**What standard practice requires.** One gate voltage per data set and a stated capacitance.

**Assessment.** Gap. Fig. 4 labels are 0.25 V above the Fig. 3 points; Fig. 6(a) open symbols are placed at density values; the text gives −0.75 V where Fig. 5 shows −1.75 V; the Fig. 3 caption calls n − p "n + p"; Fig. 2's legend repeats one density. Smaller slips: "d = dc) nm", "(10–40) nm" for the steep rise in Fig. 1(b), a Cyrillic unit letter for V in Fig. 4(a), and "dashed" for dotted lines in the Fig. 3 caption.

**Claims affected.** A-02, B-02, B-05, B-06, B-07.

**What would close it.** Corrected figures and captions and a capacitance value.

## Topic 4: self-consistent calculation

**What the paper does.** Four-band kP Schrödinger–Poisson [1] with κQW = 40 and 20.5.

**What standard practice requires.** All inputs listed; an independently justified dielectric constant or a clear statement that it is fitted (reviewer judgement; C-003 shows the inputs the method needs).

**Assessment.** Sound that κ is shown at two values and that the negative side was not used to choose it. Gap: κ is about twice the bulk value without quantitative justification; the symmetric-well density, an input of the cited method, is not mentioned; the disagreement below −3 V is not discussed.

**Claims affected.** D-01, D-02, D-03, D-05.

**What would close it.** An input table and a sensitivity plot for κ and n_sym.

## Topic 5: samples and replication

**What the paper does.** "Structures with a quantum well width of 32 nm were studied" (p. 2). Geometry is given.

**What standard practice requires.** The number of structures and which one each figure shows.

**Assessment.** Gap. The count and identifiers are missing.

**Claims affected.** E-01.

**What would close it.** A sample table, and a second width.

## Topic 6: uncertainties and data availability

**What the paper does.** Error bars on a few points of Figs. 3, 6 and 8. No data statement.

**Assessment.** Gap. The origin of the error bars is not given, and the sums and calculation differences are not tested against them.

**Claims affected.** C-04, D-03.

**What would close it.** Uncertainties on all densities and deposition of the raw Rxx(B), Rxy(B).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis reproducible | not enough detail to tell | Topics 1, 2 |
| P-3 | Stated uncertainties | departs | Topic 6 |
| P-4 | Propagated uncertainties | departs | claim C-04; Topic 6 |
| P-5 | Capacitance calibration | departs | claim B-06 |
| P-6 | Case with one branch | departs | claim E-02 |
| P-7 | Alternatives for two peaks | departs | claim C-03 |
| P-8 | Processing steps described | departs | Topic 1 |
| P-9 | Window and background robustness | departs | claim C-02 |
| P-10 | Summary matches results | departs | claims E-01, E-02, D-03 |
| P-11 | Independent measurements | complies | claim C-03 |
| P-12 | Consistent labels and values | departs | Topic 3 |
| P-13 | Numbers recomputable | complies | claims B-03, B-04 |
| P-14 | Number of structures | departs | Topic 5 |
| P-15 | Scatter against errors | not enough detail to tell | claim C-04 |
| P-16 | FFT resolution | departs | claim C-02 |
| P-17 | Peak degeneracy | complies | claims B-03, C-03 |
| P-18 | Fit quality | departs | claim B-04 |
| P-19 | Calculation inputs and κ | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
