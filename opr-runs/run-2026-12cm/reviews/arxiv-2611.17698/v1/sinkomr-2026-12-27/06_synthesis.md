# Review of "Pressure-driven evolution of crystal and molecular structures reshapes excited-state competition in coronene"

| | |
|---|---|
| Paper | arXiv:2611.17698v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows crystalline coronene under pressure with diffraction, Raman, absorption, photoluminescence (PL) and DFT. The structural and optical trends are largely measured: a γ to β polymorph change below 1 GPa, a small molecular distortion above about 5 GPa, a large red shift of the absorption edge, and PL that is roughly flat, peaks near 4-5 GPa and then quenches. The explanation linking them is much weaker. The excimer assignment has no distinguishing evidence, the enhancement of emission is attributed to a deformation that the paper's diffraction does not resolve at those pressures, the calculated transition moments do not consistently follow the measured intensity, and the two photoluminescence panels disagree above about 7 GPa. Separately, the quoted equation-of-state parameters do not reproduce the paper's own volumes, apparently through a wrong reference volume. The most important reason is that no measurement or calculation separates distortion, packing distance and ordinary optical effects such as reabsorption.

**In plain language.** The researchers squeezed crystals of a flat, disc-shaped carbon molecule and watched its shape, its vibrations and the light it gives off. The squeezing clearly changes all three. The paper's reasons for why the light changes are not yet shown, and some of its own numbers disagree with them.

## 2. What the paper establishes

- A change from the γ to the β packing below 1 GPa, seen by diffraction and lattice Raman modes, and a β cell kept to 19.5 GPa (A-01, A-02, A-03, A-04, A-09, B-01).
- A nearly planar molecule below 5 GPa and a small bend, about 3° at 19.5 GPa, above it (A-07, A-08).
- A large, monotonic red shift of absorption up to about 30 GPa and an unrecovered change after higher pressure (C-03, C-05).
- Integrated PL flat to about 4 GPa, a maximum near 4-5 GPa, and strong quenching by about 15 GPa (C-07, C-08).
- A routine insulating gap and more extensive intermolecular contacts in the calculations (E-01, E-03).

The single-crystal diffraction with esds on the bend angle is a strength, and the paper itself states that the distortion is small compared with positional uncertainty below 15 GPa.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form.

### 3.2 Major

#### I-1: The excimer assignment has no distinguishing observation (F-06)

The abstract states that shorter distances "give rise to excimer-related emission, introducing an additional emissive pathway". Fig. 4e does support a narrower statement: the vibronic structure disappears by 7.2 GPa and a broad band shifts to longer wavelength as molecules approach below 3 Å. No lifetime, rise time or excitation spectrum under pressure is shown, and Sec. 2.3 speaks only of the "possible formation of excimer-like states". A red-shifted exciton or trap state, pressure-gradient broadening or defect emission would look similar. Time-resolved PL between 4 and 15 GPa would decide it.

#### I-2: Emission enhancement is tied to deformation that is not resolved at those pressures (F-03, F-04, F-05)

Sec. 2.1 finds the molecule essentially planar below 5 GPa, and the bend angle at 4.1 GPa is 179.7°. Sec. 2.3 nevertheless attributes STE enhancement above 1.0 GPa to deformation and calls pre-deformation apparent above 1.2 GPa, on an unnormalised Raman band area. The PL maximum at 4.7 GPa precedes the measured bending. The abstract's "associated with" holds only as an overlap of the PL decline with the bending above 5 GPa, over which intermolecular distance also shrinks.

#### I-3: The molecular calculations do not carry the interpretation (D-02, D-04, D-05, D-06, D-07)

