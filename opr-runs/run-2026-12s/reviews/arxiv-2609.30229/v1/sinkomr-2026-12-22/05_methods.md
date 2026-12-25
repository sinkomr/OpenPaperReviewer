# Methods deep-dive

## Topic 1: Growth and composition control

**What the paper does.** Sequential Ag and TaO2 layers, Ag flux by QCM, TaO2 rate from a sapphire calibration confirmed by XRR, 500-600 C, 1e-5 Torr of 80% O3 (p. 4).

**What standard practice requires.** For a new compound with a volatile cation, the delivered flux ratio or the adsorption-control window and the film's measured cation ratio (unverified judgement; no benchmark source opened).

**Assessment.** Gap. The flux calibration is described, but no per-layer dose, shutter time, temperature per film or Ag:Ta ratio is reported in the main text. Ag is volatile in this temperature range (unverified judgement).

**Claims affected.** B-01, C-08, E-03, E-04, D-07.

**What would close it.** RBS or ICP (or calibrated EDX) Ag:Ta for both films, and the dosing recipe.

## Topic 2: XRD

**What the paper does.** theta-2theta with Laue fringes, asymmetric RSMs on both orientations, rocking curves of film and substrate (Fig. 2).

**What standard practice requires.** An asymmetric RSM for strain state, a stated FWHM definition, and a lattice constant compared with the elastically expected value [C-009].

**Assessment.** Sound for strain state: (001) coherence is clear, (111) coherence is consistent within a small margin. Gaps: printed rocking-curve widths do not match the plotted curves (C-05, C-06); no uncertainties; the out-of-plane constant is not compared with a strained expectation (C-11); the (111) map is labelled 201 but plots {211} coordinates (C-14); the plotted (001) Qx is about 1.5% below 1/aSTO.

**Claims affected.** C-03 to C-14.

**What would close it.** Raw scans, fit model for FWHM, uncertainties, and a Poisson ratio.

## Topic 3: Electron microscopy and EDX

**What the paper does.** HAADF-STEM of one FIB lamella per film, 20 frames averaged; EDX net-count maps.

**What standard practice requires.** Stated field of view and number of areas; for interface widths, the probe broadening and lamella thickness (unverified judgement).

**Assessment.** Images are clear and show the (111) disorder, which the paper reports. EDX evidence is only in the missing supplement; the main text gives no width or composition numbers.

**Claims affected.** D-01 to D-07.

**What would close it.** Figs. S6, S7 with quantification.

## Topic 4: Spectroscopy and surface probes

**What the paper does.** In situ XPS, RHEED, ex situ AFM.

**What standard practice requires.** Spectra with fits and energy reference; images with statistics.

**Assessment.** RHEED supports the qualitative statements. XPS and AFM evidence is only in Figs. S1-S3, not available.

**Claims affected.** B-02 to B-07.

**What would close it.** The supplement.

## Topic 5: Replication, uncertainty and availability

**What the paper does.** One film per orientation is shown. Data DOI printed as a placeholder.

**What standard practice requires.** Number of growths stated; a working repository identifier.

**Assessment.** Gap.

**Claims affected.** E-04, E-05.

**What would close it.** Number of films grown and reproduced; a resolving DOI.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | working data identifier | departs | claim E-05 |
| P-2 | analysis steps reproducible | departs | claims C-05, C-06, C-09 |
| P-3 | uncertainties and calibration | departs | claims C-09, C-10; Topic 2 |
| P-4 | substrate reference for quality | complies | claim C-07 |
| P-5 | alternatives tested | departs | claims C-02, C-08, D-07 |
| P-6 | number of films and areas | not enough detail to tell | Topic 5 |
| P-7 | conclusions match results | departs | claims D-02, D-03, E-03 |
| P-8 | independent lines of evidence | complies | claims C-03, D-01 (XRD and STEM agree) |
| P-9 | consistency of values and figures | departs | claims C-05, C-06, C-14, A-05 |
| P-10 | cation stoichiometry measured | departs | Topic 1; claim E-03 |
| P-11 | growth recipe repeatable | departs | Topic 1; claim B-01 |
| P-12 | expected strained constant compared | departs | claim C-11 |
| P-13 | RSM resolution vs mismatch | complies | claims C-03, C-04 |
| P-14 | interface width systematics | not enough detail to tell | claims D-02, D-06 |

## Effect on verdicts

No verdict changed.
