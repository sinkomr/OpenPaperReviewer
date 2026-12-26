# Methods deep-dive

## Topic 1: One dot, one cavity, repeated spectra

**What the paper does.** Studies a single CsPbBr3 dot, the one of ref. [17]; 33 spectra over eight mode orders (Figs. 3, S5).

**What standard practice requires.** For a demonstration of an effect, one well-characterised emitter is enough; for a trend, several spectra at each condition.

**Assessment.** Sound for the demonstration. Gap for the trend: one spectrum at the largest mode volume, ten at the smallest, and only eight of the modes from 15 to 26.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Repeated spectra at p = 26 and a list of modes measured.

## Topic 2: Reference extraction and dip fitting

**What the paper does.** Gaussian fit to the same spectrum outside a 2 meV window, then two Lorentzians (Methods pp. 7-8).

**What standard practice requires.** Show that the result does not depend on the window and fit range.

**Assessment.** Sound in design: the raw dips are visible (Figs. 2a, S3), and the reviewer's simulation gives amplitude bias of at most about 2% for offsets up to 3 meV. Gap: window and range dependence are not shown, and normalised points near +-1 meV lie mostly above the fit.

**Claims affected.** B-05, C-02, D-04, F-02.

**What would close it.** Amplitudes for two or three window widths.

## Topic 3: Cavity parameters and mode order

**What the paper does.** Uses kappa "measured for each longitudinal mode" and lambda^3/V, giving neither the kappa values nor the source of V.

**What standard practice requires.** Both, with uncertainties, because C depends on Q/V.

**Assessment.** Gap. The plotted g^2 values are reproduced with kappa proportional to 1/p, so Q/V is nearly constant and the rise of C is not what a mode-volume change alone predicts. The stated Q range does not match kappa at p = 15.

**Claims affected.** B-03, D-02, D-03.

**What would close it.** A table of p, V, kappa and their uncertainties.

## Topic 4: Uncertainty and statistics

**What the paper does.** Spread-based error bars on a and g^2; standard errors and a t_s > 2 criterion for linewidths.

**What standard practice requires.** Propagation of fit, baseline, kappa and linewidth uncertainty into g [C-001 for the linewidth uncertainty].

**Assessment.** Sound for the linewidth comparison arithmetic. Gap: no systematic term on g or C, no error bars on the emission values, the +-50 ueV on the reference linewidth is dropped.

**Claims affected.** D-04, D-06, E-01, E-04.

**What would close it.** An uncertainty budget.

## Topic 5: Spectral resolution

**What the paper does.** Gives no spectrometer resolution.

**What standard practice requires.** State it when widths of 250-300 ueV are compared at the 10% level.

**Assessment.** Gap. Ref. [17] quotes 200 ueV for its envelope measurements [C-001]; whether the same setting was used here is unknown. Convolution preserves dip area, so g is little affected; depths and widths would be.

**Claims affected.** E-01, E-02, E-04.

**What would close it.** A measured instrument response.

## Topic 6: Model

**What the paper does.** Input-output transmission with phenomenological pure dephasing, averaged over a Gaussian cavity jitter (Eqs. 1-7, S4-S12).

**What standard practice requires.** The same; quasi-static averaging is appropriate for sub-kHz motion.

**Assessment.** Sound algebra. The numerical statement of Fig. S6 on offset independence is not reproduced by the paper's own Eq. (S7); the figure's legend is reproduced if a uniform background, not stated in the paper, is added to the cavity-frequency distribution. The text names Eq. (4) while the plotted values use the full area relation.

**Claims affected.** B-06, B-07, D-05.

**What would close it.** Released simulation and fitting code.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** A repository or a reason.

**Assessment.** Gap.

**Claims affected.** None directly.

**What would close it.** Spectra and fit code deposited with an identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis detail repeatable | departs | Topics 3, 6 |
| P-3 | Same values everywhere | departs | B-03; E-01 |
| P-4 | Numbers recompute | departs | D-05; other values recompute |
| P-5 | Figures match text | complies | C-01, C-02 |
| P-6 | Separate data separate | complies | C-01 |
| P-7 | Null comparison | not enough detail to tell | C-01 |
| P-8 | Protection against expectation | not applicable | automated fits of one emitter |
| P-9 | Alternatives measured | departs | D-02, E-03 |
| P-10 | Evidence for tier-3 claims | not applicable | none |
| P-11 | Independent lines | complies | D-06 |
| P-12 | Conclusions match results | departs | D-02, F-02 |
| P-13 | Values beyond limits | departs | D-03 |
| P-14 | Processing described | departs | Topic 2; D-05 |
| P-15 | Raw data shown | complies | Figs. 2a, S3a |
| P-16 | Robust to processing choices | not enough detail to tell | Topic 2 |
| P-17 | Sample size stated | complies | one dot, 33 spectra (Fig. S5) |
| P-18 | Effects with uncertainties | departs | D-06 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Topic 1 |
| P-20 | Scatter fits noise | complies | Figs. 3, S5 |
| P-21 | Uncertainties stated | departs | Topic 4 |
| P-22 | Uncertainties propagated | departs | Topic 4 |
| P-23 | Calibrations described | departs | Topics 3, 5 |
| P-24 | Power check for saturation | departs | C-01 |
| P-25 | kappa(p) and V(p) in predicted extinction | departs | D-02 |
| P-26 | Instrument response | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
