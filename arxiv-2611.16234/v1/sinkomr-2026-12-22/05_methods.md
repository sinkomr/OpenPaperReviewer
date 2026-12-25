# Methods deep-dive

## Topic 1: growth sequence and catalyst exchange

**What the paper does.** Ga-catalyzed GaAs stems, As anneal, In pre-deposition, then Sb (p. 7-10, Fig. 1).

**What standard practice requires.** Interrupted-growth checks of the particle at each step; reproducibility over runs.

**Assessment.** Sound in design; the interrupted-growth data exist in S1-S2 but were not available. Gaps: no run count or yield; In flux during the 1 min pre-deposition and temperature calibration not stated.

**Claims affected.** A-02, A-03, A-04.

**What would close it.** S1-S2, run and yield statistics.

## Topic 2: morphometry and kinetics

**What the paper does.** Cross-section SEM of four growths (Fig. 2); lengths and diameters quoted as single values.

**What standard practice requires.** Distributions from many wires at several times [C-004].

**Assessment.** Gap: two times, no statistics, a maximum quoted at 60 min.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Histograms at three or more times.

## Topic 3: electron microscopy and EDS

**What the paper does.** Side-view HRTEM with FFT, cross-section HAADF along the axis, EDS maps and line scans (Figs. 3, 4).

**What standard practice requires.** Fault counting along several wires in a zone where (111) faults are edge-on (geometric judgement, not tied to an outside source); quantified EDS with basis and uncertainty.

**Assessment.** Sound: lattice images at centre and facets are clear, and the combination of side view and cross-section is informative. Gaps: the axial view cannot reveal faults normal to the axis; GaAs stem phase (wurtzite in the FFT) not discussed; Ga level in InSb not quantified in the main text.

**Claims affected.** C-01, C-03, C-04, C-05.

**What would close it.** Full-length <110> imaging, strain mapping at the interface, quantified EDS.

## Topic 4: field-effect mobility

**What the paper does.** Fit with series resistance, FEM capacitance, two-terminal, one device (p. 15, Fig. 5a-c).

**What standard practice requires.** Stated capacitance model and several devices [C-001].

**Assessment.** The fit form is the established one. Gap: model inputs, correction, V_th, uncertainty and statistics.

Capacitance check (this review). Finite-difference solution of Laplace's equation, wire and contacts as equipotential metal at 1 V, Si at 0 V, SiO2 ε = 3.9, vacuum above; hexagonal wire with a flat facet on the oxide; uniform grid (5-10 nm) with mirror symmetry; outer boundaries zero-flux. Test against a round wire over a plane in vacuum: 22.8 vs exact 2πε0/acosh(h/r) = 23.1 aF/μm.

| Case | Result |
|---|---|
| Infinite wire, 120-130 nm, oxide 300-320 nm | 51-54 aF/μm |
| L = 1 μm, 120 nm wire, 320 nm oxide, contacts 130-200 nm thick, 0.4-1.6 μm wide | 37-43 aF |
| Same, no contact metal above the oxide | 51 aF |
| [36] geometry (100 nm, 285 nm), L = 1 μm | 41 aF |
| [36] geometry, L = 3 μm | 141 aF |

[36] plots C with a 0.8 factor applied (its Supplement S3): about 27 aF at L = 1 μm and 96 aF at 3 μm, that is about 34 and 120 aF classical, against 41 and 141 aF here. The slopes are about 43 and 50 aF/μm, so this solver reads about 20% high at both lengths relative to that model. Scaled by 1/1.2, the paper's geometry gives 31-36 aF classical, 25-29 aF with the 0.8 factor.

**Claims affected.** D-01, D-02.

**What would close it.** Published model geometry and correction; multiple devices.

## Topic 5: quantum transport

**What the paper does.** Zero-bias G(B, V_BG) of one short device, one line cut; dot data in the supplement (p. 16).

**What standard practice requires.** Bias spectroscopy for subband spacing, lever arm and g [C-014].

**Assessment.** Gap for quantization and g; dot and Kondo not assessable.

**Claims affected.** D-03, D-04, D-05, D-06.

**What would close it.** Bias spectroscopy, more devices, S5-S6.

## Topic 6: availability and reporting

**What the paper does.** No data or code statement; supplement not with the preprint.

**What standard practice requires.** Data for main results and the supplement accessible.

**Assessment.** Gap. Supplement numbering is also inconsistent (S3-S6) and the Fig. 3j caption names the wrong region.

**Claims affected.** A-04, D-06.

**What would close it.** Post the supplement and data with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | uncertainties | departs | B-02, D-01; Topic 4 |
| P-3 | null comparisons | departs | A-03; flux comparison present for B-01 |
| P-4 | alternatives measured | departs | B-04, D-03 |
| P-5 | processing described | not enough detail to tell | D-02, D-04 |
| P-6 | evidence proportion | departs | C-03, D-06 |
| P-7 | conclusions match results | departs | E-01, E-03 |
| P-8 | consistent values | departs | B-03, C-04 |
| P-9 | figures match text | departs | C-02, C-04 |
| P-10 | counts stated | departs | Topic 2; D-01 |
| P-11 | length distributions | departs | B-02 |
| P-12 | phase purity sampling | departs | C-01 |
| P-13 | capacitance model stated | departs | D-02 |
| P-14 | several devices, two sweeps | departs | D-01 |
| P-15 | bias spectroscopy | departs | D-03, D-05 |

## Effect on verdicts

No verdict changed.
