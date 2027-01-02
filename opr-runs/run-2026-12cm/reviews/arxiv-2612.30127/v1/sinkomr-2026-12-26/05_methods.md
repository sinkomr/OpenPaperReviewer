# Phase 5: Methods deep-dive

## Topic 1: Twist-angle determination

**What the paper does.** Absorption at 7.5° and above; TA resonance below, read from a Γres curve adjusted to alignment angles (p. 2, SI S3); hexagon-edge alignment at ±0.2° (Fig. 3).

**What standard practice requires.** An angle from transport or diffraction, independent of the model under test; Li et al. use transport-determined angles [C-001].

**Assessment.** Gap. The alignment method is a real independent estimate with a stated uncertainty. The spectral angles depend on the adjusted curve, and dark-field TEM is mentioned but not shown.

**Claims affected.** A-02, A-03, A-04, A-05.

**What would close it.** Electron diffraction on the measured SiNx regions.

## Topic 2: Kinetics, time resolution and fitting

**What the paper does.** Least-squares deconvolution with one to three exponentials; Table S1 gives pulse widths, times and weights.

**What standard practice requires.** A measured response function, times compared with it, uncertainties for all fitted values and the same model across compared traces.

**Assessment.** Gap. Publishing the fit table is a strength and allows checking. The checks show that the fast times (0.08-0.19 ps) are below, near or only just above the 0.16-0.18 ps width, most entries lack uncertainties, and the text disagrees with the table on monolayer decay, TBG biexponentiality and the τsc trend. The fit formula S7 has three terms while each row uses at most two.

**Claims affected.** C-01, C-03 to C-07, C-10, D-06.

**What would close it.** Response measurement, fit residuals and covariance, a corrected table or text.

## Topic 3: Excitation conditions and normalization

**What the paper does.** Pump at 1.4, 1.25 or 1.6 eV; maps are normalized to local monolayer (p. 3).

**What standard practice requires.** Fluence, spot size, absorbed carrier density and a fluence series; Mehew et al. report power dependence [C-002].

**Assessment.** Gap. No pump or probe fluence is given anywhere, so carrier temperature cannot be estimated and optical-phonon and supercollision arguments cannot be tested. Normalizing to the neighbouring monolayer in the same scan is a sound internal reference. The probe range stated (0.30-0.55 eV) does not cover the data shown at 0.69 eV (Fig. 2a) or 0.8-1.6 eV (Fig. 1b); Fig. 1c labels the OPO 0.30-1.18 eV.

**Claims affected.** B-01, C-01, C-02, C-08.

**What would close it.** Fluence values, a fluence series and a complete description of the probe sources.

## Topic 4: Band-structure and optical modelling

**What the paper does.** Continuum model and Kubo conductivity (SI S5, S6).

**What standard practice requires.** Stated parameters, one band structure used throughout, and comparison with measured gaps [C-001].

**Assessment.** Gap. vF and interlayer couplings are not given; gaps differ between panels (35-90 meV); the Kubo spectrum (Fig. S4) agrees with the 1.5° peaks, which is a point in favour, but the separate polynomial curve gives 0.25 eV there.

**Claims affected.** A-02, A-03, A-07, A-09, C-09.

**What would close it.** Parameters and code.

## Topic 5: Gating

**What the paper does.** Cobalt probe back-gating on 90 nm SiO2; monolayer and bilayer regions measured alongside (Fig. 5).

**What standard practice requires.** Charge-neutrality voltage, leakage, hysteresis and the number of devices; fields within the dielectric's range.

**Assessment.** Mixed. Same-device MLG and BLG traces at 298 K are a good control, and the fill factor at 21 V is consistent with the capacitor estimate (claim D-04). The 1.6 K field axis (±9 MV/cm) exceeds what SI Fig. S3's -43 to 46 V would give (about 5 MV/cm), and its factor labels do not match ratios.

**Claims affected.** D-01, D-03, D-07.

**What would close it.** Raw voltage sweeps in both directions, leakage current and the field conversion.

## Topic 6: Sampling and replication

**What the paper does.** Shows one region per condition in most panels; large areas of tens of µm are imaged.

**What standard practice requires.** Number of regions and devices per angle, and their spread.

**Assessment.** Gap. Imaging shows that the response is localized to the twisted areas, which is well documented by the maps, but no result states n.

**Claims affected.** B-01, B-03, D-01, E-04.

**What would close it.** A table of regions and devices with the spread of each quantity.

## Topic 7: Availability and internal consistency

**What the paper does.** Data on request; no code statement; SI attached as an ancillary file.

**What standard practice requires.** Deposited data and code; text matching figures and tables.

**Assessment.** Gap. Movies M1-M3 are not among the ancillary files; "Fig. S5" does not exist (the content is in Fig. S3); sample angles and resonance energies change between figures.

**Claims affected.** A-04, A-07.

**What would close it.** Deposit data, code and movies; one sample table.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | Topics 2, 6; B-01 |
| P-3 | Calibration described | departs | Topics 3, 5 |
| P-4 | Controls where effect absent | not enough detail to tell | C-01, E-04 |
| P-5 | Alternatives tested by measurement | departs | C-02, C-09 |
| P-6 | Processing described and robust | not enough detail to tell | Topics 2, 3 |
| P-7 | Mechanism evidence excludes alternatives | departs | C-02 |
| P-8 | Conclusions match results | departs | A-05, D-07 |
| P-9 | Same samples and values | departs | A-04, C-04 to C-06 |
| P-10 | Derived numbers recomputable | departs | A-01, D-03, D-07 |
| P-11 | Figures show what text says | departs | B-03, A-06 |
| P-12 | Separate panels show separate data | complies (by eye) | Figs. 3-5 |
| P-13 | Independent regions stated | departs | Topic 6 |
| P-14 | Fluence and carrier temperature | departs | Topic 3 |
| P-15 | Times above measured response | departs | Topic 2 |
| P-16 | Peaks bracketed | departs | A-07 |
| P-17 | Angle independent of model | departs | Topic 1 |
| P-18 | Parameters stated, gap compared | departs | Topic 4 |
| P-19 | Gating diagnostics | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
