# Methods deep-dive

## Topic 1: Heat capacity and the electronic term

**What the paper does.** Relaxation calorimetry from 2 K. C = γT + βT³ + δT⁵ is fitted at 6 to 10 K (x = 0, 0.10), 5 to 10 K (x = 0.27 to 0.48) and 8 to 15 K (x = 0.67). The SI says that the doped crystals are fitted above Tf to avoid the spin glass (p. 8; SI captions of Figs. S4, S6, S7, S10, S12, S14).

**What standard practice requires.** In a spin glass the magnetic heat capacity is linear in T at low temperature [C-007] and extends well above Tf. The electronic term is found by separating it with field dependence, a nonmagnetic reference and an entropy balance.

**Assessment.** Gap. The window is disclosed, which is sound, and the raw C(T) is shown in the SI. Choosing data above Tf does not avoid the magnetic term. The intercept is then carried through the region where the measured C/T drops to half of it. For x = 0.67 the fitted value depends on the window (about 240 to 315 mJ/mol K² for limits between 8 and 15 K), far more than the unexplained error bar in Fig. 2h.

**Claims affected.** B-02, B-03, B-04, B-05, E-02. B-01 is not affected, since the parent has no spin glass.

**What would close it.** C(T) to 0.1 K at 0 and 9 T for every x, with a lattice reference.

## Topic 2: Magnetometry of very small signals

**What the paper does.** SQUID magnetometry with the holder signal measured and subtracted (SI). The SI says that the holder signal is more than two orders of magnitude below the sample's. Curves at 300 K are compared after division by M(2000 Oe) (Fig. 3f).

**What standard practice requires.** Absolute moments, subtraction of the linear term, and a test for ferromagnetic contamination at the level of the signal, since tools and dust produce such signals [C-008].

**Assessment.** The holder correction is sound. The normalisation is not suited to the question, because Fe raises the paramagnetic denominator. In emu/g the steps are 3.1 × 10⁻⁴, 1.5 × 10⁻², 7.8 × 10⁻³, 9 × 10⁻⁴, 2.5 × 10⁻³ and 5 × 10⁻⁴ for x = 0 to 0.67. Purity of 99.99% and XRD do not limit iron to the 1 to 70 ppm that these steps need.

**Claims affected.** C-02, C-04, C-05, C-06; A-02.

**What would close it.** Rh-edge XMCD or muon spin rotation; etching and re-measuring; several crystals per composition.

## Topic 3: Resistivity, Hall effect and the Kondo reading

**What the paper does.** Four-probe resistivity with a ³He range, a semi-logarithmic plot for x = 0.27, and MR at 10 K. Carrier density from 1/(eRH) at 10 K.

**What standard practice requires.** Fits of competing laws to the same data; a nonmagnetic control dopant; in spin-glass alloys, the maximum in ρ(T) is weighed against RKKY effects [C-006]. In a multiband metal [C-012] a one-band density needs justification.

**Assessment.** The data are clear and the raw curves are shown. The gap is in the discrimination: the plot that is cited as excluding a −√T law is a plot against ln T. The one-band density is used without the caution that the paper's own source for the method, ref. 19, gives.

**Claims affected.** B-05, B-06, B-07, B-08, B-09, B-11.

**What would close it.** Published residuals for both laws, a Pd- or Ir-doped control at the same x, and a two-carrier Hall analysis.

## Topic 4: Spin-glass identification

**What the paper does.** ZFC/FC curves for all crystals and ac susceptibility at several frequencies for x = 0.67 (Figs. 3a, 3b).

**What standard practice requires.** A cusp, irreversibility and a frequency-dependent ac peak whose relative shift per decade separates a spin glass from superparamagnetism.

**Assessment.** Sound. The shift per decade read from Fig. 3b, about 0.03, is in the cluster-glass range and could be quoted.

**Claims affected.** C-07 (supported), C-08.

**What would close it.** Not needed for the claim. The mean exchange from Curie-Weiss fits would settle C-08.

## Topic 5: Transport and diffraction under pressure

**What the paper does.** Four-probe transport in a diamond anvil cell to 130.90 GPa for x = 0.27 and 0.67, with pressure from the diamond Raman edge; diffraction on the parent at three pressures.

