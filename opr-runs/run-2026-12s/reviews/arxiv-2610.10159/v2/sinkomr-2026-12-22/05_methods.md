# Methods deep-dive

## Topic 1: Anti-Stokes/Stokes intensity calibration

**What the paper does.** White-light response correction of both regions, overlap scaling between integration times, C = 1 (S2.1, p. 9). Si mode as reference (Fig. 3a).
**What standard practice requires.** A calibrated prefactor, ideally measured on graphene at low power, and interference factors at both scattered wavelengths [C-003].
**Assessment.** Sound in part. The Si temperature near 300 K is a good internal check of the chain. No low-power graphene point, calibration curve or interference correction is given. A two-interface estimate by the reviewer (medium of index 1.37, 90 nm SiO2, Si) puts F(575.8 nm)/F(703.8 nm) near 1.17 (1.23 in air): about 25 K at 590 K, too small to remove the excess.
**Claims affected.** A-03, C-01, C-04, C-05.
**What would close it.** A power series to well below 1.5 mW at one gate voltage, with the correction curve.

## Topic 2: Fitting and uncertainties

**What the paper does.** BWF fits with Poisson weights (S3.1); error bars in Figs 2b and S3. No error bars in Figs 3a, 3b, 4, S6, S7.
**What standard practice requires.** Uncertainties carried into the ratio and slopes.
**Assessment.** Gap. Anti-Stokes area errors in Fig. 2b (about 30-90%) are large beside the scatter, and are not carried into the ratio.
**Claims affected.** D-01, D-02, D-04, E-01.
**What would close it.** Error bars on the ratio and a statement of how they were propagated.

## Topic 3: Power-dependence analysis

**What the paper does.** Four powers, lines forced through 0.0011 at zero power (p. 10-11).
**What standard practice requires.** Test the constraint, or show data near it.
**Assessment.** Gap. Free-intercept refits of the read points change the +0.3 V slope from 15.5 to 8 +/- 8 W^-1, though every free intercept agrees with the thermal value within about 1.3 standard errors and the maximum stays at 0 V. The constant 0.0011 does not follow from Eq. 2 as written (0.00093).
**Claims affected.** D-01 to D-04.
**What would close it.** Low-power data and both fits reported.

## Topic 4: Fermi-level scale

**What the paper does.** Eq. 1 for E_F; a 2D-G decomposition for density and strain (p. 6-7, S3.2).
**What standard practice requires.** Use of the linear shift only away from neutrality and hbar w/2 [C-002], and agreement between calibrations.
**Assessment.** Gap. The two disagree (A-01). Fig. S2 shows positions that do not follow one isostrain line, although its caption says they do. The top axis of Fig. 2b gives E_F > 0 at V_G < 0, which conflicts with the definition V_G = -(V - V_Dirac) if positive V dopes holes. Voltage-based trends do not depend on this.
**Claims affected.** A-01, A-04, E-01, E-02.
**What would close it.** A capacitance-based cross-check and the sign convention.

## Topic 5: Platforms, replication and availability

**What the paper does.** Electrolyte (four ratio datasets), one back-gate comparison plus pooled ratios, one AuCl3 pair. Data link is a placeholder (p. 18). No code.
**What standard practice requires.** Device counts, all platforms in the pooled plot, a working repository.
**Assessment.** Electrolyte replication is good. The other two platforms are thin, device numbers are not stated, and the data are not yet available. In Fig. 2b the in-panel titles "Stokes" and "anti-Stokes" are swapped relative to the axes and caption.
**Claims affected.** B-03, B-04.
**What would close it.** Per-device table, corrected labels, a live data link.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 5 |
| P-2 | Code or analysis detail | not enough detail to tell | Topic 5 |
| P-3 | Uncertainty stated | departs | Topic 2 |
| P-4 | Uncertainty propagated | departs | Topic 2 |
| P-5 | Calibration described | complies | Topic 1 |
| P-6 | Control without the effect | complies | claim C-02 |
| P-7 | Ordering and selection | not enough detail to tell | claims B-02, D-01 |
| P-8 | Alternatives measured | departs | claims F-02, G-01 |
| P-9 | Processing described | complies | Topic 2 |
| P-10 | Unprocessed data shown | departs | only selected spectra shown; Topic 5 |
| P-11 | Robust to processing | departs | Topic 3 |
| P-12 | Evidence for tier-3 claims | departs | claims F-02, G-01 |
| P-13 | Independent lines | departs | claims B-03, B-04 |
| P-14 | Conclusions match results | departs | claims G-03, G-05 |
| P-15 | Values beyond limits | complies | claim C-04 |
| P-16 | Consistency of samples and values | departs | claims A-01, B-04 |
| P-17 | Numbers recomputable | departs | claims C-05, D-03 |
| P-18 | Figures show what text says | departs | Topic 5, claim B-04 |
| P-19 | Separate data | complies | Fig. S7d is stated by its caption conditions to be the 1.5 mW set; it repeats Fig. 4, which the p. 11 text calls "other" samples |
| P-20 | Sample numbers | departs | Topic 5 |
| P-21 | Effect sizes with uncertainty | departs | Topic 2 |
| P-22 | Analysis choices disclosed | complies | intercept constraint is stated; Topic 3 |
| P-23 | Scatter fits errors | departs | claims B-01, D-01 |
| P-24 | Prefactor calibrated | departs | Topic 1 |
| P-25 | Interference factors | departs | Topic 1 |
| P-26 | Heating separated | departs | claim D-05, Topic 3 |
| P-27 | Range of E_F relation | departs | Topic 4 |
| P-28 | Calibrations agree | departs | claim A-01 |

## Effect on verdicts

No verdict changed.
