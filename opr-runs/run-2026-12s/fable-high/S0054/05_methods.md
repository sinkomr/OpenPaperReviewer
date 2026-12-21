# Phase 5: Methods deep-dive

The paper has no methods section. What follows is assembled from the running text (pp. 3–8) and the three figures.

## Topic 1: Sample preparation and characterization

**What the paper does.** A Cu/LCO/LAGP/Fe2O3/Cu stack on polished polycrystalline Al2O3, made by ion-beam sputtering at room temperature (p. 3), "approximately 450 nm" thick in total. The stack order is confirmed by the element sequence in Fig. 2 (B-01, B-04). The films are called amorphous on the strength of the deposition temperature.

**What standard practice requires.** Individual layer thicknesses, the lateral geometry of the cell and its contacts, the composition of each layer, and a structural measurement for any structural label. The number of samples made and measured should be stated (C-STATISTICS 1).

**Assessment.** Gap. The order of the layers is shown; nothing else about the sample is. No layer thickness, no cell area, no contact scheme, no diffraction or microscopy (B-02), and no count of samples. Fig. 2 shows 4–6 at.% hydrogen through the stack, which is not mentioned. Fig. 2 also shows Li/Co close to 1 in the cathode, that is, a cathode that starts fully lithiated; this matters for reading the one-polarity response (D-01) and is not discussed.

**Claims affected.** B-02, D-06; indirectly D-01.

**What would close it.** A table of layer thicknesses and compositions, a cross-section or diffraction pattern, the cell geometry, and the number of samples.

## Topic 2: Neutron depth profiling as used

**What the paper does.** One NDP measurement before any bias, at a named reactor channel with a stated thermal flux, calibrated against a certified boron implant standard (p. 4). The result is a single number with an uncertainty.

**What standard practice requires.** The spectrum or profile, the conversion from the boron standard to lithium (isotope measured, cross-sections, isotopic abundance assumed), the area probed, and what the uncertainty covers (C-UNCERTAINTY 1, 3). For the use made of it here, a comparison with the lithium seen by the second technique (P-24).

**Assessment.** Gap. Using a non-destructive method first and a certified reference for calibration is sound. But no spectrum is shown, the conversion to lithium is not described, and the value is 14 to 23 times smaller than the lithium areal density that the ERDA profiles integrate to (B-03). NDP was not repeated under or after bias, so it contributes nothing to the conservation or reversibility results (D-07). The paper's ref. [11] reports laterally inhomogeneous lithium in a thin-film cell [C-006], which is a further reason not to scale a 5 mm² ERDA spot by a whole-cell average without checking.

**Claims affected.** B-03, C-08, D-07.

**What would close it.** The NDP spectrum and depth profile, the conversion spelled out, and NDP in each bias state.

## Topic 3: ToF-ERDA as used

**What the paper does.** 45 MeV iodine, 40.6° scattering angle, 20.3° incidence and exit, about 5 mm² analysed (pp. 4–5). Multi-element profiles in at.% against areal depth (Fig. 2); Li profiles for four bias states (Fig. 3).

**What standard practice requires.** The depth resolution at the depth that matters (P-21), the fluence per measurement and a check for beam-induced change (P-22; [C-003] reports that ToF-ERDA damages batteries more than other ion-beam methods), the analysis software and stopping powers (P-9), and marker elements on every profile that is interpreted by layer.

**Assessment.** Gap. Stating the beam and geometry is sound, and Fig. 2 is a clear multi-element profile. Missing are the depth resolution (the pristine Li edges are 60–100 nm wide, A-05), the fluence, whether the four Fig. 3 profiles are from one spot, and the Co, P, Fe and Cu profiles that would place the layers in Fig. 3. The plot title "Li depth profile during biasing" suggests the bias was on during the measurement; the text does not say.

**Claims affected.** A-05, C-02, C-05, D-02, D-03.

**What would close it.** Simulated or measured depth resolution at the LCO/LAGP depth; fluence per profile; a repeat at fixed bias; all elements for each bias state.

## Topic 4: Electrical biasing

**What the paper does.** "+1 V to the anode", removal of the bias, then −1 V (pp. 4, 6). Nothing else is said.

**What standard practice requires.** Which electrode is grounded, how the collectors are contacted, how long each bias was held, whether 0 V is a short or an open circuit, the current transient and integrated charge, and the temperature. Operando profiling studies compare the profile with the electrochemical record (P-23; [C-007], [C-004]).

**Assessment.** Gap, and the one that matters most. The four-step sequence with a return to 0 V between the two polarities is a sound design: it supplies a within-sample baseline before and after the effect. But without a current or charge there is no independent measure of how much lithium should have moved, and without the wiring the direction cannot be checked: as described, lithium moves against the field (D-01). The electrical record is also what would tell a capacitive response from charging of the cell.

**Claims affected.** D-01, C-08, C-10, D-05, E-03.

**What would close it.** Current against time for each step, the charge passed, the open-circuit voltage after each step, and the wiring.

## Topic 5: Data processing

**What the paper does.** "Integration of the lithium signal across the LCO and LAGP layers" (p. 5); a redistributed fraction of 9.3 %; multiplication by the NDP inventory and by 5 mm².

**What standard practice requires.** The integration limits, the integrals with uncertainties, the definition of the redistributed fraction, and a check that the result does not depend on the limits (C-PROCESSING 1, 3). The curves in Fig. 3 look lightly smoothed or binned; that should be stated.