**What standard practice requires.** Zero resistance, field and current dependence, a bulk probe for a claim of bulk superconductivity, and diffraction on the same composition. This is the reviewer's judgement; no benchmark was opened.

**Assessment.** The transport is sound: zero resistance, a steady trend and two compositions. Bulk nature and the absence of a structural change in the doped crystals are not tested. No pressure uncertainty is given.

**Claims affected.** D-02 and D-03 (supported), D-04, D-05, D-06, D-07.

**What would close it.** ac susceptibility above 100 GPa and diffraction on x = 0.67 through P2.

## Topic 6: First-principles calculations

**What the paper does.** Nonmagnetic DFT bands and density of states, Z2 indices from Wannier charge centres, a DFT+U scan of the moment.

**What standard practice requires.** Indices that respect the crystal symmetry and a gap [C-005]; a U that is computed or justified for the compound.

**Assessment.** The bands are standard and sound. The indices (1; 011) do not fit a cubic crystal, and the compound is called an enforced semimetal in the same paragraph. The U needed for a moment is about twice a computed value for a rhodium oxide [C-009]. The disorder calculation with U below 3 eV is mentioned and not shown.

**Claims affected.** A-05, A-06, A-08.

**What would close it.** Parity eigenvalues for a named band manifold; a constrained-RPA U.

## Topic 7: Replication, uncertainty and data availability

**What the paper does.** One crystal per composition appears in the figures. The text gives no uncertainties; Figs. 2h, 2i and 4j have error bars whose meaning is not stated. The published version offers the data on request.

**What standard practice requires.** Statement of the number of crystals and repeat measurements, uncertainties on fitted values, and accessible data.

**Assessment.** Gap. It is minor for most claims, because the main effects are large. It matters for the 300 K moments, which scatter by a factor of 50.

**Claims affected.** A-01, C-04, C-05.

**What would close it.** A sample table and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Calculations repeatable, assumptions stated | not enough detail to tell | A-05, A-08; Topic 6 |
| P-2 | Uncertainty on each quantity | departs | Topic 7; B-02 |
| P-3 | Instrument calibration described | not enough detail to tell | A-01, C-03; Topic 5 |
| P-4 | Unprocessed form of headline results | complies (SI), but it conflicts with the text | B-02, C-04 |
| P-5 | Comparison lacking the claimed effect | departs | C-02, C-06 |
| P-6 | Ordinary alternatives tested | departs | B-07, B-09, C-06, E-01 |
| P-7 | Evidence matched to tier-3 claims | departs | B-02, C-02, E-01 |
| P-8 | Normalisation and fitting robust | departs | C-04, B-02; Topics 1, 2 |
| P-9 | Electronic and magnetic heat separated | departs | B-02, B-04; Topic 1 |
| P-10 | Competing upturn laws compared | departs | B-06, B-07, B-09; Topic 3 |
| P-11 | One-band formulas where valid | departs | B-05, B-10, B-11; Topic 3 |
| P-12 | Number of crystals and repeats | not enough detail to tell | C-05, D-02; Topic 7 |
| P-13 | Scatter shown and plausible | complies for plots, departs for EPMA | A-01; Topic 7 |
| P-14 | Quoted numbers recomputable | complies in the main | B-01, B-05, B-10, D-05 |
| P-15 | Figures match the text | departs in several labels and lists | B-08, B-11, C-04; synthesis section 4 |
| P-16 | Benchmarks on a common basis | departs | B-03 |
| P-17 | Trace ferromagnetic contamination excluded | departs | A-02, C-02, C-06; Topic 2 |
| P-18 | Z2 indices allowed by symmetry | departs | A-05; Topic 6 |
| P-19 | Bulk probe and diffraction under pressure | departs | D-04, D-06; Topic 5 |
| P-20 | Spread between Hc2 models | departs | D-05 |
| P-21 | Data and analysis available | departs (on request only) | Topic 7 |
| P-22 | Abstract matches the body | departs | B-02, B-03, C-05, E-01 |
| P-23 | Separate panels, separate data | complies | no repeated data seen in the figures compared |
| P-24 | Uncertainties carried through | not enough detail to tell (error bars in Fig. 2h not explained) | B-05, D-05 |
| P-25 | Fit windows and choices disclosed | complies for windows | Topic 1 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 lowered the confidence of A-08 and D-05 to Medium.
