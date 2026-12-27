# Methods deep-dive

## Topic 1: Synthesis and evidence of location

**What the paper does.** DGU-sorted BNNT film, HC10H infiltration, rinse, 400 °C vacuum anneal (pp. 7-9). As-prepared film and filter spectra in Fig. S.4.
**What standard practice requires.** A control without accessible tube cores or without precursor under the same anneal, and a location-sensitive method. Unverified judgement (P-14).
**Assessment.** Gap. The sorting and Raman monitoring are documented; location inside BNNTs is not shown.
**Claims affected.** A-04, A-06, F-04.
**What would close it.** Controls and TEM/EELS.

## Topic 2: Excitation selection in resonance Raman

**What the paper does.** 245 frequencies from 532 nm maps (p. 9); 510 nm only for selected spots.
**What standard practice requires.** Resonance widths of confined chains are about 0.1 eV [C-003], so sampled frequencies should be checked at more than one energy.
**Assessment.** Gap. From Eg = 6.17e-3 ω − 9.22, 2.33 eV is resonant at ω = 1872 cm−1; weaker higher resonances [C-003] keep lower-frequency chains detectable. The CNT data at 532 nm show that chains far from resonance are still detectable, so the effect is a weighting whose size is unknown.
**Claims affected.** B-07, F-04.
**What would close it.** Repeat the maps at two other energies.

## Topic 3: Distribution statistics and the CNT comparison

**What the paper does.** Gaussian fit to BNNT; CNT histogram at 532 and 638 nm (Fig. 4a).
**What standard practice requires.** Same width statistic, independent units named, comparison data documented.
**Assessment.** Gap. The CNT data have no source or method; the factor of ten mixes range and FWHM; the number of films and maps is not given. Showing the full histograms is sound and made the recomputation possible.
**Claims affected.** B-06, B-08, B-09, D-04.
**What would close it.** Per-sample counts and matched statistics.

## Topic 4: Fitting, background, calibration and photodegradation

**What the paper does.** Lorentzian on linear baseline; scaled substrate subtraction for Fig. 3b; neon calibration; degradation measured (Fig. S.5).
**What standard practice requires.** Stated resolution and calibration uncertainty; described corrections.
**Assessment.** Mostly sound. Gaps: resolution and calibration uncertainty absent; polarization correction not described; PL spectra not subtracted.
**Claims affected.** B-01, B-05, E-01.
**What would close it.** State them.

## Topic 5: Model conversion to BLA

**What the paper does.** Hückel model [6] with a CNT-calibrated gap relation [C-003], stated openly as a re-parametrization (SI S.5).
**What standard practice requires.** Independent input or an error budget when compared with first-principles values.
**Assessment.** The disclosure is sound and Table S.3 reproduces. Gap: the gap assumed (2.35 eV) differs from the DMC free-chain gap (3.30 eV) [C-004] that accompanies the benchmark BLA; experimental extrapolations (2.18–2.56 eV [C-008]) bracket the assumed value.
**Claims affected.** D-01, D-02, D-04, D-05.
**What would close it.** Measured gap from a resonance profile.

## Topic 6: Consistency and availability

**What the paper does.** Main text, SI tables and figures.
**What standard practice requires.** Agreement between them, and a data statement.
**Assessment.** Gaps: Fig. S.7 PBE0 position and reference labels disagree with Table S.4; p. 5 statement on the longest wires disagrees with Fig. 4b; SI S.6 cites the substrate panel; no data or code statement. Table S.2 and S.3 arithmetic agrees.
**Claims affected.** C-01, D-06.
**What would close it.** Corrections and data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties including systematics | departs | B-06, D-01, E-01 |
| P-3 | Calibration and resolution | not enough detail to tell | Topic 4 |
| P-4 | Controls without tubes or precursor | departs | Topic 1 |
| P-5 | Alternatives tested by measurement | departs | A-06, B-07 |
| P-6 | Processing steps described | departs | Topic 4 |
| P-7 | Evidence proportional to tier 3 | departs | F-04, F-05 |
| P-8 | Internal consistency | departs | Topic 6 |
| P-9 | Independent units and samples | departs | Topic 3 |
| P-10 | Like-for-like width comparison | departs | B-08, D-04 |
| P-11 | Multiple excitation energies | departs | Topic 2 |
| P-12 | Trend test discriminates perturbation | departs | C-06 |
| P-13 | BLA conversion tested | departs | Topic 5 |
| P-14 | Encapsulation shown | departs | Topic 1 |

## Effect on verdicts

No verdict changed.
