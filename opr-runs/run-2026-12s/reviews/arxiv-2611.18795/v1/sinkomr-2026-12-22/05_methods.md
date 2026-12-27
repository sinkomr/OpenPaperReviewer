# 05 Methods

## Topic 1: Microbridge thermometry and error budget

**What the paper does.** Standard two-island bridge with DC heating and AC resistance readout; R_total = (ΔT_h² − ΔT_s²)/(Q ΔT_s) (p10); SI 3 estimates noise, radiation and gas conduction.

**What standard practice requires.** Calibrated thermometers, heating power including lead dissipation, and a measured noise floor [C-015].

**Assessment.** Gap. The equation is the standard form and parasitics are small. TCR uncertainty, the lead term in Q and the beam conductance uncertainty are not budgeted, and Eq. S10 uses the DC current where the AC current is defined.

**Claims affected.** B-05, B-12.

**What would close it.** A calibration and noise table with a measured bare-device noise floor.

## Topic 2: Length series and contact resistance

**What the paper does.** About 28 devices at 1–30.5 µm; slope gives κ, intercept R_c (Fig. 2, S2).

**What standard practice requires.** A length series with equal end geometry and a stated treatment of contact resistance [C-002].

**Assessment.** Sound at 90 K and above; this is the strongest part of the work. Scatter at equal length (about ±7%) exceeds repeat errors, as device variation would, and no exclusion rule or device yield is stated. At 30–60 K the data scatter by large factors.

**Claims affected.** B-02, B-03, B-04.

**What would close it.** Device list with lengths, widths, raw resistances and exclusions.

## Topic 3: Cleaning, polymer and substrate controls

**What the paper does.** One device per cleaning route (Fig. 3c); polymer and substrate variants (Fig. 3f); one supported device by subtraction (SI 1.4).

**What standard practice requires.** Replicates, a residue-free reference, and measured residue coverage.

**Assessment.** Gap. No clean control, sample numbers and lengths are not given, the annealed samples do change, and the supported circuit puts R_c in series with a monolithic SiNx branch. SEM imaging, which can deposit carbon, is not ordered relative to the measurements.

**Claims affected.** C-01, C-04, C-06, C-07, C-08, E-01, E-02.

**What would close it.** Replicated dose series, a polymer-free control, raw values for supported devices.

## Topic 4: MD model and force-error correction

**What the paper does.** NEP-HNEMD, one cell size, four runs, a single factor 1.55 (p11–12, Figs. S5, S6).

**What standard practice requires.** Size and driving-force convergence, and per-system extrapolation to zero force error [C-005].

**Assessment.** Gap. The raw saturation trend is clear; absolute values and the agreement with experiment are weakly supported. Convergence tests are not shown. The text describes a Langevin thermostat in an NVE production run, which needs clarification.

**Claims affected.** D-01, D-02, D-03, D-05.

**What would close it.** Convergence plots and separate extrapolations for pristine and covered sheets.

## Topic 5: Characterisation and availability

**What the paper does.** Raman, SEM, TEM, EELS; no data or code statement.

**What standard practice requires.** Characterisation of measured devices where possible; data for the main figures.

**Assessment.** Raman layer and defect checks are sound. TEM/EELS are on separate specimens. R_total values and MD inputs are not deposited.

**Claims affected.** C-09, C-10, C-12.

**What would close it.** A data repository with raw resistances and MD inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Code and analysis detail | not enough detail to tell | Topic 4 |
| P-3 | Same samples and values | departs | claims C-09, E-06 |
| P-4 | Numbers recompute | departs | claims D-03, D-04; B-04 agrees |
| P-5 | Figures match text | departs | claims C-02, D-07 |
| P-6 | Panels are separate data | complies | Figs. 2 and S2 repeat 30, 150, 300 K, as labelled |
| P-7 | Controls | departs | Topic 3 |
| P-8 | Blinding and fixed analysis | not enough detail to tell | Topic 2 |
| P-9 | Alternatives tested | departs | claims C-01, C-07 |
| P-10 | Processing described | complies | Topics 2, 4 |
| P-11 | Unprocessed data shown | departs | claim C-08 |
| P-12 | Robust to choices | departs | Topic 4 |
| P-13 | Tier-3 evidence | departs | claims E-01, E-02 |
| P-14 | Independent evidence | departs | claim E-02 |
| P-15 | Conclusions match results | departs | claims C-04, E-04 |
| P-16 | Values beyond limits | complies | claim B-10 |
| P-17 | Sample size stated | departs | claims C-04, C-06 |
| P-18 | Effect sizes with uncertainty | departs | claim C-06 |
| P-19 | Exclusions disclosed | not enough detail to tell | Topic 2 |
| P-20 | Scatter and errors | departs | claim B-02 |
| P-21 | Uncertainty stated | complies | claims B-04, B-07 |
| P-22 | Uncertainty propagated | departs | claims B-05, C-08 |
| P-23 | Calibration described | not enough detail to tell | Topic 1 |
| P-24 | Contact resistance assumptions | complies | Topic 2; claim C-08 for supported device |
| P-25 | Heat balance and sensitivity | departs | claim B-12 |
| P-26 | Per-system force-error correction | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
