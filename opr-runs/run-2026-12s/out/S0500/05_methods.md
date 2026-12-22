# Methods deep-dive

## Topic 1: Devices and structural characterization

**What the paper does.** GIXRD and STEM/EDS on matched stacks; transistors of several lengths and Hall bars from one process (Figs. 1, 2).
**What standard practice requires.** Composition, thickness and device statistics.
**Assessment.** Sound for the crystalline/amorphous distinction and length series; gap: IZO composition, thickness mismatch (3 vs 8 nm), no device counts.
**Claims affected.** A-01, A-04, D-02, D-05.
**What would close it.** Thickness-matched films, composition, number of devices.

## Topic 2: Gated Hall measurement

**What the paper does.** Lock-in Hall bars, 14 T, 2-300 K, with an explicit turn-on cut-off (Figs. 3, S1, S2).
**What standard practice requires.** Voltage-probe geometry, field reversal, cut-off stated per temperature.
**Assessment.** Largely sound: probes separate from current leads and both field polarities are measured. Gaps: dimensioned layout; cut-off above 2 K; two-carrier parameters.
**Claims affected.** B-02, B-03, B-09, B-10.
**What would close it.** VXY(B) fits and the fitted parameters.

## Topic 3: Magnetoresistance measurement

**What the paper does.** Two-terminal source-measure sweeps at 2 K, many gate voltages (Figs. 4, S4). The raw curves are shown, which made the comparison in C-07 possible.
**What standard practice requires.** VDS and ohmic check, leakage, sweep direction, symmetrization, temperature dependence; R(T) to identify VRH [C-002].
**Assessment.** Gap: none of these is given.
**Claims affected.** C-01, C-03, C-04, C-05.
**What would close it.** I-V linearity, R(T, VGS), MR at several temperatures.

## Topic 4: Model fitting and DOS extraction

**What the paper does.** Fits a, DOS, V0 per curve with eqs. 2-6, then maps VGS to energy with eq. S6 (Fig. 5).
**What standard practice requires.** Correct dimensional forms (2D quadratic MR scales as T0/T [C-002]), validity checks (rc much larger than a; weak field), uncertainties, code.
**Assessment.** Gap: fitted points differ from raw data (In2O3) or carry gate-voltage labels that do not match it (IZO), eq. 3 and eq. 6 are wrong or inconsistent as printed, parameters give MR far from data, energy axis fails charge balance for IZO.
**Claims affected.** C-06 to C-16.
**What would close it.** Refit of the raw data with corrected expressions, released data and code.

## Topic 5: Consistency between techniques

**What the paper does.** Compares Hall two-carrier and MR DOS; uses 300 K VTR.
**What standard practice requires.** Agreement in scale and shape between methods.
**Assessment.** Gap: the IZO DOS shapes of Fig. S3 and Fig. 5d differ; integrals are similar (about 9e12 cm-2); SS (Fig. 2c,d) shows no large excess of traps in IZO; 300 K muFE exceeds muHall for In2O3.
**Claims affected.** A-02, C-09, C-16, D-02.
**What would close it.** An independent DOS method such as C-V.

## Topic 6: Availability and supplementary material

**What the paper does.** SI with setup, fits and S6 is included; no data or code statement.
**What standard practice requires.** Data and analysis available.
**Assessment.** Gap.
**Claims affected.** C-08.
**What would close it.** Deposit MR data and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 6 |
| P-2 | Analysis reimplementable | departs | C-06, Topic 4 |
| P-3 | Same values everywhere | departs | C-07, C-10 |
| P-4 | Numbers recompute | departs | C-08, C-10, C-11 |
| P-5 | Figures match text | departs | C-01, B-03 |
| P-6 | Panels agree as they should | departs | C-07 |
| P-7 | Control shown | departs | C-02, D-05 |
| P-8 | Alternatives tested | departs | C-03, C-04, D-02 |
| P-9 | Independent evidence | departs | C-09 |
| P-10 | Conclusions match results | departs | D-04, C-04 |
| P-11 | Values within limits | departs | C-08, C-14 |
| P-12 | Processing described | not enough detail to tell | Topic 3 |
| P-13 | Raw data shown | complies | Fig. 4; C-07 |
| P-14 | Fit robustness | departs | C-08 |
| P-15 | Device numbers | departs | Topic 1 |
| P-16 | Scatter versus noise | not enough detail to tell | Fig. 4 curves are smooth; no repeats |
| P-17 | Uncertainties | departs | A-02, C-08 |
| P-18 | Calibration | not enough detail to tell | Topic 3 |
| P-19 | Temperature law for VRH | departs | C-03 |
| P-20 | Dimensionality and weak field | departs | C-06, C-08 |
| P-21 | Contact-free ohmic MR | departs | C-05 |
| P-22 | Charge balance | departs | C-11 |

## Effect on verdicts

No verdict changed.