Single points on unrelaxed crystal geometries scatter: symmetry-equivalent outer rings differ by 8 ppm in NICS at ambient pressure, and energies at 14.8 and 15.4 GPa differ by 11 kcal/mol (Fig. 5c, d). The S1 moment is compared with PL only at selected points. From ambient to 1.0 GPa |μ|² rises about 600-fold while the integrated PL is unchanged (about 1.3 and 1.25, Fig. 4f); from 6.5 to 10.4 GPa |μ|² rises about sixfold while Fig. 4f falls from about 0.9 to 0.5; and "above 5 GPa, a decrease" holds against the 4.1 GPa value but not as a trend, since |μ| rises from 2.7 to 19.2 between 5.2 and 10.4 GPa. The lowest singlet of planar coronene carries no oscillator strength [C-009], so these moments chiefly reflect how distorted each input geometry is. Relaxed hydrogen positions, propagated esds and dimer excited-state calculations would be needed.

#### I-4: FE suppression is not separated from reabsorption, and the decomposition is not shown (C-06, F-02)

The 475 nm peak weakens across the γ to β change, but the absorption edge also strengthens and moves into that region up to 2.6 GPa (Fig. 4c), and the peak keeps falling within the β phase. The 85.3 % and 23.7 % values refer to a 0.5 GPa spectrum that is not shown, with no fitting procedure. Comparing γ and β at ambient pressure, on optically thin samples, would test polymorphism directly.

#### I-5: The two PL panels disagree, and the second enhancement is not established (C-09)

