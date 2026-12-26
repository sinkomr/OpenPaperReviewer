# Review of "Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties"

| | |
|---|---|
| Paper | arXiv:2610.36482, v2 |
| Notices on the paper | none found on the arXiv record (no journal reference or DOI listed); no search for notices beyond that record |
| Review | standard; started 2026-12-16, synthesis written 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high; Phase 7 by a separate agent of the same model and effort |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial (checked in Phase 7: C-001 to C-005, C-007 and C-008 confirmed; C-006 and C-009 to C-014 unverified, see Appendix B) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Phases 0 to 6 were run by one agent (no sub-agents were available); Phase 7, the verification, was done by a separate agent that had the files but not the reasoning behind them (`07_verification.md`); it changed the severity of B-05 and D-03 and the verdict of E-09, and added the corrections listed there.

## 1. Summary

The paper reports magnetization, ac susceptibility, magnetotransport and critical-current measurements on two Cu-Nb alloy strips (10 and 20 wt% Nb) and interprets them as a three-dimensional array of nanometric Nb Josephson junctions in a Cu matrix, with a double superconducting transition, field-dependent critical current showing oscillations of period 24 Oe attributed to quantum interference between grains, and loss of the oscillations at high field attributed to phase randomisation. What holds: the magnetization of both samples shows a field-dependent two-step transition of the kind expected from weakly coupled superconducting grains, and several derived numbers are arithmetically sound. What does not: the evidence for the interference claim is not in the PDF (the Ic(H) figure and the model-comparison figure are missing), and what can be checked contradicts it. A period of 24 Oe corresponds to a loop of 0.86 um^2, smaller than one grain cross-section given by the paper's own SEM statistic, and the same period follows from parameters chosen in the fit. The grain size is micron-scale, not nanometric, and the three quoted grain statistics cannot all be true together. The single most important reason is that the headline interference result rests on a figure that was not supplied and a period that the paper's own structure does not explain.

**In plain language.** The authors made a copper block with tiny niobium grains and say the grains behave like a network of superconducting links. Their magnetic measurements do show the two-stage superconducting transition one would expect from such grains. Their main new claim, that the current the sample can carry rises and falls in a regular pattern as a small magnetic field is changed, because of quantum interference in loops between grains, cannot be checked: the figure that shows it is missing, and the numbers they do give imply loops smaller than the grains themselves. Several other numbers are inconsistent between figures or with their own formulas.

## 2. What the paper establishes

- **Two-step magnetization (B-07, B-08, part of B-01).** Figs 1-6 and 9-13 show, for both compositions, a first diamagnetic step at about 7.3 to 7.6 K and a second, lower, field-dependent step, in dc and ac magnetization; the plotted quantities are what the captions state. That is the usual signature of superconducting grains weakly coupled through a non-superconducting matrix (C-004, C-005 abstracts). The paper's description is "consistent with" that picture, which the evidence supports.
- **A resistive transition near 8.2 K (B-02, D-01).** R(T) of the Cu20wt%Nb strip drops from an onset at 8.2 K, independent of field angle at zero field; this is a resistive onset, 0.6 to 0.9 K above the magnetic onsets.
- **Standard relations used correctly (F-02, C-05).** E_J = Phi0 I_J / 2 pi is the standard expression, and kappa = 2.858 follows arithmetically from the printed inputs.
- **Features in the M(H) loops near the quoted fields (B-04, in part).** The loops show features near 100, 200 and 400 Oe, but the numerical values to five figures and their interpretation are not established.
- **The grain-network picture as a hypothesis (A-04, in part).** Nb grains in a Cu matrix is a plausible granular system; the junction array itself is inferred, not demonstrated.
- **Methods done well.** Where checked, the arithmetic of Eqs. 59-62 (the conversion from a 24 Oe period to an area of 8.6e-9 cm^2) is right; two residual-field readings and a Hall sensor on the sample puck are described, which is the right idea for low-field work (D-05 notes what is missing).

## 3. Main problems

### 3.1 Critical

