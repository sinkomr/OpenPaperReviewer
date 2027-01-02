# Phase 5: Methods deep-dive

## Topic 1: Resistivity and its units

**What the paper does.** Fig. 2 plots ρ(T) from 0 to 8 GPa with the main axis in "Ω-mm" and the inset in Ω m.

**What standard practice requires.** A plotted resistivity should agree with the transport analysis that uses it.

**Assessment.** Gap. The σxy fits (Fig. 12) and carrier parameters (Fig. 9) imply zero-field resistivities about 10–15 times the Fig. 2 values at 1–3 GPa. A related preprint by the same group plots the CVT crystals in mΩ cm, with an ambient peak of about 4 mΩ cm [C-003], against 2.7×10^-3 "Ω-mm" (0.27 mΩ cm) here. Both are explained if the main-axis values are in Ω cm; that is an inference. It is supported by Fig. 12a: at 1 GPa and 5 T, σxy = ρxy/(ρxx² + ρxy²) from Figs. 2, 3a and 4a gives about −2.0×10^5 Ω^-1 m^-1 with Ω cm (plotted −2.06×10^5) and about −2.9×10^5 with Ω mm. The inset values (8.7×10^-8 Ω m) equal the main-panel values read as Ω mm, so it would carry the same factor. Sample-to-sample or cell-to-cell differences of about 3 remain between this Fig. 2 and that preprint at 1–2 GPa. Ratios quoted from Fig. 2 are unaffected.

**Claims affected.** D-01, D-07; absolute values anywhere from Fig. 2.

**What would close it.** Sample dimensions, and the axis unit checked against them.

## Topic 2: Superconductivity test

**What the paper does.** One resistance drop at 8 GPa (Fig. 2 inset) and a similar one in a flux crystal at 7 GPa (Fig. 10).

**What standard practice requires.** Zero resistance, field and current dependence, preferably diamagnetism, as Zhou et al. report for this compound [C-001].

**Assessment.** Gap. None is shown. The 8 GPa MR at 1.5 K (Fig. 3h) is flat, which is not what a sample with a field-suppressible transition at 1.8 K would give.

**Claims affected.** A-07, A-08, E-08.

**What would close it.** R(T, H) and I–V at 8 GPa on the same contacts, to below 1 K; ac susceptibility.

## Topic 3: Multi-carrier analysis

**What the paper does.** Four-parameter Drude fit of σxy alone, 0–5 T, separately at each temperature and pressure (Eq. 2); one-band formula where ρxy is linear.

**What standard practice requires.** A fit that also describes σxx, or at least ρ0 and MR, with uncertainties and a test of uniqueness [C-004].

**Assessment.** Gap. Using the Fig. 9 values in σxx = e Σ nμ/(1 + μ²B²), σxy = eB Σ ±nμ²/(1 + μ²B²), ρxx = σxx/(σxx² + σxy²):

| P (GPa) | ρ0 from fit (Ω m) | ρ0 from Fig. 2, as labelled | model MR at 8 T | measured MR |
|---|---|---|---|---|
| 1 | 1.6×10^-6 | 1.5×10^-7 | 5% | 52% (5 T) |
| 2 | 2.2×10^-6 | 1.8×10^-7 | 3% | 37% |
| 3 | 3.5×10^-6 | 2.4×10^-7 | 2% | 115% |
| 4 | 7.6×10^-4 | 1.9×10^-6 | 18% | 107% |
| 5 | 1.0×10^-4 | 6.4×10^-7 | 39% | 215% |
| 6 | 2.2×10^-6 | 2.3×10^-8 | 1790% | 1340% |

Input values carry reading errors of about ±20% in n and ±10% in μ, which do not close gaps of these sizes. The 2 and 5 GPa parameters agree better with σxy derived from Figs. 2–4 than with Figs. 12b and 12e, which suggests a fault in those panels; this does not remove the ρ0 and MR gaps. What is sound: the fit curves overlie σxy at most pressures, ρxy raw signs are clear, and the raw R(±B) with symmetrisation is shown for 2 GPa (Fig. 11).

**Claims affected.** D-01 to D-10.

**What would close it.** Joint σxx–σxy fits, with more channels where needed, and tables of parameters with uncertainties.

## Topic 4: Pressure generation and calibration

**What the paper does.** Cubic anvil cell, glycerol, Pb manometer at low temperature.

**What standard practice requires.** A stated pressure uncertainty and how pressure was set on each run.

**Assessment.** Largely sound: a low-temperature manometer and a quasi-hydrostatic medium [C-010]. No uncertainty or number of loadings is given, and the comparison with Zhou et al. misstates the medium of their transport runs [C-001].

**Claims affected.** F-04, F-05, F-06.

**What would close it.** Pressure uncertainty and a list of runs.

## Topic 5: DFT set-up and validation

**What the paper does.** PBE+D3 relaxation to 6 GPa, bands and DOS with SOC.

**What standard practice requires.** Fully relativistic data sets for SOC [C-005]; comparison with measured lattice constants [C-002]; the phase present at each pressure [C-001].

**Assessment.** Gap in reporting and validation: the quoted experimental b and c are the calculated values; only scalar-relativistic sets are named; the structure is not changed above the reported C2/m transition. The settings that are given (functional, dispersion term, thresholds, k mesh) are useful.

**Claims affected.** E-01, E-03, E-07.

**What would close it.** Input files, pseudopotential names, and calculations in the high-pressure phase.

## Topic 6: Samples, replication and availability

**What the paper does.** CVT crystals; one flux crystal in App. A; 1–2 GPa data reused from the authors' earlier work, marked with asterisks.

**What standard practice requires.** Numbers of crystals and loadings; data available.

**Assessment.** Gap: neither number is stated, no data or code statement. Reuse is marked.

**Claims affected.** A-07, A-09, B-03.

**What would close it.** A run table and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Text and figures agree | departs | claims B-02, B-05, D-06, E-02 |
| P-3 | Derived numbers recompute | departs | Topic 3 |
| P-4 | Figures and units | departs | Topic 1; B-02, C-02 |
| P-5 | Separate panels distinct | complies | Figs. 3, 4 panels differ |
| P-6 | Null comparison | departs | Topic 2 |
| P-7 | Alternatives tested | departs | D-07, A-07, E-08 |
| P-8 | Independent methods | departs | Topic 2; E-07 |
| P-9 | Conclusions match results | departs | D-06, E-08 |
| P-10 | Values beyond limits | not enough detail to tell | Fig. 9 7 GPa density 5×10^27 m^-3 from a one-band step; D-08 |
| P-11 | Processing described | complies | App. B; fit window stated |
| P-12 | Raw data shown | departs | raw R(±B) only at 2 GPa |
| P-13 | Sample numbers | departs | Topic 6 |
| P-14 | Fit uncertainties | departs | D-01 |
| P-15 | Pressure and Tc criteria | departs | Topic 4; A-07 |
| P-16 | Superconductivity tests | departs | Topic 2 |
| P-17 | Fit describes σxx | departs | Topic 3 |
| P-18 | Fit uniqueness | departs | Topic 3 |
| P-19 | Relativistic pseudopotentials | not enough detail to tell | E-03 |
| P-20 | Structure validation and phase | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
