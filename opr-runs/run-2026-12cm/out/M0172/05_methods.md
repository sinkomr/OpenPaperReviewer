# Methods deep-dive

## Topic 1: Two-dimensional spectroscopy as used

**What the paper does.** Collinear frequency-tagged rephasing 2DCS with phase reference (p. 2), τ and t over 50 ps, one waiting time T = 200 fs, 2.5 mW, 700 fs pulses.

**What standard practice requires.** A check that the signal is third order, attention to pulse overlap at short T, and a waiting-time series where coherent and incoherent coupling are to be told apart [C-006; C-012 unverified].

**Assessment.** The detection scheme is sound and clearly described. Gaps: no power dependence; one T, shorter than the pulse; pulse chirp not discussed (700 fs against a transform limit near 0.18 ps for the plotted spectrum).

**Claims affected.** B-06, B-07, C-02, D-02, D-08.

**What would close it.** Power series; T from 1 to 10 ps; pulse characterization (spectrum, chirp).

## Topic 2: Linewidth and coherence-time analysis

**What the paper does.** Lorentzian fits to diagonal and cross-diagonal amplitude cuts; T2 = 2ħ/Γhom (p. 4).

**What standard practice requires.** Slice shapes valid at the actual inhomogeneity [C-002].

**Assessment.** Gap. The diagonal width is called the inhomogeneous width; the line shape differs from that of the paper's own model; no fit range, baseline, window or error-bar definition is given. The data themselves are of good quality at n = 4 and 5.

**Claims affected.** D-02, D-06, D-07.

**What would close it.** Joint fit of both slices for homogeneous and Gaussian widths; time-domain check of T2.

## Topic 3: Modelling and comparison

**What the paper does.** Third-order response with a two-body T-matrix self-energy, fitted a0, Λ0, Γ0; side-by-side maps (pp. 3–4).

**What standard practice requires.** Stated fit criterion, validity condition and a quantitative comparison.

**Assessment.** Sound: the equations are complete enough to re-evaluate, and this review reproduced Fig. 3 from them. Gaps: no fit criterion or parameter uncertainty; dilute limit not shown at high n (it depends on per-state densities that are not given); comparison is by eye and the amplitudes disagree. The fitted range Λ⁻¹ (4 to 18 nm) is smaller than the Rydberg excitons it describes (hydrogenic radius of order 25 nm at n = 4), which the paper does not discuss.

**Claims affected.** C-02, C-05, C-06, C-07.

**What would close it.** A peak-amplitude table, measured pulse spectrum in the model, density dependence.

## Topic 4: Sample, controls and replication

**What the paper does.** One 8 µm natural crystal, loosely mounted, 5 K (p. 2).

**What standard practice requires.** A stated number of spots or scans and a noise estimate.

**Assessment.** Gap: no repeat, spot or noise information; weak features (6P–7P, 7P widths) cannot be weighed.

**Claims affected.** B-05, D-02, D-05.

**What would close it.** Repeated maps and a second spot.

## Topic 5: Data processing and availability

**What the paper does.** Amplitude maps normalized to the 4P maximum; no description of windowing, zero padding or phasing; no data or code statement.

**What standard practice requires.** Each step described and data obtainable.

**Assessment.** Gap. Amplitude-only maps are a reasonable choice, but phase (real and imaginary parts), which separates shift from dephasing and tests the model far more sharply, is not shown.

**Claims affected.** C-05, D-02.

**What would close it.** Processing parameters, complex spectra, data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties and calibration | departs | B-02, D-02, D-06 |
| P-3 | control for effect absent | departs | B-05; Topic 1 |
| P-4 | alternatives tested by measurement | departs | B-03, C-07, D-05 |
| P-5 | processing described | not enough detail to tell | Topic 5 |
| P-6 | conclusions match results | departs | C-05, C-06, D-07 |
| P-7 | values agree and recompute | complies | B-08, D-04, D-06 (exceptions B-09, C-04) |
| P-8 | replication stated | departs | Topic 4 |
| P-9 | third-order regime shown | departs | Topic 1 |
| P-10 | waiting time against pulses | departs | A-04, B-06, B-07 |
| P-11 | valid lineshape analysis | departs | D-02, D-07 |
| P-12 | low-density condition | not enough detail to tell | C-02 |
| P-13 | comparison with established values | complies for energies and scaling; widths not compared numerically | B-02, D-03 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later revised C-02 (see 07_verification.md).
