# Phase 5: Methods deep-dive

## Topic 1: Network theory and finite-size analysis

**What the paper does.** Defines the infinite-network response by a Brillouin-zone integral (Eq. 1, Suppl. A), gives closed forms for finite periodic ladders by lattice sums with the k = 0 pseudo-inverse (Eqs. S11-S14), tabulates the error for the Fig. 3a pattern (Table S1), and generalises to R0/√(b(b+2a)) (Eq. S15).

**What standard practice requires.** Lattice Green's function methods for infinite resistor networks are established (C-002, C-004); closed forms should be checkable against direct network solution.

**Assessment.** Sound. Every formula checked in this run (Eqs. S11, S12, S14, S15, Table S1) agrees with direct nodal analysis or continued-fraction truncation to machine precision; the claim that the finite networks are rational is correct. The definition of L for the Fig. 3a pattern and the derivation of Eq. S14 are only sketched.

**Claims affected.** B-01 to B-09, A-02, A-03.

**What would close it.** A short derivation of Eq. S14 and the mapping of L to the number of sections.

## Topic 2: Device realization and measurement configuration

**What the paper does.** Fabricates an L = 4 pattern of ohmic contacts joined by 2DEG bars (Fig. 3a legend, Fig. 4 insets) and measures its resistance; a six-terminal Hall bar from the same wafer is the control.

**What standard practice requires.** Quantum Hall networks used in metrology specify the terminal configuration and use connections that reject contact and wiring resistance (C-001).

**Assessment.** Gap. There is no Methods section. The wafer structure, density, mobility, fabrication, contact preparation, which pair of contacts is measured, whether the measurement is two- or four-terminal, excitation and frequency are not stated. The Fig. 3a design needs elements R0 and 2R0 (continued fraction), while Fig. 2 uses 3R0; the mapping is not described.

**Claims affected.** C-01, C-02, D-01, D-02, F-01.

**What would close it.** A labelled device layout, the measured contact pair and configuration, and a circuit-model value for the actual layout.

## Topic 3: Calibration and uncertainty

**What the paper does.** Quotes 1.735 ± 0.001 h/e² at ν = 1; no uncertainty on any plotted value; no calibration reference; no source for the ±0.001.

**What standard practice requires.** An uncertainty budget with components (the C-UNCERTAINTY card).

**Assessment.** Gap. The quoted uncertainty is unsubstantiated, the ν = 1 value and the ν = 2 plateau of Fig. 4a (2R = 1.740 ± 0.003, read) differ by 0.005, and the offset from √3 (+0.0029) is 2.9 times the quoted uncertainty.

**Claims affected.** D-01, D-04, E-03, C-04.

**What would close it.** An uncertainty budget and repeat measurements.

## Topic 4: Control measurement

**What the paper does.** Hall-bar control at 300 mK; R_H points for ν = 1 to 4 shown against 1/ν in Fig. 4b; text says plateaus "as shown in Fig. 4b".

**What standard practice requires.** Control values with uncertainty in the same configuration as the measurement under test.

**Assessment.** Gap and partial soundness. The control points lie on the expected line to plot resolution (about 0.4 %), which supports a working measurement chain at that level; no field sweep or numerical values are given, so the 0.06 % claim is not covered.

**Claims affected.** C-03, C-04, D-01.

**What would close it.** Control R_xy and R_xx traces with values.

## Topic 5: Contact resistance and filling-factor dependence

**What the paper does.** Attributes the positive offset to ohmic contact resistance (p. 7, p. 9); no measurement.

**What standard practice requires.** Contact resistance measured or rejected by connection (C-001).

**Assessment.** Gap. Offsets in ohms: about +76 (stated value), +108 (Fig. 4a), +275 and +418 Ω (Fig. 4b) at ν = 1 to 4 (±about 100 Ω for the figure readings); ν = 1, 2 fit one series resistance of about 100 Ω, but ν = 3, 4 are three to five times larger, and the FQH offsets (6 to 10 %) are larger still. A fixed series resistance would not give this pattern, though contact resistance can depend on field.

