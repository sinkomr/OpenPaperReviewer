# Phase 5: Methods

## 1. Comparative SHG susceptibility
**Sound:** quartz reference under the same objective; wavelength series; co- and cross-polarized azimuth series.
**Gaps:** Eq. B1's prefactor is about 1000 times that of the cited method (B-03). Intensity ratio R, quartz counts, pulse length, power at sample and the meaning of error bars are not given. A metal's sheet susceptibility extracted with real indices and no phase information is model-dependent. No surface preparation or air-exposure time is stated, although the SHG of PdTe2 changes with oxidation [C-002].

## 2. Four-wave mixing
**Sound:** separate pump and probe power series; polarization check; arithmetic of Eq. B2 reproduces.
**Gaps:** no treatment of absorption depth against the reference's effective length; no uncertainty.

## 3. THz reflection spectroscopy
**Sound:** time-domain field detection; power varied after the emitter, which leaves the input spectrum unchanged; a purged-box transmission measurement.
**Gaps:** no emitter, detector, field strength, angle, polarization, scan averaging, noise floor or windowing; mirror and sample scans in open air; reflectivity far below a metal's below 1 THz (D-03); no mirror power series.

## 4. Power-dependence fit
**Gaps:** axis label reads field where it must be power; an unstated constant term; quadratic and cubic terms collinear by the paper's own account; no errors (D-06, D-07).

## 5. Modelling
**Sound:** the step from current to radiated field is written out, and the Drude limit is checked.
**Gaps:** no comparison with data; injection kernel used for linear polarization (E-04); transmission applied over the whole path (E-03). Eq. 6 omits the factor n that Eq. C6 has; Eq. C7 keeps a factor n that is right for C6 only if the derivative stays inside the integral (writing it as Ω times the transform of E^n removes the n). The plotted spectra are normalized, so no conclusion changes.

## 6. Data and code
No data or code statement.

## Checklist close-out

| Item | Answer |
|---|---|
| P-1 | No data or code statement; fitting procedure not repeatable. |
| P-2 | Fig. 2d has unexplained error bars; Eq. B3 and Fig. 5b have none. |
| P-3 | References named; THz system not described. |
| P-4 | No mirror power series or noise floor. |
| P-5 | Collection mismatch, noise bias and smooth dispersion are not tested. |
| P-6 | THz Fourier processing and fit not described. |
| P-7 | Resonance, THz orders and applications exceed the evidence. |
| P-8 | Apparent THz reflectivity far from a metal's; χ(2) far above the earlier in-plane value. |
| P-9 | Fig. 5a axis, eV for THz, "Se" for Te, "PtSe2" in Acknowledgments, I²_probe, Fig. 7 caption "(i)" for "(l)". |
| P-10 | One crystal; number of positions and repeats not stated. |
| P-11 | Fails by about 1000. |
| P-12 | Disagrees with [C-002] by about 120. |
| P-13 | No peak. |
| P-14 | Not treated. |
| P-15 | Fails below 1 THz. |
| P-16 | Not stated. |
| P-17 | Not separable, as the paper says. |
| P-18 | Injection current not allowed. |

## Effect on verdicts

| Topic | Claims | Change |
|---|---|---|
| THz reference validity | D-02 to D-08, F-01 | already reflected in the Phase 3 verdicts |
| SHG conversion | B-03, B-04 | already reflected |