**Interference attribution (E-02, headline, Unsupported, Critical).** The abstract attributes oscillations of period 24 Oe to quantum interference between coupled grains. A period of 24 Oe corresponds to a loop area Phi0/dH = 8.6e-9 cm^2 = 0.86 um^2. The paper's own SEM statistic, a mean grain diameter above 2.2 um (p. 6; the Conclusion gives 1.0475 um for the same quantity, the number derived from the 24 Oe period itself, A-08, E-09), gives a single-grain cross-section above 3.8 um^2 and a period of about 5 Oe for one grain cross-section, and 2 to 5 Oe for a loop through neighbouring grains; Ref. [16] (C-001) has grains from 1 to 4 um. The paper reconciles this by converting the area to a circle of 1.05 um diameter and calling it equal to the grain spacing (E-09), which is a different quantity. The same period of about 23 Oe follows from the fit parameters R/lambda = 1.5 and H1 = 15 Oe through zeta = 2.7 (R/lambda)/H1, and R/lambda is assumed (E-08); the printed zeta of 0.065 would give 97 Oe. No test of the interference reading is shown (temperature, orientation, composition, junction size). The earlier Rosenblatt work cited as [23] (C-002, C-003 abstracts) already reported critical-current peaks in granular assemblies. What would resolve it: the Ic(H) data on a fine field grid, at two temperatures and two field orientations, with loop-area statistics from SEM of the same sample.

**Phase randomisation at higher fields (E-03, headline, Unsupported, Critical).** No measurement of phase or flux gradients is shown. The loss of oscillations is a property of the fitted function, whose form is stated valid only for H < H1 = Hc1 = 15 Oe, yet it is fitted to 199 Oe (H/H1 about 13); the field at which the oscillations vanish is set equal to Hc2J = 199.25 Oe, taken at 2 K, with Ic data at 4 K. A distribution of loop areas or junction orientations gives the same loss without changing the order-parameter phase. What would resolve it: the fit with the stated range and fixed independent parameters, and a measurement that distinguishes dephasing from a distribution of loops.

### 3.2 Major

**Missing evidence for the oscillations (E-01, headline, Cannot Evaluate; E-07, Cannot Evaluate).** The Ic(H) diagram and the comparison with Eq. 55 (cited as "Ref. [XX]" and "figure 26") do not exist in the PDF, which has no figure after Fig. 18. What can be seen of the I(V) families gives Ic falling from about 0.16 A at 0 Oe to about 0.095 A at 16 Oe in Fig. 18 and no field dependence in Fig. 17 for the same sample and temperature (D-04); Fig. 16 could support a 5 Oe grid but cannot be read to that precision. What would resolve it: the Ic(H) points with uncertainties from at least two samples.

**Grain size and microstructure (A-03, A-08, A-04, E-09).** The printed d_m about 1.2 um, D_m ">2.2 um" and rho = 1.785 grain/um^2 are mutually impossible: at D = 2.2 um the maximum hexagonal density is about 0.24 grain/um^2. The source (C-001) prints "D_m < 2.2 um", has a histogram of 85 grains from 1 to 4 um (mean about 2 um) and a Conclusion of 1.0475 um, the same number this paper derives from the 24 Oe period (A-08, E-09). The title's "nano" and the claim of "nanometric" junctions (A-04, Partially Supported) do not match micron-scale grains. What would resolve it: SEM images of the measured samples with scale bars and a grain count.

**Transport does not show the double transition and its numbers conflict (B-01, headline, Partially Supported; D-04).** Transport shows one resistive drop from 8.2 K; the double transition and its field dependence are shown in magnetization only, and no current dependence is shown (B-01). The quoted Jc = 406 A/cm^2 implies 0.81 A for a 0.002 cm^2 cross-section, but Figs 16-18 give 0.16 to 0.19 A (about 80 to 95 A/cm^2), Figs 17 and 18 disagree for the same sample and temperature, and there is no I(V) for Cu10wt%Nb (D-04).

**Characteristic fields (B-04, headline, Partially Supported).** The Hc values come from loops whose M scales differ by ten between Figs 9, 12 and 13 for the same sample, no criterion is stated, and Hc1J differs greatly between figures (100 Oe in Fig. 13; 3.6 Oe in Fig. 11, a different sample and temperature).

**Field calibration (D-05, headline, Cannot Evaluate).** The Hall-sensor calibration data are placed "elsewhere or at the supplementary material" and were not supplied; the sensor is in series with the sample during current sweeps, and every claim below 20 Oe depends on it.

