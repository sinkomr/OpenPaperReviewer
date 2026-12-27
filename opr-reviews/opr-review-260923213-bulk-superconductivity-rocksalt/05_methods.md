# 05 Methods deep-dive

## Topic 1: Synthesis and sample handling

**What the paper does.** Melts La rods under 3000 psi N2 in a laser floating-zone furnace (840 W, ~30 min), quenches, and handles the product in Ar; transport, Cp and χ pieces are cut from melts and briefly exposed to air during loading; Cp exposure is "maximum" (§II.A–B).

**What standard practice requires.** Growth conditions, number of runs, which run each specimen came from, and evidence that measured specimens are equivalent to the characterised ones (T-CRYSTAL-GROWTH items 1, 8; T-REPRODUCIBILITY items 1, 2, 5).

**Assessment.** Sound for the route itself, which is described in enough detail to repeat. Gap: the number of melts, and the mapping of each figure to a melt and specimen, are not given; air exposure differs between measurements and is the paper's own suggested cause of the Cp and PME anomalies.

**Claims affected.** B-02, B-03, B-05, E-01, E-04, E-05, G-03.

**What would close it.** A table of melts and specimens with their measurements and exposure histories.

## Topic 2: Diffraction and stoichiometry

**What the paper does.** Synchrotron XRD (I11) and neutron powder diffraction (POWGEN) with Rietveld fits; N occupancy 0.943(2) from neutrons; ≈1 wt.% hexagonal La in XRD (Fig. 2, Table I).

**What standard practice requires.** Detection limits for absent phases; refinement details and parameter correlations; independent light-element analysis for a stoichiometry claim (T-XRD 2, 6; T-MODEL-FITTING 2; T-COMPOSITION-ANALYSIS 5).

**Assessment.** Sound: two complementary probes, full-pattern fits to high Q, flat residuals, and neutron data that are by construction sensitive to FCC-La admixture (odd reflections nearly extinct for LaN). Gap: no detection limits, no correlation report for the occupancy, χ² inconsistent between Table I and Fig. 2, La occupancy fixed, no chemical N/O analysis, and diffraction was not done on the property-measurement pieces.

**Claims affected.** B-02, B-03, B-05, C-04, G-04.

**What would close it.** Two-phase refinements giving upper limits; occupancy refined with U constrained; gas-fusion N/O analysis.

## Topic 3: Heat capacity

**What the paper does.** PPMS relaxation calorimetry in zero field; Cp/T vs T² with a γe + βT² fit above Tc (Fig. 4b).

**What standard practice requires.** Sample mass, addenda, fit range, field-suppressed normal state, ΔC/γTc and entropy balance (T-SPECIFIC-HEAT 1, 2, 7, 8).

**Assessment.** Gap. The anomaly is real and coincides with the resistive onset, but none of mass, addenda, fit range, ΔC/γTc or entropy balance is given; using the paper's γe the data below Tc stay above the normal-state line and the entropy does not balance (E-01). This is the single largest weakness for the "bulk" claim.

**Claims affected.** E-01, E-02, E-03, E-04, G-03.

**What would close it.** In-field Cp (≥1.5 T) down to 2 K on an air-free sample with an equal-entropy analysis.

## Topic 4: Magnetization

**What the paper does.** VSM ZFC/FC at 10 Oe, volume susceptibility 4πχ (Fig. 4c).

**What standard practice requires.** Sample volume and shape, demagnetisation correction, magnet remanence check, field dependence of shielding (CL-SUPERCONDUCTIVITY 2; T-MAGNETOMETRY 5, 6) [C-011].

**Assessment.** Partly sound: a low measuring field and both ZFC and FC are shown. Gap: no volume, shape or demagnetisation factor (4πχ ≈ −1.15 uncorrected), no remanence check (relevant to the positive FC signal), and the M(H) data mentioned in §II.B are not shown.

**Claims affected.** E-05, E-06, E-07, E-08.

**What would close it.** Dimensions and mass with corrected χ; FC curves after a magnet reset at several fields; M(H) at 2 K.

## Topic 5: Transport and critical field

**What the paper does.** AC resistivity (2.6 mA, 33.5 Hz) from 300 to 2 K and in fields to 0.8 T; Hc2 from zero-resistance onset with a GL fit (Figs. 4a, 5).

**What standard practice requires.** Terminal configuration, geometric factor, noise floor, excitation dependence, Tc criteria; critical field compared across criteria and with a bulk probe (T-TRANSPORT 1, 2, 6; CL-SUPERCONDUCTIVITY 1, 4, 5).

**Assessment.** Sound for the qualitative result: a sharp transition to zero resistance that shifts systematically with field. Gap: contacts and geometry not described; 2.6 mA is a large current for a small sample near Tc and excitation dependence is not shown; the headline Tc criterion is not stated and quoted Tc values differ (5.95, 5.9, 5.71 K).

**Claims affected.** D-01, D-03, D-04.

**What would close it.** Contact geometry, a current-dependence check, and the criterion for each Tc.

## Topic 6: First-principles calculations

**What the paper does.** PBE bands and phonons (finite displacement plus DFPT for Born charges), and one La27N26 SQS (§II.D, Fig. 3).

**What standard practice requires.** Functional justification, convergence of the quantity behind the claim including smearing, a structural model matching the sample, and a calculation that could disagree (T-FIRST-PRINCIPLES-EVIDENCE 1–3, 7).

