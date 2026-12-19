# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and phase identification

**What the paper does.** Sol-gel precursor, then a six-anvil run at 5 GPa, 1600 °C for 10 h with a slow cool, giving crystals "0.2 mm × 0.2 mm × 0.06 mm" (p. 14). Topotactic reduction of about 50 mg of product with 50 mg LiAlH4 in a sealed quartz tube, 310/320/330 °C for 40 h (p. 14). Phase identification by single-crystal XRD (Extended Data Table 1), powder XRD with Rietveld refinement of "material ground from the entire reaction product" (Fig. 1f, g), HAADF/iDPC-STEM (Fig. 1b–e) and EDS (Extended Data Fig. 4) (p. 15).

**What standard practice requires.** A claim that one named phase superconducts needs that phase identified in the sample that was measured, with the other phases quantified. A closely related study of a different layered nickelate states that intergrowth defects approximating infinite-layer phases were seen in TEM and might host the superconductivity instead of the matrix [C-008]. Another group, working on n = 4 crystals, measured magnetization on single crystals checked by single-crystal XRD, and subtracted the signal of ferromagnetic Ni from over-reduced crystals measured under identical conditions [C-010].

**Assessment.** Gap and sound parts. Sound: the structural identification of the as-grown phase and of the majority phase of the reduced product is convincing from Fig. 1, subject to the tables not supplied (A-02, A-04, A-05). Gap: the reduced powder is a mixture; its phase fractions are not in the main text (A-06); the pellet and the crystals used for measurement are not shown to have the characterized composition; the single-crystal XRD and STEM of reduced crystals do not say which crystals they were; no Ni-metal or other secondary phase is quantified; the product is manually picked from a cracked mixture (p. 14).

**Claims affected.** A-03, A-06, A-09, C-02, F-01.

**What would close it.** Rietveld fractions with uncertainties for each reduction batch; structure and composition on the same crystal that is measured; a test for Ni metal.

## Topic 2: Oxygen and hydrogen content (TGA)

**What the paper does.** Reduction of 50–80 mg of powder in H2 from LiAlH4 at 850 °C in a gold crucible, oxygen from the mass loss (p. 15–16): 15.9, 13.1, 12.7, 12.2 for as-grown, 310, 320, 330 °C. No uncertainty, no replicates.

**What standard practice requires.** An oxygen content with an uncertainty from replicates (card C-UNCERTAINTY). In reduced nickelates, hydrogen is an active ingredient and is invisible to most probes: in infinite-layer films H sits in the apical site at x ≈ 0.2–0.5 [C-007]; a review of strain engineering lists hydrogen intercalation and nickel grains as proposed causes of non-superconductivity in reduced nickelates [C-003].

**Assessment.** Gap. The as-grown check (15.9 for 16) is good. The mass resolution implied by ±0.1 oxygen is ±0.12% (calculation). Hydrogen uptake would bias the oxygen number and is never mentioned although the reductant is a hydride. The average over a heterogeneous powder cannot give the composition of the superconducting phase. On the paper's own numbers the superconducting-bearing powders have an average Ni valence of +1.48 (320 °C) and +1.64 (310 °C) (calculation), not +1.2.

**Claims affected.** C-01, C-02, C-04, B-11, B-12, F-01.

**What would close it.** Replicate TGA with a blank, a hydrogen determination (for example by thermal desorption or SIMS) and oxygen content on single crystals.

## Topic 3: Resistivity and upper critical field

**What the paper does.** Four-probe AC in a PPMS, silver-paste contacts on faceted surfaces; H∥c up to 9 T; Hc2 from onset temperatures with Hc2(0)(1−t²)/(1+t²) (p. 16). Five crystals (S1–S5), one per condition except two at 320 °C.

**What standard practice requires.** Zero resistance with a stated resolution; a Tc criterion stated, and Hc2 extrapolation over a range that is not much smaller than the quoted value, compared with the standard dirty-limit and Pauli estimates (WHH, [C-020] not opened; recalled).

**Assessment.** Mostly sound for what it shows; gap for Hc2 and for resistivity magnitude. Sound: the raw ρ(T) curves are shown over a wide range for each sample, with the 94 K hysteresis (Fig. 2b) and the field dependence (Fig. 2c, f); the three Tc's agree. Gap: only S3 reaches zero resistance, the floor is not stated; S2 and S5 keep 9% and 3% of the onset resistivity; S3's ρ is ≈ 100 times that of the parent (Fig. 2a), which the paper ties to cracks, so absolute values are not intrinsic; Hc2(0) of 34–41 T extrapolates data to 9 T and exceeds the weak-coupling Pauli limit estimate of about 33 T (calculation) without comment, while the dirty-limit expression gives about 25–28 T.