**Claims affected.** D-02, D-04, E-03, E-07.

**What would close it.** Separate contact-resistance measurements or four-terminal data.

## Topic 6: Replication, statistics and presentation of data

**What the paper does.** One network device and one control; no repeated cooldowns; temperature series only at ν = 2; no error bars; individual points in Fig. 4b.

**What standard practice requires.** Number of independent units and repeat measurements (checklist cards C-STATISTICS).

**Assessment.** Gap for a result at the 10⁻³ level, mitigated by the three-temperature overlay of Fig. 4a (which shows reproducibility of the plateau level, not independence of the device).

**Claims affected.** D-01, E-01, E-03.

**What would close it.** Repeat cooldowns or a second device.

## Topic 7: Consistency of text and figures

**What the paper does.** Text: network slope "smaller by a factor of √3" (Fig. 4b shows larger); plateaus "shown in Fig. 4b" (no field sweep); the ν = 1 value in the abstract has no trace; the figure axis in Fig. 4a is 2R at ν = 2.

**Assessment.** Gap (minor). No contradiction affects conclusions; several statements do not match the figure they cite.

**Claims affected.** C-03, E-02, D-01.

**What would close it.** Correcting the text and adding the ν = 1 trace.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Supplementary Material is in the PDF (Sections A to C, Table S1, Fig. S1). No data or code statement.

**Assessment.** Gap for data and code; the numerical checks here needed only the equations printed, so the analysis part is reproducible, but the measurement data cannot be reanalysed.

**Claims affected.** D-01, E-02, E-03.

**What would close it.** Deposit the raw traces for Fig. 4 and Fig. S1.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | complies | Topic 1 (theory); Topic 8 |
| P-3 | Uncertainty stated | departs | D-01; Topic 3 |
| P-4 | Uncertainty carried through | departs | D-02; Topic 3 |
| P-5 | Calibration described | departs | C-04; Topic 3 |
| P-6 | Control shown | departs | C-03, C-04; Topic 4 |
| P-7 | Protection against expectation | not applicable | not relevant to this measurement; Topic 6 |
| P-8 | Alternatives tested | departs | D-02, E-07; Topic 5 |
| P-9 | Processing steps described | not enough detail to tell | Topic 2 |
| P-10 | Unprocessed data available | departs | D-01; Topic 8 |
| P-11 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-12 | Evidence matched to tier-3 claim | departs | F-01, F-02 |
| P-13 | Independent lines of evidence | departs | E-03, F-01 |
| P-14 | Conclusions matched to results | departs | F-02, F-04, B-08 |
| P-15 | Values beyond established limits | complies | D-04 (no limit exceeded; the √3 offset is small) |
| P-16 | Same samples and values everywhere | departs | C-01, D-01; Topic 7 |
| P-17 | Numbers recomputable | complies | Group B; D-03 |
| P-18 | Figures show what text says | departs | C-03, E-02; Topic 7 |
| P-19 | Separate panels show different data | complies | E-01 (three curves differ in plateau edge and noise) |
| P-20 | Number of independent samples | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | D-04, E-03 |
| P-22 | Analysis choices disclosed | not enough detail to tell | Topic 6 |
| P-23 | Scatter fits measurement | not enough detail to tell | E-01, E-02 |
| P-24 | Terminal configuration and contact resistance | departs | D-02; Topic 2, 5 |
| P-25 | Bars act as the assumed resistors; pattern realises the design | not enough detail to tell | C-01; A-04 |
| P-26 | Control accuracy at ±0.001 shown | departs | C-04; Topic 4 |
| P-27 | Irrationality tested against resolution | departs | F-01, F-02; B-09 |

## Effect on verdicts

No verdict changed.