**Assessment.** Sound: convergence tests in cutoff, k-mesh and supercell are reported, which many papers omit. Gap: smearing not stated; Born charges for a semimetal not justified; no same-cell stoichiometric control; one vacancy configuration and concentration; no functional dependence of an instability that is large for a long-known compound.

**Claims affected.** C-02, C-03, C-04, G-04.

**What would close it.** La27N27 control with identical settings; smearing and functional tests; doped-stoichiometric calculation.

## Topic 7: Exclusion of La-metal superconductivity

**What the paper does.** Argues from neutron diffraction (no FCC La), the Ar-melted control (hexagonal La, 4.9 K, not shown) and Hc2 (§III, §IV).

**What standard practice requires.** Quantified phase limits on the measured specimens, Tc comparison with known superconductors present, and superconducting volume consistent with the phase fraction (CL-SUPERCONDUCTIVITY 6).

**Assessment.** Gap. The Hc2 argument fails: La metal is type-II with Hc2(0) ≈ 0.8 T at Tc ≈ 5.85 K [C-001]. The other two arguments are qualitative. The Cp anomaly, if intrinsic, is too large for a ≤1–2% La fraction, which the paper does not use.

**Claims affected.** F-01, F-02, B-05, G-03.

**What would close it.** Upper limit on La phases from refinement plus a quantitative Cp jump on the same piece; Hc2 of the La control with the same criterion.

## Topic 8: Availability and replication

**What the paper does.** No data or code statement; no supplementary material; several results described but not shown (A-04, E-04, E-08, M(H), FCC-La XRD refinement, trial runs).

**What standard practice requires.** Data for main results available (C-AVAILABILITY 1–2); replicate samples shown (T-REPRODUCIBILITY 1–2).

**Assessment.** Gap.

**Claims affected.** A-04, B-04, B-05, E-04, E-08.

**What would close it.** A data deposit and the unshown data sets in a supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | B-02; Topics 2, 6 |
| P-3 | Uncertainties on headline values | departs | B-02, D-04, E-02 |
| P-4 | Calibration, field at sample | not enough detail to tell | E-05, E-06; Topic 4 |
| P-5 | Control without effect | departs | A-04 (control not shown) |
| P-6 | Protection against expectation | not enough detail to tell | not stated; not needed for these claims |
| P-7 | Alternatives tested by measurement | departs | F-02, B-05; Topic 7 |
| P-8 | Processing steps described | departs | E-02; Topic 3 |
| P-9 | Robustness to processing choices | departs | D-03, D-04, E-02 |
| P-10 | Evidence proportionate, independent lines | complies | D-03 (three probes), G-03 |
| P-11 | Conclusions match results | departs | G-03, B-03 ("phase-pure"), D-02 |
| P-12 | Values beyond limits | departs | E-05 (4πχ < −1 uncorrected) |
| P-13 | One value per quantity | departs | B-02, B-06 (χ²); D-03 (Tc) |
| P-14 | Derived numbers recompute | complies | A-01, E-02, C-03 |
| P-15 | Figures show what text says | departs | E-07 ("Meissner state") |
| P-16 | Number of independent samples | departs | E-04; Topic 1 |
| P-17 | Choice of representative sample | departs | E-04, E-08 |
| P-18 | Zero resistance, four-terminal | not enough detail to tell | D-03 (zero on linear scale; floor and terminals not stated) |
| P-19 | Shielding fraction and FC | departs | E-05, E-06 |
| P-20 | Thermodynamic signature size | departs | E-01 |
| P-21 | Tc criteria and probe agreement | departs | D-03, E-07 |
| P-22 | Field response and Hc2 criterion | complies | D-04 (criterion stated, field shift shown) |
| P-23 | Which phase superconducts | departs | F-02, B-05; Topic 7 |
| P-24 | Cp mass and addenda | departs | E-01; Topic 3 |
| P-25 | Lattice background and fit range | departs | E-02 |
| P-26 | Entropy balance, ΔC/γTc | departs | E-01, E-03 |
| P-27 | χ normalisation and demagnetisation | departs | E-05 |
| P-28 | Transport contacts and excitation | not enough detail to tell | D-01; Topic 5 |
| P-29 | Growth route reported | complies | A-02 |
| P-30 | Composition measured on samples | departs | B-02 |
| P-31 | Sample used for each measurement | departs | B-03; Topic 1 |
| P-32 | Homogeneity within melt | departs | A-03 |
| P-33 | Ageing and air exposure | not enough detail to tell | A-05, E-08 |
| P-34 | XRD peaks assigned, purity limits | departs | B-03 (assignment complies; limits absent) |
| P-35 | Refinement quality beyond indices | complies | B-01 (full fits and residuals shown) |
| P-36 | Neutron absorption and composition | not enough detail to tell | B-02 (mass given; absorption correction not stated) |
| P-37 | DFT functional and convergence | departs | C-02 (smearing not stated; otherwise converged) |
| P-38 | DFT model matches sample; control | departs | C-04 |
| P-39 | DFT bands vs experiment | departs | D-02 |
| P-40 | Refinement parameter correlations | departs | B-02 |
| P-41 | Hc2 model and uncertainty | departs | D-04 |
| P-42 | Neutron sensitivity to N and FCC La (ad hoc) | not enough detail to tell | B-01, B-05; benchmark unverified [C-013] |
| P-43 | Non-analytic correction in semimetal (ad hoc) | departs | C-02 |

## Effect on verdicts

No verdict changed.