**Claims affected.** B-05, B-06, B-08, B-09.

**What would close it.** Resistivity of several samples at 320 °C with a stated noise floor; Tc(H) from midpoint and from specific heat; high-field data.

## Topic 4: DC magnetization

**What the paper does.** MPMS5; ZFC and FC at 100 Oe on seven crystals (0.287 mg); M(H) at 2 K to ±0.5 T; shielding 26%, Hc1 950 Oe, Jc 2000 A cm⁻² from a Bean sphere formula with R from the total mass (p. 6, 17).

**What standard practice requires.** Demagnetization correction and orientation for platelet samples [C-006]; FC and ZFC both reported; Hc1 from deviation from the Meissner line; Jc from the Bean formula for the geometry, with units [C-019 not opened].

**Assessment.** Gap with sound parts. Sound: the raw ZFC/FC and the M(H) loop are shown with the sign and shape of a pinned superconductor and with amplitudes mutually consistent (the 100 Oe shielding matches the foot of the virgin curve, calculation). Gap: the shielding fraction has no stated volume basis or demagnetization (22–30% by my range); FC is not discussed (it stays positive, the drop being about 5% of the ZFC change); Hc1 is read at the minimum of the virgin curve; Jc cannot be checked from the formula as printed and I could not open the comparison value.

**Claims affected.** D-02, D-05, D-06, D-07, D-11.

**What would close it.** Field in the plate plane with the sample volume stated; low-field virgin curves; the units and dimensions used in Jc.

## Topic 5: Torque magnetometry

**What the paper does.** Piezoresistive cantilever, tilt 45°, τ(T) at 0.5 T and isothermal τ(H); M⊥ = τ/μ0H; one crystal (S3) (p. 16–17, Fig. 3c, d).

**What standard practice requires.** A calibrated torque gives a magnetic moment and so a volume fraction; the relation M⊥ = τ/μ0H holds for M ≪ H, and the sign convention should be tested. The source for the method is a thesis [40] that I could not open.

**Assessment.** Sound for what it shows; gap in its use. Sound: a single crystal that also has zero resistance (S3) shows a superconducting-type transition and loops that shrink to ≈ 0.2% of their 5 K size by 25 K. Gap: the unit is arbitrary, so the claim of verifying bulk superconductivity is out of reach for this probe; at 2 K M is not small against 0.5 T, so M⊥ is not exact there; a small loop persists at 25 K; Extended Data Figs. 5–7 are not available.

**Claims affected.** D-08, D-09, D-10, D-12.

**What would close it.** Calibration to emu with the same crystal measured in the MPMS; Extended Data Figs. 5–7.

## Topic 6: Specific heat

**What the paper does.** 13 mg pellet, relaxation method, 0, 7, 14 T; γnT + βT³ fitted to 14 T data between 14 and 20 K; Ce by subtraction; α-model with a constant; entropy balance (p. 17–18, Fig. 4).

**What standard practice requires.** The lattice baseline needs to be shown robust, since in 14–20 K the lattice term is 70–85% of Cp; the superconducting fraction needs an independent measurement on the same sample; fit parameters need uncertainties. A later independent paper used a Debye plus two Einstein baseline constrained by entropy conservation and the data below 4 K, and found a single-gap α-model did not reproduce the shape of its anomaly [C-010].

**Assessment.** Sound parts and gaps. Sound: raw Cp(T) at three fields is shown (Fig. 4a, b); the bump is visible in the raw data; the entropy balance is a real test of the baseline at about 10% and is passed; θD ≈ 329 K from β is reasonable (calculation); the fraction from γ0/γn agrees with the shielding fraction and with the field-induced rise of Cp/T at 2 K (E-03). Gap: γn and β come from a narrow window with a formal error of 1%; the fraction carries about ±6% statistical and ±10% from the baseline (calculation); the pellet's reduction temperature and relation to the other samples are not stated; α and the fraction are degenerate; the shift per curve in Fig. 4a is ambiguous.

**Claims affected.** E-03, E-05, E-06, E-07, E-08.

**What would close it.** Fits for several windows and with additional lattice terms; magnetization of the same pellet; fit parameters with uncertainties.

## Topic 7: Consistency between techniques and samples