**Effective-medium description (E-05, headline, Partially Supported; E-06, F-01).** The qualitative picture of a granular sample holds, but the model's exponent is changed from 1/2 to 2 (Eq. 55) while the text says "without any change or mathematical adjustment" (E-06, Contradicted), and Hc2J and Hc1J values at 2 K are used with 4 K Ic data (E-05).

## 4. Minor and cosmetic points

- The complete Meissner response below Hc1J is asserted without ZFC data at those fields, and Hc1J differs between figures (B-05).
- The normal-state R of 1.56e-4 ohm on the Table 1 geometry gives about 7.8e-7 ohm cm, about 900 times the paper's own Maxwell estimate, which the "Debye cubic" explanation does not address; the contact scheme is not stated, and no headline claim rests on this (D-03).
- Methods and Conclusion give anneals of 1 to 2 h and 48 h for the same step (A-07); the source gives an anneal at 1100 C, above Cu's melting point (C-001).
- Cooling rate of 2800 K/s: algebra not shown, inputs listed incompletely (A-02); "simple, robust and completely reproducible" is asserted from two samples (A-01); grain regularity asserted without quantification (A-05); defects "have no impact whatsoever" from an energy estimate (A-06).
- Only x = 10 and 20 are shown, while the abstract lists x = 3, 5, 15, 20 (A-09); the arXiv listing says "5 and 15 compositions".
- Tc(0) = 8.2 K is a resistive onset (B-02); the lowering from 9.25 K is attributed to Cu without composition data (B-03); the TcJ values used for the energies in Eqs. 32-33 are the Tc(H) onsets of the Cu20wt%Nb chi figures (B-06).
- xi(2 K) = 187.5 A is not recovered from the printed formula (129 to 148 A, C-03); xi_J printed 1248 A against 1118 to 1285 A (C-04); BCS xi = 122 nm is a clean-limit estimate, 27 % off its own inputs (C-01); "21 A greater" should be 210 A (C-02); lambda and kappa are not from the samples (C-05); "very small differences" is stated without the numbers (C-06).
- rho = 1e-24 ohm cm is a literature value reported as "we found" and Eq. 20 evaluates to 5e-23 ohm, not 5e-24 (D-02); "to 90 kOe" in the abstract, whereas the transport data shown reach 10 kOe (D-06).
- "Unprecedented" without comparison with the Rosenblatt work the paper cites (E-04); R/lambda = 1.5 "typical for granular superconductors" without a source (E-08); re-entrance "typical in 2D networks" without a source or a visible instance in Figs 3-6 (F-03).
- Wrong or doubtful citations: [18] (a fuel-cell paper, G-01), [47] (surface barrier, not the Bean model, G-02), [34] for the exponential critical-state model (G-03; the source is [46]); [1] cited for Tc(Nb) = 9.25 +/- 2.02 K, not reachable (G-04); [16] DOI is a journal prefix.
- Manuscript state: placeholders ("Ref. [XX]", "figure 26"), captions "Shown in Ref. [18]" with no image, an unused reference [22], and a private note in Portuguese under "SUPPLEMENTARY MATERIAL". None of these is a judgement about the work; they limit what could be checked.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Six deep-dives were done (`04_references/`), all at abstract level or below except Ref. [16].
- **[16] (C-001, full text of the arXiv version):** supports in part. The numbers are the source's own, but D_m is printed ">" here against "<" there, and the source is itself inconsistent (abstract, histogram and Conclusion give different mean diameters). The sample used there is not stated to be one of the two samples here.
- **[18] (C-006, record only):** could not access; by its title a fuel-cell paper, cited for intrinsic granularity (G-01).
- **[23] (C-002, C-003, abstracts of two sub-entries):** could not access in full. The abstracts show the model applies to Josephson-coupled granular assemblies and that a central critical-current peak was already reported in a 3D assembly ([23e]), which weakens "unprecedented" (E-04).
- **[34] (C-004, abstract):** supports in part: two transitions from Josephson coupling in Bi2Sr2-xLaxCuO6 crystals, not the exponential critical-state model it is also cited for (G-03).
- **[46] (C-008, abstract):** supports the exponential critical-state model applied to sintered YBCO, which is where [34] was cited instead.
- **[47] (C-007, abstract):** does not support: a surface-barrier paper cited for the Bean model (G-02).
- **[1]:** not read (reference to Leiden Communications of 1911 and 1922).