**Assessment.** Gap in description; the numbers themselves hold up. Digitizing Fig. 3 reproduces conservation within about 5 % (C-04) and a displaced fraction of 8.6–10.5 % (C-06), and the arithmetic to atoms and coulombs is correct (C-08). The window matters, though: over depths 800–4500 the +1 V integral is 3.7 % low, because more than half of the displaced lithium lies deeper than 4500, beyond any reasonable LCO-plus-LAGP window (C-04, C-05).

**Claims affected.** C-04, C-05, C-06, C-07.

**What would close it.** A table of integrals per state and per layer, with limits and uncertainties, and the difference profiles.

## Topic 6: Statistics and replication

**What the paper does.** One sample, one spot as far as can be told, one bias cycle, four profiles. No error bars, no uncertainty on 9.3 %.

**What standard practice requires.** The number of independent samples and cycles, counting-statistics uncertainties on the profiles, and an uncertainty on each headline number (C-STATISTICS 1, 4; C-UNCERTAINTY 1).

**Assessment.** Gap. The four curves do carry independent noise of about 1 at.% per point (P-19), and the +1 V effect, 2.8 at.% sustained over the cathode, is well above it, so the central observation does not depend on the missing error bars (C-01). What does depend on precision is everything stated as exact: "completely reversed" (shown to about half the effect size, C-10), "conserving" (to about 5 %, C-04) and the second digit of 9.3 %. Nothing is replicated, so sample-to-sample and cycle-to-cycle variation are unknown, and the general statements (E-02) rest on a single case.

**Claims affected.** C-10, C-07, E-02.

**What would close it.** A second sample, several cycles, and uncertainties on the integrals.

## Topic 7: Consistency between techniques and between figures

**What the paper does.** It presents NDP and ToF-ERDA as complementary and combines one number from each. It presents Fig. 2 as the pristine elemental profile and Fig. 3 as "the corresponding lithium distributions".

**What standard practice requires.** Agreement on the quantity both techniques measure, and the same pristine profile wherever it appears (C-CONSISTENCY 1, 3).

**Assessment.** Gap. NDP and ERDA disagree on the lithium areal density by a factor of 14 to 23 (B-03). The pristine Li profile of Fig. 2 (peak 20.9 at.% at depth 1900, half-maximum 1200–2750, integral 3.0–3.5 ×10^17 Li/cm²) is not the "0 V, 1st" profile of Fig. 3 (peak 22.2 at.% at 2525, half-maximum 1600–3790, integral 5.1 ×10^17). They may be different samples, spots or analyses; the paper does not say. The consequence is practical: the layer positions of Fig. 2 cannot be carried over to Fig. 3, which shows lithium only (C-02, C-05).

**Claims affected.** B-03, C-02, C-05, C-08, D-07.

**What would close it.** One consistent data set: all elements for every bias state, and the ERDA Li integral stated beside the NDP value.

## Topic 8: Availability of data and analysis

**What the paper does.** No data or code statement; no supplementary material; no raw spectra.

**What standard practice requires.** The data behind the main figures in a repository, or a reason they cannot be shared (C-AVAILABILITY 1), and an analysis description that could be repeated (C-AVAILABILITY 2).

**Assessment.** Gap. The profiles had to be digitized from bitmap figures for this review.

**Claims affected.** None directly.

**What would close it.** The depth profiles (all elements, all states) and the NDP spectrum as data files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable from description | departs | Topic 5; C-06 |
| P-3 | Uncertainty on each quantity | departs | Topic 6; C-04, C-07, C-10 |
| P-4 | Uncertainty carried into derived numbers | departs | C-08 |
| P-5 | Calibration described | not enough detail to tell | Topic 2; B-03 |
| P-6 | Control where effect should be absent | departs | Topic 6; the 0 V repeat is the only control (C-09) |
| P-7 | Order of states varied or repeated | departs | Topic 4; C-10, D-03 |
| P-8 | Alternatives tested by measurement | departs | D-01, D-03, D-04, D-05 |
| P-9 | Processing steps described | departs | Topics 3, 5 |
| P-10 | Unprocessed data shown | departs | Topic 8 |
| P-11 | Robust to integration limits | not enough detail to tell | Topic 5; C-04, C-05 |
| P-12 | Evidence matches tier-3 claims | departs | D-01, E-02 |
| P-13 | Independent lines of evidence | departs | D-07; Topic 2 |
| P-14 | Conclusions match results | departs | C-07, C-10, E-01, E-02 |
| P-15 | Value beyond an established limit | departs | D-01 (charge moved against electrostatic storage) |
| P-16 | Same values and samples throughout | departs | C-07, C-10; Topic 7 |
| P-17 | Derived numbers recomputable | complies | C-06, C-08 (arithmetic correct) |
| P-18 | Figures show what the text says | departs | B-05, C-02, C-05 |
| P-19 | Separate measurements, separate data | complies | C-01; Topic 6 |
| P-20 | Sample size and scatter | departs | Topic 6 |
| P-21 | Depth resolution at the interface | departs | A-05, D-02; Topic 3 |
| P-22 | Fluence and beam effects | departs | D-03; Topic 3 |
| P-23 | Electrochemical record with profiles | departs | D-01, C-08; Topic 4 |
| P-24 | NDP and ERDA agree where they overlap | departs | B-03; Topic 7 |
| P-25 | Space-charge-specific measurement | departs | D-01, E-02, E-03 |

## Effect on verdicts

No verdict changed.
