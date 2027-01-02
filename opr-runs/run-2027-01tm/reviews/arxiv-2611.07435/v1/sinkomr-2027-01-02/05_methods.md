# Methods deep-dive

## Topic 1: Geometry extraction, strain model and calibration

**What the paper does.** Extracts AA12/AA23 sites from dI/dV contrast (S2.2), averages moiré vectors, solves a nine-parameter strain and twist model (S3).

**What standard practice requires.** Drift and scan-frame calibration tied to the atomic lattice in the same images, and uncertainties on derived strains (unverified judgement).

**Assessment.** Twist angles and their 0.12° mismatch are sound: they follow from period ratios and this review reproduced them. Layer strains are a gap: |l2| in Eq. S14 is 2.5% long, no error budget, and the two-solution choice rests on 0.048° against a 0.14° residual.

**Claims affected.** A-04, A-05, A-07.

**What would close it.** A drift-correction step, atomic calibration of each moiré image, quoted uncertainties.

## Topic 2: Spectroscopy, gating and gap definition

**What the paper does.** Lock-in dI/dV at 200 mV, 200 pA setpoint, 2 mV excitation at 4.5 K; back gate ±100 V for ν = ±4; subtracts a measured 0.07 nS background (S4).

**What standard practice requires.** A stated gap criterion, statistics over positions, and attention to setpoint and tip-gating effects (unverified judgement).

**Assessment.** Background subtraction with a measured tip-retracted trace and the inset error bars are sound. The shaded windows of Fig. 3d,e (about 38 and 48 meV) support the ∼40 meV value approximately. Gap: no criterion for the ∼40 meV gap; no count of spectra or domains; gate calibration for ν = ±4 not described.

**Claims affected.** C-01, C-02, C-03, C-04, C-06.

**What would close it.** Gap widths with criterion, number of positions and spread; setpoint-independence check.

## Topic 3: Domain-wall measurement and controls

**What the paper does.** One wall and one domain average per filling, an in-gap map at E = 0, one line cut; a substrate step as a second boundary.

**What standard practice requires.** Spectra along and across each wall; a boundary where the topological mechanism is absent; a perturbation test (unverified judgement).

**Assessment.** The in-gap map showing a connected wall network is a clear observation. Gaps: no spectra along a wall, no non-topological control (the step shows stronger in-gap weight and is not claimed as topological), no field or scattering test.

**Claims affected.** D-01, D-03, D-05, D-06.

**What would close it.** Position-energy maps along walls; field dependence or interference measurements.

## Topic 4: Continuum-model comparison

**What the paper does.** Equal-twist unstrained domain model (S1.1) and a one-dimensional double-tanh wall supercell (S1.2), 2 meV broadening.

**What standard practice requires.** Use the measured geometry and gate condition, state free parameters, compare quantitatively (unverified judgement).

**Assessment.** The model and its parameters are stated fully enough to re-implement, which is a strength. Gaps: measured strain and unequal twists not used; gate field absent; wall width set rather than fitted in any shown way; calculated gap widths not compared with measured ones.

**Claims affected.** C-01, D-02, D-09, D-10, A-06.

**What would close it.** Calculation with measured geometry and displacement field and a numerical comparison.

## Topic 5: Sublattice imaging

**What the paper does.** dI/dV at atomic resolution referenced to a simultaneous topograph across one wall (Fig. 4a-f), and at two energies in one domain (h,i).

**What standard practice requires.** Described registration, a Fourier or site-averaged measure of asymmetry with uncertainty, repetition (unverified judgement).

**Assessment.** Taking both domains in one scan with the same tip is a good control. Gaps: no quantitative asymmetry or uncertainty; how a 0 meV map was acquired "simultaneously" with a 1 V setpoint topograph is not stated; h,i lack their topographs. This review's demodulation of the raster finds the net reversal but in the strip demodulation only one of three lattice directions changes sign.

**Claims affected.** E-01, E-02, E-05.

**What would close it.** Publish raw grids; plot the asymmetry against position across the wall with error bars.

## Topic 6: Replication and data availability

**What the paper does.** One device; number of domains and walls behind each result not stated; no data or code availability statement.

**What standard practice requires.** Stated sample sizes and accessible data (unverified judgement).

**Assessment.** Gap.

**Claims affected.** C-01, D-01, D-04, E-01.

**What would close it.** Deposit topographs, grids and analysis scripts; state N for each average.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis re-implementable | not enough detail to tell | Topics 1, 5; claim D-09 |
| P-3 | Uncertainties on headline values | departs | claims A-05, C-01 |
| P-4 | Uncertainty propagation | departs | Topic 1 |
| P-5 | Calibration described | departs | Topic 1; claim A-05 |
| P-6 | Control where effect absent | departs | claim D-05; Topic 3 |
| P-7 | Alternatives tested | departs | claims D-03, D-05 |
| P-8 | Processing steps described | departs | claim E-05; Topic 5 |
| P-9 | Robust to processing, visible in raw | not enough detail to tell | claims B-01, E-01 |
| P-10 | Evidence matches tier-3 claims | departs | claims D-05, E-02 |
| P-11 | Abstract matches results | departs | claim D-01 |
| P-12 | Values consistent and recomputable | departs | claims C-01, C-03 |
| P-13 | Figures show what text says | departs | claim C-02; others comply |
| P-14 | Independent counts stated | departs | Topic 6 |
| P-15 | Example choice and scatter | not enough detail to tell | claims C-04, E-01 |
| P-16 | Non-topological wall states excluded | departs | claim D-05 |
| P-17 | Gap criterion and gating | departs | Topic 2 |
| P-18 | Registration and tip controls | not enough detail to tell | Topic 5 |
| P-19 | Model matches experiment conditions | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