## 7. Methods

Eight topics (`05_methods.md`). Sound in part: the two-step magnetization, the standard Josephson energy relation, and the mention of a residual-field correction and a Hall sensor. Gaps: the SEM statistics are not those of the measured samples and are not self-consistent; no onset criteria or uncertainties; no ac-amplitude dependence of TcJ although h_exc = 5 Oe exceeds the dc fields of 1 to 5 Oe; the resistivity does not match the stated geometry; the Hall-sensor calibration and the field during current sweeps are not shown; the interference period is not compared with an independent loop area; the model is fitted outside its range with a changed exponent; and the figures that hold the key evidence are missing. All 28 checklist items are answered there: 26 depart from standard practice and 2 cannot be told from the detail given.

## 8. What would settle the open questions

Smallest set that would resolve the Critical findings (marked *):
1. * The Ic(H) data with uncertainties on a fine field grid (a few points per Oe step per period), at two temperatures and two field orientations, with a second sample (E-01, E-02).
2. * Loop-area statistics (grain count, sizes, spacing) from SEM images of the measured samples, with scale bars (A-03, E-02, E-09).
3. * The fit of Eq. 55 within H < H1 with the unmodified exponent and independently fixed parameters, with a fit statistic (E-03, E-05, E-06, F-01).
4. The Hall-sensor calibration, the magnet residual field after the field history used, and the field measured during current sweeps (D-05).
5. ZFC and FC M(T) and chi(T) with a stated onset criterion, at several ac amplitudes and frequencies, and transport at several currents on one sample (B-01, B-02, B-06).
6. Contact scheme and tap spacing, the electric-field criterion for Ic, and the I(V) data for Cu10wt%Nb (D-03, D-04).
7. A table of every derived length with inputs and uncertainties (C-01 to C-05).
8. Correct references for [18], [34], [47] and [1] (G-01 to G-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: "three-dimensional arrays of nanometric Nb Josephson junctions" | established in part |
| B-01: a double transition in magnetization and transport | established in part |
| B-04: characteristic fields Hc1, Hc2, Hc1J, Hc2J | established in part |
| D-05: Hall-sensor calibration of the applied field | not established (cannot be evaluated; evidence not supplied) |
| E-01: central maximum, long tail and oscillations of period 24 Oe | not established (cannot be evaluated; figure not in the PDF) |
| E-02: attributed to quantum interference between coupled grains | not established |
| E-03: flux gradients destroy phase coherence and randomise the phase | not established |
| E-05: results correlated and described by an effective-medium theory | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | A "simple, robust and completely reproducible" route | 2 | Unsupported | Minor | Medium |
| A-02 | Cooling rate of about 2800 K/s | 1 | Partially Supported | Minor | Medium |
| A-03 | SEM statistics d_m, D_m and rho | 1 | Contradicted | Major | High |
| A-04 | "three-dimensional arrays of nanometric Nb Josephson junctions embedded in a normal Cu matrix" | 2 | Partially Supported | Major | Medium |
| A-05 | Regular spacing of the grains | 1 | Unsupported | Minor | Medium |
| A-06 | Defects and grain boundaries "have no impact whatsoever" | 2 | Unsupported | Minor | Medium |
| A-07 | 48-hour anneal | 1 | Contradicted | Minor | High |
| A-08 | Precipitate size and spacing in the Conclusion | 1 | Contradicted | Major | High |
| A-09 | Compositions investigated | 1 | Partially Supported | Minor | High |
| B-01 | A double transition in magnetization and transport | 2 | Partially Supported | Major | Medium |
| B-02 | Tc(0) = 8.2 K for the intragranular response | 1 | Partially Supported | Minor | Medium |
| B-03 | Reduced Tc attributed to dissolved Cu | 1 | Unsupported | Minor | Medium |
| B-04 | Characteristic fields | 2 | Partially Supported | Major | Medium |
| B-05 | Meissner response below Hc1J | 2 | Unsupported | Minor | Medium |
| B-06 | Josephson coupling energy from TcJ | 1 | Contradicted | Minor | High |
| B-07 | Combination of bulk Nb response and weakly coupled grains | 1 | Supported | none | Medium |
| B-08 | Magnetic measurement techniques | 1 | Supported | none | High |
| C-01 | BCS coherence length of about 122 nm | 1 | Partially Supported | Minor | Medium |
| C-02 | "21 A greater than" the bulk Nb value | 1 | Contradicted | Minor | High |
| C-03 | xi(2 K) = 187.5 A from Hc2 = 15 kOe | 1 | Unsupported | Minor | Medium |
| C-04 | xi_J = 1248 A for the intergranular coupling | 2 | Unsupported | Minor | Medium |
| C-05 | lambda0 = 535 A and kappa = 2.858 | 1 | Unsupported | Minor | Medium |
| C-06 | "very small differences" from pure Nb | 1 | Unsupported | Minor | Medium |
| D-01 | No granular anisotropy in the magnetotransport | 1 | Partially Supported | Minor | Medium |
| D-02 | "we found values close to rho = 1e-24 ohm cm" | 1 | Unsupported | Minor | High |
| D-03 | Maxwell mixing rule and the "Debye cubic" explanation | 1 | Unsupported | Minor | Medium |
| D-04 | Critical current densities of 406 and 152.5 A/cm^2 | 1 | Contradicted | Minor | Medium |
| D-05 | Hall-sensor calibration of the applied field | 2 | Cannot Evaluate | Major | Medium |
| D-06 | Transport "to 90 kOe" | 1 | Partially Supported | Minor | High |
| E-01 | Central maximum, long tail and oscillations of period 24 Oe | 2 | Cannot Evaluate | Major | Medium |
| E-02 | "attributed to quantum interference between coupled grains" | 3 | Unsupported | Critical | Medium |
| E-03 | Flux gradients "destroy phase coherence and randomize the phase" | 2 | Unsupported | Critical | Medium |
| E-04 | "unprecedented result for this type of arrangement" | 3 | Unsupported | Minor | Medium |
| E-05 | Results "correlated and described by an effective-medium theory" | 2 | Partially Supported | Major | Medium |
| E-06 | Agreement "without any change or mathematical adjustment" | 2 | Contradicted | Minor | Medium |
| E-07 | "The adjustment performed through equation 55 satisfactorily follows" the data | 2 | Cannot Evaluate | Major | Medium |
| E-08 | R/lambda approx 1.5 "typical for granular superconductors" | 1 | Unsupported | Minor | Medium |
| E-09 | "excellent agreement" with the SEM distance | 2 | Unsupported | Major | Medium |
| F-01 | The model of Ref. [23] "quite complete" and tested | 2 | Partially Supported | Minor | Low |
| F-02 | Josephson coupling energy E_J = Phi0 I_J / 2 pi | 1 | Supported | none | Medium |
| F-03 | Re-entrance "typical in 2D networks" | 1 | Unsupported | Minor | Medium |
| G-01 | Intrinsic granularity in layered perovskites [18] | 1 | Unsupported | Minor | Medium |
| G-02 | The Bean model [47] | 1 | Unsupported | Minor | High |
| G-03 | The exponential critical-state model (MEEC) [34] | 1 | Unsupported | Minor | Medium |
| G-04 | Critical temperature of Nb from [1] | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. L. de Almeida, J. A. Aguiar, C. A. C. Passos, "Investigating the Cocoon Effect in niobium-copper alloy", arXiv:2309.06385 (paper's Ref. [16]) | full text | confirmed |
| C-002 | J. Rosenblatt, "Coherent and paracoherent states in Josephson-coupled granular superconductors", Rev. Phys. Appl. 9, 217 (1974), doi:10.1051/rphysap:0197400901021700 (Ref. [23c]) | abstract | confirmed (abstract only) |
| C-003 | J. Rosenblatt, P. Peyral, A. Raboutou, "Critical currents and penetration depth of a randomly oriented three-dimensional assembly of point contacts", AIP Conf. Proc. 58, 273 (1980), doi:10.1063/1.32153 (Ref. [23e]) | abstract | confirmed (abstract only) |
| C-004 | H. H. Wen et al., Phys. Rev. Lett. 82, 410 (1999), doi:10.1103/PhysRevLett.82.410 (Ref. [34]) | abstract | confirmed (abstract only) |
| C-005 | de Lima et al., "Josephson coupling between superconducting clusters in Bi2Sr2CaCu2O8+delta crystals", Europhys. Lett. 51, 174 (2000), doi:10.1209/epl/i2000-00528-3 (Ref. [35]) | abstract | confirmed (abstract only) |
| C-006 | Kulkarni et al., "Mixed ionic electronic conducting perovskite anode for direct carbon fuel cells", Int. J. Hydrogen Energy 37, 19092 (2012), doi:10.1016/j.ijhydene.2012.09.141 (Ref. [18]) | metadata only | unverified (title and record only; G-01 rests on the title) |
| C-007 | C. P. Bean, J. D. Livingston, "Surface Barrier in Type-II Superconductors", Phys. Rev. Lett. 12, 14 (1964), doi:10.1103/PhysRevLett.12.14 (Ref. [47]) | abstract | confirmed (abstract only) |
| C-008 | F. M. Araujo-Moreira, W. A. Ortiz, O. F. de Lima, "Exponential critical state model applied to ac susceptibility data for the superconductor YBa2Cu3O7-delta", J. Appl. Phys. 80, 3390 (1996), doi:10.1063/1.363204 (Ref. [46]) | abstract | confirmed (abstract only) |
| C-009 | Blatter et al., Rev. Mod. Phys. 66, 1125 (1994), doi:10.1103/revmodphys.66.1125 (Ref. [39]) | abstract | unverified (abstract does not mention Nb; the 470 A value is the paper's own Table 2) |
| C-010 | C. P. Bean, "Magnetization of Hard Superconductors", Phys. Rev. Lett. 8, 250 (1962), doi:10.1103/PhysRevLett.8.250 | metadata only | unverified (recall) |
| C-011 | D.-X. Chen, R. B. Goldfarb, J. Appl. Phys. 66, 2489 (1989), doi:10.1063/1.344261 (Ref. [45]) | abstract | unverified (checklist benchmark only) |
| C-012 | V. Ambegaokar, A. Baratoff, Phys. Rev. Lett. 10, 486 (1963), doi:10.1103/PhysRevLett.10.486 | metadata only | unverified (recall; F-02) |
| C-013 | IEC 61788-3 (critical current of wire) | none | unverified (checklist P-25) |
| C-014 | Quantum Design application notes on PPMS low-field use | none | unverified (checklist P-28) |

Statements that rest on unverified sources: G-01 (title of C-006 only), G-02's identification of Bean 1962 as the proper source (C-010, recall), F-02 (C-012, recall), C-05 and C-06 for the table value of 470 A (C-009 and the paper's own Table 2), and the checklist benchmarks P-25, P-26 and P-28. No Contradicted verdict and no Critical severity rests on an unverified source: E-02 and E-03 rest on locations in the paper and on C-001 (full text) and C-003 (abstract).

## Appendix C: Limits of this review

- No supplementary material was supplied. The paper points to it for the Hall-sensor calibration and other data; the manuscript's own "SUPPLEMENTARY MATERIAL" section holds a private note, not data.
- The PDF has no figure after Fig. 18. The Ic(H) diagram, its inset, the Cu20wt%Nb H x T diagram and the model-comparison figure cited as "Ref. [XX]" and "figure 26" could not be examined, so E-01 and E-07 are Cannot Evaluate. No SEM image is in the paper.
- Values read from figures are by eye, with uncertainties of the order stated in the claim blocks (for example, Hc features +/-50 Oe). All recomputations (packing density, loop areas and periods, xi, resistivity, Jc) are my own and use the printed inputs.
- References were read at abstract level or from records only, except Ref. [16] (arXiv full text). The SSRN and HAL hosts were blocked, so the SSRN version of [16] and the full text of [23c] were not reached. Refs [1], [23] main entry, [38], [42] and other cited works were not read. Statements marked "recalled" (for example Bean 1962, the Cu phonon resistivity law, instrument residual fields, standard Ic criteria) were not opened or verified in this run.
- Phases 0 to 6 were run by one model in a single context, with no sub-agents. Phase 7 was done by a separate agent (same model and effort) and is logged in `07_verification.md`; `claims.json` and `citations.json` were built in that phase. Citation verification is `partial` because the publisher withholds the abstract of C-006, C-009's table was not reached and several recalled sources were not opened.
- The review records the date of start as 2026-12-16; the clock passed midnight UTC during the run.
- The method run is the v0.2 development copy at commit 90b5089; the review was part of a controlled comparison test of the method and used no information from other reviews of this paper.