**What the paper does.** Quotes Tc ≈ 18 K from resistivity, magnetization, torque and specific heat; fractions ≈ 25–26% from shielding and Cp.

**What standard practice requires.** Probes on the same sample, or demonstrated sample equivalence.

**Assessment.** Sound on the number, gap on provenance. Tc agrees within ≈ 1 K (E-10). The 25–26% agreement between crystals and pellet is a good sign; it rests on crystals and a pellet of unstated common origin. Only S3 has two probes. The 310 °C sample (average O 13.1, with a density wave) has the same Tc as the 320 °C samples (average O 12.7), which fits a superconducting component of fixed composition (inference). A residual torque loop at 25 K and "vanishes" versus "significantly suppressed" (Fig. 3d, caption, text) are small inconsistencies.

**Claims affected.** E-10, D-10, F-01.

**What would close it.** Magnetization and specific heat on the same pellet; transport and magnetization on the same crystal.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** Crystallographic data to the CCDC; no data or code statement; Extended Data Tables 1–3 and Figs. 1–7 are cited and were not provided (the arXiv record has no ancillary files).

**What standard practice requires.** A data-availability statement and the supporting figures with the paper (card C-AVAILABILITY).

**Assessment.** Gap. The missing items include the phase fractions (A-06, C-02), the torque isotherms (D-08, D-12) and the EDS (A-09). The values in the figures are enough to check the main chain from transport to specific heat.

**Claims affected.** A-01, A-02, A-04, A-05, A-06, A-09, C-02, D-08, D-12.

**What would close it.** The Extended Data and deposition of the raw data of Figs. 2–4.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 4, 6; D-06 |
| P-3 | Uncertainty on each quantity | departs | Topics 2–6; C-01, D-02, E-07 |
| P-4 | Uncertainty propagated | departs | E-08, C-04 |
| P-5 | Calibration described | not enough detail to tell | Topics 2, 5, 6 |
| P-6 | Control where effect is absent | departs | D-10; no non-superconducting sample in magnetization, torque or Cp |
| P-7 | Protection against expectation | not enough detail to tell | Topic 1; selection of crystals |
| P-8 | Alternatives tested | departs | F-01, D-03, B-09 |
| P-9 | Processing steps described | departs | E-05, D-02, D-08 |
| P-10 | Unprocessed data shown | complies | E-01, D-04 (Cp, ρ, χ shown raw) |
| P-11 | Robustness to processing | departs | E-05, B-05 |
| P-12 | Evidence matches tier-3 claims | departs | F-01 |
| P-13 | Independent probes on one sample | departs | Topic 7; B-08, D-08 |
| P-14 | Conclusions match results | departs | F-08, F-09, F-10 |
| P-15 | Values beyond limits | departs | B-05, B-06 |
| P-16 | Same samples and values everywhere | departs | A-07, C-04, Topic 7 |
| P-17 | Numbers recomputable | departs | D-06, C-02 |
| P-18 | Figures show what text says | departs | A-07, D-10 (25 K), E-01 |
| P-19 | Panels are separate data | complies | Fig. 2c vs 2f differ in shape and residual; Fig. 3c inset vs 3d differ |
| P-20 | Independent samples stated | departs | B-08, B-10, B-11 |
| P-21 | Effect sizes with uncertainty | departs | Topic 6 |
| P-22 | Analysis choices disclosed | not enough detail to tell | B-11; choice of S2, S3, S5 |
| P-23 | Scatter fits the measurement | complies | E-07 (Fig. 4c scatter small, consistent with calorimetry) |
| P-24 | Demagnetization and volume stated | departs | D-02 |
| P-25 | FC fraction and background | departs | D-11, Topic 4 |
| P-26 | Bean formula, units, dimensions | departs | D-06, D-07 |
| P-27 | Hc1 from deviation, corrected | departs | D-05 |
| P-28 | Hc2 extrapolation compared | departs | B-05, B-06 |
| P-29 | Baseline robust; entropy balance | not enough detail to tell | E-05, E-09 |
| P-30 | Fraction and α separate; γ0 meaning | departs | E-06, E-08 |
| P-31 | Same material across probes | departs | Topic 7, E-10 |
| P-32 | Hydrogen excluded; TGA uncertainty | departs | Topic 2, C-01 |
| P-33 | Phase fractions against TGA and SC fraction | not enough detail to tell | A-06, C-02; Extended Data Table 3 not supplied |

## Effect on verdicts

No verdict changed.
