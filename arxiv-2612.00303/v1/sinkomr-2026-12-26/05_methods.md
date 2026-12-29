# Phase 5: Methods deep-dive

## Topic 1: Samples and composition

**What the paper does.** Two growth routes (vapour transport for CuInP2S6, AgScP2S6; flux for CuScP2S6, AgInP2S6), EDS, one-reflection XRD (p. 2, Fig. 1).

**What standard practice requires.** Measured compositions with uncertainties, and control of the growth route when comparing compounds.

**Assessment.** Gap: no EDS numbers; growth route differs within both the In pair and the Sc pair; one crystal type per compound.

**Claims affected.** A-01, A-02, E-01

**What would close it.** EDS table; same-route batches.

## Topic 2: UV-Vis reflectance and gaps

**What the paper does.** Micro-reflectance on crystals on Si, Kubelka-Munk, hand tangents (p. 3).

**What standard practice requires.** Kubelka-Munk presumes diffuse reflectance from a scattering layer; fit ranges and uncertainties stated.

**Assessment.** Gap: the geometry does not match the model; large sub-gap signal in three of four; no uncertainties (A-03).

**Claims affected.** A-03, A-04, B-05, B-09

**What would close it.** Transmission, ellipsometry or powder diffuse reflectance.

## Topic 3: DUV PL acquisition

**What the paper does.** 248.6 nm NeCu laser, 40 Hz, 200 pulses, at least six spots averaged (p. 3). Above-gap excitation and spot averaging are sound.

**What standard practice requires.** Blank and substrate spectra, spectral-response correction, stated spot size and fluence, damage check.

**Assessment.** Gap: none of these is reported; spectra keep a floor at 4.8 eV (Fig. 4b).

**Claims affected.** B-01, B-06, D-08

**What would close it.** Blank, reference and repeat-exposure spectra.

## Topic 4: Spectral decomposition

**What the paper does.** Lorentzian fits in Igor Pro on an energy axis (p. 3, Fig. 2).

**What standard practice requires.** Justified component number and shape, baseline, residuals; Jacobian factor when converting a wavelength-dispersed spectrum to energy, I(E) = I(lambda) hc/E^2 [C-011, unverified].

**Assessment.** Gap: no Jacobian or constraints stated. The factor changes by (4.5/2.0)^2, about 5, across the plotted window, so relative areas and positions of broad bands depend on it; whether it was applied cannot be told.

**Claims affected.** B-02, B-07

**What would close it.** State the processing; show residuals and alternative models.

## Topic 5: Power dependence

**What the paper does.** Laser current 8-20 A, 0.2-4.6 microjoule per p. 3 (0.2-4.3 on p. 6), one compound (Fig. 4a).

**What standard practice requires.** Dark and background subtraction stated, log-log fit, integrated component intensities (general practice).

**Assessment.** Gap: exponents depend on an unstated offset; fixed-energy intensities mix overlapping components. Monotonic data with low scatter are a strength.

**Claims affected.** C-01, C-02, C-03, C-04

**What would close it.** Stated offset, component areas, all compounds.

## Topic 6: Temperature dependence

**What the paper does.** Instec stage, BaF2 window, 100 mTorr, 85-298 K (p. 3, Fig. 4b-c). A full series with fitted position and width is a strength.

**What standard practice requires.** High vacuum or blank cooling run to exclude condensation and cell luminescence; heating and cooling repeat.

**Assessment.** Gap: no blank run; one crystal; text and figure disagree on the shift.

**Claims affected.** D-02, D-05, D-08, D-09

**What would close it.** Blank and repeat runs.

## Topic 7: Availability

**What the paper does.** Data said to be in the manuscript and Supporting Information, otherwise on request (p. 11). SI not supplied with the preprint.

**What standard practice requires.** Raw spectra in a repository; SI posted with the preprint.

**Assessment.** Gap: Figs. S1-S3 and Tables S1-S2 are unavailable.

**Claims affected.** B-04, D-07, D-08

**What would close it.** Post the SI and raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis reproducible from text | departs | Topics 3-5 |
| P-3 | Uncertainties on reported values | departs | A-03; Topic 2 |
| P-4 | Instrument calibration and response | not enough detail to tell | Topic 3 |
| P-5 | Blank or null PL comparison | departs | B-06, D-08 |
| P-6 | Processing steps described | departs | Topics 2, 4, 5 |
| P-7 | Robustness to processing choices | departs | B-02, C-01 |
| P-8 | Above-gap emission evidence | departs | B-06, B-07 |
| P-9 | Second method per headline | departs | C-04, E-01 |
| P-10 | Abstract matches results | departs | C-06, C-01 |
| P-11 | Same samples and values | departs | C-06, D-02 |
| P-12 | Figures match text | departs | B-03, D-06 |
| P-13 | Separate panels, separate data | complies | Figs. 2, 4: all traces differ |
| P-14 | Replication number stated | complies | p. 3: at least six spots, one crystal |
| P-15 | Scatter fits measurement | complies | Fig. 4a, 4c |
| P-16 | Power-law offset and meaning | departs | C-01, C-03 |
| P-17 | Response and Jacobian corrections | not enough detail to tell | Topic 4 |
| P-18 | Component number justified | departs | B-02 |
| P-19 | Kubelka-Munk geometry | departs | A-03 |

## Effect on verdicts

No verdict changed.
