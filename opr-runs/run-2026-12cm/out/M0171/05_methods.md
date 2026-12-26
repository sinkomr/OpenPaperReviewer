# Methods deep-dive

## Topic 1: two-camera imaging and radius extraction

**What the paper does.** 1 frame/min and 100,000 frames/s from orthogonal views; Canny edges and Taubin circle fits (p. 13).

**What standard practice requires.** A stated spatial calibration and radius uncertainty, and a shape measure where the object is not a sphere.

**Assessment.** Sound for the slow spherical stage, where the raw histories are shown with all their scatter (SI Figs. 3, 4). Gap: no calibration or uncertainty; for creased cavities the two views give critical radii differing by 2.7 (Fig. 2C, D).

**Claims affected.** B-06, F-03, D-02.

**What would close it.** Calibration, per-event radii from both views, and a shape-resolved measure at nucleation.

## Topic 2: specimen preparation and thermal history

**What the paper does.** Both specimen types cured 60 min at 60 °C. Rheometry specimens are held minutes at 80 °C; EIC specimens spend 110 to 310 min at 80 °C (pp. 12-13).

**What standard practice requires.** The same cure state for data combined into one model. Published Sylgard 184 moduli depend on cure schedule [C-008].

**Assessment.** Gap: the EIC network has probably cured further, so G measured on rheometry specimens may not be the G of the EIC specimen. The size of this effect is not known here (hypothesis; a rheometry time sweep at 80 °C over 5 h would test it). Moulds printed in SLA resin can also affect platinum cure; this was not checked against a source.

**Claims affected.** E-05.

**What would close it.** Full post-cure of all specimens, or rheometry after the same thermal history.

## Topic 3: cavitation-pressure reconstruction

**What the paper does.** Neo-Hookean spherical solution at the effective critical radius (SI Eq. 37).

**What standard practice requires.** A formula applied within its range: smooth spherical cavity; finite chain extensibility or creasing treated at large contraction [C-002].

**Assessment.** Gap for 17.5:1 and 25:1: the λ^-4 term turns one strongly creased event into about 300 MPa and sets the arithmetic mean. The paper's cautions are appropriate but do not show this.

**Claims affected.** C-01 to C-04.

**What would close it.** Per-event values, medians, and a finite-element or Gent reconstruction for creased shapes.

## Topic 4: transient model and pressure closure

**What the paper does.** Incompressible Rayleigh-Plesset equation, neo-Hookean plus Hencky-Maxwell branches, pb R³ = const (SI 2).

**What standard practice requires.** Physically justified initial pressure and stress state, with sensitivity tests [C-012].

**Assessment.** The equations are stated completely enough to integrate, and for the 10:1 case the integration reproduces the measured transient, which is a strength. The closure is implausible for strongly collapsed cavities (pb(0) about 1 GPa, beside an elastic term of about 10 GPa). The low-Mach approximation is adequate at 14 m/s against a sound speed near 1 km/s.

**Claims affected.** D-01, D-02, D-03, E-06.

**What would close it.** A sensitivity test over pressure closures and reference states, a shape-resolved treatment, and the released code.

## Topic 5: parameter identification

**What the paper does.** Four parameters per event by pattern search on PCHIP-interpolated radii; windows of 89 to 1032 µs (SI 5-6).

**What standard practice requires.** Intervals or a posterior per parameter, residuals, and relaxation times within the resolved range.

**Assessment.** The paper says interpolated points are not independent data, which is sound. Gap: no residuals, bounds or identifiability test; several τ are 30 times shorter than the frame interval.

**Claims affected.** D-04, E-06.

**What would close it.** Profile likelihoods on each event.

## Topic 6: rheometry and superposition

**What the paper does.** Strain and frequency sweeps at 80 °C, TTS from -5 to 115 °C (p. 12-13, SI 10).

**What standard practice requires.** Master curves that agree with the direct sweep at the reference temperature; all specimens or their spread shown.

**Assessment.** The amplitude sweeps and the linear-range choice are sound. Gap: SI Fig. 9 and Fig. 4B disagree at 80 °C, and Fig. 4B disagrees with the mean symbols of Fig. 4D in G''.

**Claims affected.** E-02, E-03, E-04.

**What would close it.** All specimen curves and one overlay.

## Topic 7: statistics and combination of data

**What the paper does.** n = 3 EIC events and 5 to 7 rheometry specimens; arithmetic mean ± SD in tables; SD of log10 in bands, centred on the mean-parameter curve.

**What standard practice requires.** A centre and spread suited to skewed data.

**Assessment.** n is stated. Gap: with scatter as large as the value, arithmetic means (pressure, G1, G2) describe no specimen, and a band in log units around an arithmetic-parameter curve is not a ±1 SD interval of the same distribution.

**Claims affected.** C-02, D-04, E-06.

**What would close it.** Individual values and medians or geometric means.

## Topic 8: availability

**What the paper does.** Data and code promised on publication (p. 13).

**Assessment.** Gap: nothing can be rerun with the authors' code now.

**Claims affected.** D-01, D-02.

**What would close it.** Deposit histories, per-event parameters and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 8 |
| P-2 | analysis reproducible from text | not enough detail to tell | D-02; Topic 4 |
| P-3 | propagated uncertainty | departs | C-01; Topic 7 |
| P-4 | calibrations described | departs | Topic 1 |
| P-5 | inversion tested on known case | departs | D-01, F-02 |
| P-6 | alternatives measured | departs | C-03, D-04 |
| P-7 | processing steps described | complies | Topic 5 |
| P-8 | robustness to processing | departs | D-04 |
| P-9 | evidence proportionate | departs | E-05 |
| P-10 | conclusions match results | departs | E-05 |
| P-11 | values beyond limits | departs | C-02, D-03 |
| P-12 | internal consistency | departs | A-03, B-02, B-06, E-03 |
| P-13 | numbers recomputable | departs | C-01, A-02 |
| P-14 | figures match text | departs | B-06, E-02 |
| P-15 | n and representative choice | not enough detail to tell | D-01; Topic 7 |
| P-16 | averaging suited to spread | departs | C-02; Topic 7 |
| P-17 | relaxation times resolvable | departs | D-04 |
| P-18 | initial pressure justified | departs | D-03 |
| P-19 | master curves agree | departs | E-02 |
| P-20 | combined forward simulation | departs | E-05 |
| P-21 | diffusivity against sorption | departs | B-03 |
| P-22 | spherical formula range | departs | C-02 |

## Effect on verdicts

No verdict changed in this phase (see 07_verification.md for later changes).