The 10.0 GPa spectrum in Fig. 4e has about 1.16 times the area of the 7.2 GPa one (reviewer's trace of the two curves), while Fig. 4f gives 0.51 against 0.91, a ratio of 0.56. In Fig. 4f itself the "second enhancement" is a rise of about 0.1 after one low point (0.76 at 7.6 GPa, 0.51 at 8.0, 0.62 at 8.8), in one run with no uncertainty. No rescaling of the spectra is stated. The integrated values and acquisition settings of each spectrum, and a repeated sweep, would resolve it.

#### I-6: The structure-emission relationship is a comparison of pressure ranges (F-01, F-08)

Pressure changes packing, distance, overlap, distortion and band gap together. The paper shows parallel trends and separates the polymorph change from the bending in pressure, and its data show that deformation alone cannot explain the large changes below 5 GPa. It does not show which variable controls which emission change.

## 4. Minor and cosmetic points

- The equation-of-state set does not reproduce the data: with V0 = 320.1 Å³, K0 = 8.1 GPa and K′ = 9.3 the third-order Birch-Murnaghan expression gives 0.04 GPa at the 1.0 GPa volume and 10.1 GPa at the 19.5 GPa volume. The same K0 and K′ fit with V0 ≈ 355 Å³; a free refit gives about 344 Å³, 13 GPa and 7, and the plotted curve starts near 340 Å³ (A-05, A-06). V0, or all three, needs correcting.
- The aromaticity change from ambient to 1 GPa is within the scatter between equivalent rings (D-01).
- Bending is not separated from continuing compression (F-09).
- b at 19.5 GPa in the Fig. 2 table reads 2.0898 Å; the volume requires 3.0898 Å (A-04).
- The minimum optical gap is 1.44 eV at 30 GPa in the text and about 1.50 eV near 32 GPa in Fig. 4d; absorbance looks saturated (C-04).
- Fig. 4f's unit, 10⁻¹⁸ mW, is not physical: it corresponds to about 0.003 photons per second.
- 25.14/36.0 is 69.8 %, not 68.8 %; Fig. 2d and Fig. 2f differ at 6.5 GPa.
- The 850 cm⁻¹ areas are unnormalised; its link to bending is suggestive (B-02, B-03).
- The quantum-yield comparison mixes studies and methods (C-02).
- The disagreement with the earlier transition sequence of ref. 51 [C-002] is not discussed (A-09). No pressure medium is stated.
- The FE/STE band assignment (C-01), orbital splitting (D-03), pair scan (E-02), 30 GPa separation (E-04), delocalisation (F-07), design-variable statement (F-10) and limited-relaxation assumption (F-12) need caveats or added evidence.
- No data are shown for the loss of reflections above 19.5 GPa (A-10).
- Ref. 29 carries the article number of ref. 19; the DOI record gives 98. Ref. 52's title does not match its DOI record. Fig. 5d is cited where 5c is meant (p. 11).

## 6. References

The naphthalene, anthracene and dicoronylene moduli match their sources (dicoronylene read as a preprint). The β identification is supported [C-001, C-003]; the 80 K figure was not located. The THF quantum yield and the specific 850 cm⁻¹ marker could not be checked, their sources being readable only as abstracts. The earlier high-pressure study in the reference list reports other transitions and amorphization above 17.1 GPa (abstract only).

## 7. Methods

Cell metrics and the polymorph change are soundly measured, and the red shift and overall quenching are large and clear. There is no experimental or computational section: pressure medium and gauge, excitation settings, number of crystals and runs, and calculation codes are not stated. The supplement was not available. Raman and PL intensities lack normalisation and repeats, and the single-molecule calculations carry no structural uncertainty.

## 8. What would settle the open questions

1. Time-resolved PL with rise times across 4-15 GPa (resolves I-1).
2. PL and lifetimes of γ and β at ambient pressure on thin samples, with a reabsorption correction.
3. A repeated compression with fine steps, stated medium and gauge, and error bars.
4. Excited-state calculations on optimised dimers or clusters, with structural uncertainty propagated.
5. The integrated values behind Fig. 4f for each Fig. 4e spectrum, a corrected equation-of-state fit and the supplementary material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Transition then progressive bending | established |
| A-09: β retained to 19.5 GPa | established |
| C-07: Total PL flat to 4 GPa | established |
| F-01: Structure-emission relationship established | established in part |
| F-02: Polymorphism changes the FE/STE balance | established in part |
| F-03: Bending and nonmonotonic STE emission | established in part |
| F-06: Excimer-related emission | established in part |
| F-08: Response emerges from interplay | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition then progressive bending | 2 | Supported | none | Medium |
| A-02 | Cell changes at the transition | 1 | Supported | none | High |
| A-03 | The 1.0 GPa phase is β-coronene | 1 | Supported | none | Medium |
| A-04 | b axis is the most compressible | 1 | Supported | none | High |
| A-05 | Equation-of-state parameters | 2 | Contradicted | Minor | High |
| A-06 | Bulk modulus comparable to other PAHs | 1 | Partially Supported | Minor | Medium |
| A-07 | Planar below 5 GPa | 1 | Supported | none | Medium |
| A-08 | Bending angle above 5.2 GPa | 2 | Supported | none | Medium |
| A-09 | β retained to 19.5 GPa | 2 | Supported | none | Medium |
| A-10 | Loss of reflections above 19.5 GPa | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Raman sees the transition at 0.26 GPa | 1 | Supported | none | Medium |
| B-02 | Growth of the 850 cm-1 band | 2 | Partially Supported | Minor | Medium |
| B-03 | Band growth tracks deformation | 2 | Partially Supported | Minor | Medium |
| B-04 | Reversibility on decompression | 1 | Cannot Evaluate | Minor | High |
| C-01 | FE and STE bands at ambient | 2 | Partially Supported | Minor | Medium |
| C-02 | Aggregation-induced enhancement | 2 | Unsupported | Minor | Low |
| C-03 | Absorption edge red-shifts | 1 | Supported | none | High |
| C-04 | Optical gap values | 1 | Partially Supported | Minor | High |
| C-05 | Irreversibility above 30 GPa | 1 | Supported | none | Medium |
| C-06 | FE and STE changes at 0.5 GPa | 2 | Partially Supported | Major | Medium |
| C-07 | Total PL flat to 4 GPa | 1 | Supported | none | Medium |
| C-08 | Maximum near 4.7 GPa | 2 | Supported | none | Medium |
| C-09 | Second enhancement at 8.8 GPa | 2 | Unsupported | Major | Medium |
| C-10 | PL recovers from 19.3 GPa | 1 | Cannot Evaluate | Minor | High |
| D-01 | NICS changes with pressure | 2 | Partially Supported | Minor | Medium |
| D-02 | Relative Gibbs energies | 2 | Unsupported | Major | High |
| D-03 | Deformation lifts orbital degeneracy | 1 | Partially Supported | Minor | Medium |
| D-04 | Transition dipole and emission at 1 GPa | 2 | Unsupported | Major | High |
| D-05 | Dipole rise and second PIEE | 2 | Unsupported | Major | Medium |
| D-06 | Dipole decreases above 5 GPa | 2 | Partially Supported | Major | Medium |
| D-07 | Calculations rationalise emission | 2 | Unsupported | Major | High |
| E-01 | Ambient band gap from DFT | 1 | Supported | none | Medium |
| E-02 | Sliding favours AB-like stacking | 2 | Unsupported | Minor | Medium |
| E-03 | Larger contact region under pressure | 1 | Supported | none | Medium |
| E-04 | Extrapolated separation at 30 GPa | 1 | Partially Supported | Minor | Medium |
| F-01 | Structure-emission relationship established | 2 | Partially Supported | Major | Medium |
| F-02 | Polymorphism changes the FE/STE balance | 2 | Partially Supported | Major | Medium |
| F-03 | Bending and nonmonotonic STE emission | 2 | Partially Supported | Major | High |
| F-04 | STE rise attributed to deformation | 2 | Unsupported | Major | Medium |
| F-05 | Pre-deformation above 1.2 GPa | 2 | Unsupported | Major | Medium |
| F-06 | Excimer-related emission | 2 | Partially Supported | Major | Medium |
| F-07 | Delocalisation quenches STE | 2 | Unsupported | Minor | Medium |
| F-08 | Response emerges from interplay | 2 | Partially Supported | Major | Medium |
| F-09 | Effects disentangled | 2 | Partially Supported | Minor | Medium |
| F-10 | Deformation as a design variable | 2 | Unsupported | Minor | Medium |
| F-11 | IR of recovered product | 1 | Cannot Evaluate | Minor | High |
| F-12 | Limited excited-state relaxation | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Potticary et al. (doi:10.1038/ncomms11555) | full_text | confirmed |
| C-002 | X.-M. Zhao et al. (doi:10.1063/1.4824384) | abstract | confirmed |
| C-003 | T. Salzillo et al. (doi:10.1021/acs.cgd.8b00934) | abstract | confirmed |
| C-004 | P. D. Todorov et al. (doi:10.1063/1.3282331) | abstract | confirmed |
| C-005 | M. Sakurai et al. (doi:10.1143/jpsj.61.445) | abstract | confirmed |
| C-006 | J. Xiao et al. (doi:10.1039/c0jm02350g) | abstract | confirmed |
| C-007 | W. Zhou et al. (doi:10.1021/acsomega.5c06935) | full_text | confirmed |
| C-008 | T. Nakagawa et al. (doi:10.1038/s43246-025-00814-2) | full_text | confirmed |
| C-009 | A. Martín Santa Daría et al. (arXiv:2309.14911) | full_text | confirmed |

## Appendix C: Limits of this review

- Figures S1-S18, Tables S1-S11 and the CCDC files were not available.
- C-002 to C-006 were read only as abstracts; hosts holding open copies of two of them were blocked. C-008 and C-009 were read as preprints.
- The THF quantum yield of ref. 34 was not checked. A recollection that dissolved coronene has a yield near 0.2 is unverified and carries no verdict.
- Plot values were read from page renders and the embedded Fig. 4 image; spectrum areas are approximate traces. The EoS refits are unweighted and the eight-point ones use volumes read from the plot.
- Ad hoc checklist benchmarks are unverified judgement.
