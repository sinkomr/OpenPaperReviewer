# Phase 5: methods deep-dive

## Topic 1: resistive determination of Hc2

**What the paper does.** Four-probe ρ(T) on one pellet at 0–14 T; three criteria (90, 50, 10% of ρ(10 K)); GL interpolation and two-band dirty-limit fits (pp. 4, Fig. 2).

**What standard practice requires.** Criteria stated and compared, more than one model, and the measured reduced-temperature range kept in view when T → 0 values are quoted; orbital-only forms do not contain paramagnetic limiting [C-003, C-006].

**Assessment.** Sound in showing three criteria and two models. Gap: no uncertainties; two-band parameters not reported; no term for spin paramagnetism; the slope used in Eq. 13 has no stated origin; one number (26.7 T) carried to abstract and conclusions.

**Refit done in this review (for checking).** Points read from Fig. 2c (300 dpi), field 14, 13, …, 0 T. 90% criterion, T in K: 5.13, 5.43, 5.74, 6.02, 6.27, 6.54, 6.81, 7.06, 7.31, 7.56, 7.79, 8.08, 8.34, 8.65, 8.9. 10% criterion: 4.01, 4.38, 4.73, 5.08, 5.40, 5.70, 6.00, 6.29, 6.59, 6.89, 7.17, 7.46, 7.77, 8.06, 8.4. Least squares in field with Tc fixed at the zero-field point. Single-band WHH (ln t + U(h) = 0, no spin term, slope free): 24.7 T (90%, slope 4.0 T/K, rms 0.16 T), 20.6 T (10%). Two-band Eq. 4 with λ12 = λ21 and λ11, λ22, λ12, η, D1 free (90%, 14 random starts): best rms 0.065 T; fits within 0.03 T rms of it give Hc2(0) = 25.5–26.7 T and η = 0.09–4.6. GL form (Eq. 3): 29.2 T (90%), 23.5 T (10%).

**Spin term (added in Phase 7).** One-band WHH with α = 0.528 × slope, slope free, 90% points: λso = 0, 1.5, 3, 6, 20 give Hc2(0) = 11.1, 19.6, 21.3, 22.6, 23.9 T with rms 1.63, 0.57, 0.41, 0.30, 0.21 T (orbital only: 24.7 T, 0.16 T). The data require strongly suppressed paramagnetic limiting; a residual effect could lower Hc2(0).

**Claims affected.** D-02, D-03, D-04, D-07, E-08, E-09.

**What would close it.** Measurements above 14 T and below 4 K; fit parameters with uncertainties; a WHH fit including α and λso.

## Topic 2: magnetometry and demagnetization

**What the paper does.** ZFC/FC at 10 Oe (Fig. 1c); initial M(H) and N = 0.19 from assuming complete screening at 2 K (p. 5); Hc1 from departure from linearity.

**What standard practice requires.** A demagnetizing factor computed from sample geometry and applied to susceptibility, independent of the moment being interpreted [C-011: "Effective demagnetizing factors that connect the sample magnetic moment with the applied magnetic field are calculated numerically for perfectly diamagnetic samples of various non-ellipsoidal shapes."].

**Assessment.** Gap: correction of Fig. 1c not stated; N not independent; density and departure threshold not stated.

**Claims affected.** B-01, D-08, D-09.

**What would close it.** Pellet dimensions, density, computed N, raw emu/g data for Fig. 1c, and the residuals of the linear fit.

## Topic 3: heat capacity

**What the paper does.** Relaxation method to 0.5 K; lattice from a polynomial fit to 14 T data at 5–13 K (Eq. 7); α-model.

**What standard practice requires.** A normal-state reference free of superconductivity and an entropy-balance check.

**Assessment.** Sound: entropy balance is stated and is consistent with the figure; the authors state the limit of 14 T. Gaps: no uncertainty on γn; fit range begins near the 14 T transition; no addenda or mass information.

**Claims affected.** B-02, B-03, C-01, C-02, E-03.

**What would close it.** Variation of γn with fit range and polynomial order.

## Topic 4: soft point-contact spectroscopy

**What the paper does.** Ag-paste contact, dV/dI, normalization above |V| = 5 mV, single-gap BTK with fixed Z and Γ.

**What standard practice requires.** Contacts in a regime where bias defines energy (radius below the mean free path; parallel nanochannels in soft contacts), and contact resistance reported [C-010: "In the ballistic regime the electron mean free path ℓ is much larger than the contact radius a"].

**Assessment.** Fits are good and the gap agrees with heat capacity. Gap: one set of spectra, number of contacts and resistance not given, regime not discussed.

**Claims affected.** C-03, C-04, C-05.

**What would close it.** Contact resistance and spectra from several contacts.

## Topic 5: sample characterization and consistency between techniques

**What the paper does.** One polycrystalline composition; XRD; compaction anneal at 420 °C under 2 GPa before measurements; comparison with Ref. 11.

**Assessment.** Transition temperatures agree across transport, magnetization, heat capacity and point contacts. Gaps: no composition analysis of this batch; no XRD stated after the 2 GPa anneal although the phase is metastable; refinement statistics absent; resistivity of a pellet used for an intragrain mean free path; numerical disagreements (7.5/7.8 K; 28.3/28.7 T; zero resistance 8.4 K against curves near 8.25 K).

**Claims affected.** A-01, A-03, A-04, D-04, E-06.

**What would close it.** Post-compaction XRD and composition, refinement table.

## Topic 6: calculations and derived electronic quantities

**What the paper does.** One ordered K1.33 cell, PBE with and without SOC; comparison with DOS inferred from γn and McMillan λ.

**Assessment.** Calculation settings are stated. Gap: agreement with experiment is described more strongly than the numbers allow, and the SOC shift is within the uncertainty of the inferred DOS.

**Claims affected.** E-01–E-05, E-07.

**What would close it.** Uncertainty range on the inferred DOS; bands for the other K configurations.

## Topic 7: availability

**What the paper does.** No data or code statement.

**Assessment.** Gap: the Hc2 points, heat capacity and spectra can only be read from figures.

**Claims affected.** none (verdicts unchanged).

**What would close it.** Deposit the source data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | D-07, D-08, E-06 |
| P-3 | Uncertainties stated | departs | Topics 1–3 |
| P-4 | Calibration described | not enough detail to tell | Topics 2, 3 |
| P-5 | Null comparison | complies | spectra flat at 9 K; 14 T heat capacity |
| P-6 | Alternatives tested | departs | C-06 |
| P-7 | Processing described | complies | Topics 3, 4 |
| P-8 | Robust to processing | departs | D-03 (dependence shown, not carried to abstract) |
| P-9 | Conclusions match results | departs | D-03, E-04 |
| P-10 | Independent lines of evidence | complies | B-02, C-05 |
| P-11 | Limits exceeded and discussed | complies | D-02 (Pauli discussed); B-01 |
| P-12 | Values consistent | departs | A-03, A-04, D-04 |
| P-13 | Separate panels, separate data | complies | Fig. 2b,c same points, stated by models |
| P-14 | Sample and contact numbers | departs | C-03 |
| P-15 | Scatter plausible | complies | Figs. 1–3 show ordinary scatter in resistivity, heat capacity and spectra |
| P-16 | Extrapolation robustness | departs | D-03 |
| P-17 | Gap-based Pauli comparison | departs | D-02, E-09 |
| P-18 | Demagnetization independent | departs | B-01 |
| P-19 | Contact regime | departs | C-03 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed E-05 and E-09 (see 07_verification.md).
