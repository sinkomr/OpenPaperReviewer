# Review of "Ferroelectric--Superconducting Interaction in Epitaxial YBa2Cu3O7-δ/BaTiO3 Films"

| | |
|---|---|
| Paper | arXiv:2607.11003, version v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows YBa2Cu3O7−δ (YBCO) films, BaTiO3 (BTO) films and a YBCO/BTO/YBCO trilayer, and reports that the trilayer superconducts at a lower temperature than a single YBCO film (about 75 K by resistance and 55 K by magnetisation, against about 86 K). That observation is shown. Its cause is not. No measurement changes the ferroelectric polarisation or compares against a non-ferroelectric spacer, so ferroelectric–superconducting coupling is not established (E-13). The explanation through percolation and grain decoupling is not tested (E-03), and several derived statements conflict with the paper's own figures or with published YBCO data: the oxygen deficiency of about 0.45, the neutron-reflectometry layer values and the roughness argument.

**In plain language.** Stacking a ferroelectric layer with a superconductor made the superconductor work only at lower temperatures. The paper reads this as the two interacting electrically. But making the extra layers may simply have damaged the superconductor or changed its oxygen content, and the experiments cannot tell these apart.

## 2. What the paper establishes

- A single PLD YBCO film on SrTiO3 with a resistive transition near 86 K and diamagnetism setting in near 86 K (D-01, D-03, D-07, E-09), with metallic normal-state resistance (D-04).
- A trilayer whose resistive and magnetic transitions are both well below those of the single film, and differ strongly from each other (D-05, D-08). For that reason more than one probe is worth using (E-15).
- Hysteretic PFM loops with phase reversal at room temperature for BTO on Nb:SrTiO3 and on YBCO, with a wider loop on YBCO (B-02, B-04).
- c-axis oriented growth seen by XRD, and a layered trilayer seen by neutron reflectometry (parts of A-03, C-01). Using a reference film, two superconducting probes and a depth-sensitive neutron measurement is a sound design.
- The quoted earlier YBCO/BTO values match the abstract of the cited work (F-06).
- The YBCO c parameter in the trilayer is reported as about 11.71 Å, without uncertainty (A-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Ferroelectric–superconducting coupling is not shown (E-13, F-07, F-09)

The conclusion states that the Tc suppression reveals coupling. The comparison is one trilayer against one bare film, which differ in oxygen and thermal history, number of growth steps, thickness and roughness as well as in the presence of BTO. Pages 8-9 propose that the polarisation changes the carrier density, but nothing measures or estimates it; the numbered causes on p. 9 (strain, oxygen loss, roughness) do not involve it, and the conclusion lists gating as future work (p. 10). Published demonstrations of such coupling move Tc by reversing the polarisation [C-002] [C-003]; [C-002] used ultrathin films, and the layers here are about 140 nm. The statements that the results reconcile earlier BTO/YBCO studies (F-07) and establish promise for tunable devices (F-09) rest on the same missing step; in the narrower sense that the materials can be stacked and merit testing, F-09 holds.

*What would resolve it:* an identically grown YBCO/SrTiO3/YBCO control, and Tc or Ic of a thin YBCO/BTO device for both polarisation states.

#### I-2: The percolation and grain-decoupling account is untested (E-03, E-05, E-07, E-14, F-08)

The only evidence is that R(T) and ZFC M(T) disagree (Figs. 4, 5). No current, field or AC-susceptibility data and no weak-link measurement is shown. Page 8 calls them curves of "the same film", but no specimen size, field orientation or current-carrying layer is given. Eq. 1 treats the ZFC moment as an integral of local susceptibility; screening currents are non-local, so it is not (E-05). The paper explains the missing screening between 68 and 55 K by a filamentary path of higher-Tc regions; this is possible but not tested against geometry, specimen or layer effects. The text also gives a percolation threshold of 0.5–0.6 in two and three dimensions, while its cited source gives about 0.3 in three [C-007], and then says a minority fraction forms the path.

*What would resolve it:* R, M and AC susceptibility on one specimen of known geometry, then on each YBCO layer separately, with field or current dependence.

### 3.2 Major

#### I-3: The oxygen deficiency of 0.45–0.5 does not fit the paper's own numbers (C-05, E-01, E-11)

XRD gives c = 11.713 Å against 11.691 Å in the single film. In YBCO crystals, 6+x = 6.45 has c = 11.763 Å, and the published c-to-doping relation gives p ≈ 0.14 at 11.713 Å, close to optimal doping [C-008]. Bulk material with δ ≈ 0.45–0.5 has Tc near 60 K, while the trilayer's resistive midpoint is 75 K. The neutron estimate uses no stated conversion, comes from a fit with an anomalous substrate value (I-4), and a 1% density change would shift it by about Δδ = 0.14. Cool-down oxygen conditions are not reported, so the abstract's "precise control of growth conditions and oxygen stoichiometry" is not shown. Some oxygen loss remains a reasonable hypothesis. The single c value could average a deficient top layer with a better bottom layer, and the difference between the two fitted SLDs does give δ ≈ 0.43 if the bottom layer is 0.1 and densities are equal; neither is shown. The comparison with crystal data assumes film c values are not offset by more than about 0.02 Å.

*What would resolve it:* report the oxygen history; anneal the trilayer in O2; measure hole doping spectroscopically.

#### I-4: The neutron-reflectometry values conflict with each other (C-02, C-07)

Fig. 3b shows a BTO layer of about 50 nm; the text says about 80 nm and the growth section 90 nm. The layer labelled STO is at about 2.85 × 10⁻⁶ Å⁻², while tabulated scattering lengths give 3.54 × 10⁻⁶ for SrTiO3 [C-015]. SLD units are printed as 10⁻⁴ Å⁻² and Å⁻². The buried roughnesses are 1.9 ± 2.8 nm (unconstrained) and 3.7 ± 0.9 nm, which the body calls moderate; "low" in the abstract holds only in part.

*What would resolve it:* a fit table with the substrate SLD fixed, χ² and parameter correlations.

#### I-5: The magnetic signal is not normalised and the layers are not resolved (D-06, D-09)

The trilayer's moment at about 10 K is about 60 times smaller than the single film's on the printed axes, despite roughly twice the YBCO thickness. Area, field orientation and volume are not given, and the axis labelled magnetisation is in A cm², a unit of moment. A smaller measured moment is shown; a lower susceptibility is not. Neither probe separates the two YBCO layers, and no electrostatic effect was tested.

*What would resolve it:* equal-area specimens, stated orientation, 4πχ, and layer-selective transport.

#### I-6: Ferroelectricity and epitaxial quality are shown more narrowly than stated (B-01, F-10)

PFM was done at room temperature on BTO/Nb:SrTiO3 and a BTO/YBCO bilayer (the abstract's "heterostructured" film), not on the trilayer used for superconductivity, and loops alone do not exclude charge or electrostatic effects [C-013]. BTO is a known ferroelectric, so switching is likely; the gap is in what was demonstrated here. XRD shows c-axis orientation only.

*What would resolve it:* written and retained domains on the relevant stack, and off-specular XRD.

## 4. Minor and cosmetic points

- A-01: cool-down oxygen conditions are not given, so "precise control" is not shown.
- A-02: no optimisation data. A-04: θ-2θ cannot bound interdiffusion. A-05: the c shift is not uniquely strain.
- A-06: c(BTO) = 4.03 Å is below the paper's bulk 4.04 Å, so it does not indicate compression.
- A-08: "200 nm" scale bars imply images about 0.8 µm wide, while the caption says 2 µm. A-09: AFM does not test epitaxy.
- B-03: the reference loop switches near −0.4 and +1.0 V. B-05: amplitudes in a.u. and pm cannot be compared. B-06: no XRD of the bilayer; the cited source [C-009] does not make the argument.
- C-01, C-03, C-04, C-06, C-08: NR does not show epitaxy; fringes are resolved to about 0.033 Å⁻¹; 4.63 × 10⁻⁶ corresponds to δ ≈ 0.24; one roughness is unconstrained.
- D-02: the visible transition width is about 6 K from zero to onset.
- E-02, E-06, E-10: attributions and bounds asserted without data; Eq. 2 was not found in the cited source [C-010].
- E-04: percolation threshold (see I-2). E-08: the 20 K "width" is the separation between the two probes, not a width.
- E-12: a roughness of about 1 nm cannot take a YBCO layer about 140 nm thick across a coherence length of nanometres; ξN is not defined.
- F-01: ferroelectric Tc modulation has been reported [C-002] [C-003]. F-02: reference 40 reports a Tc enhancement [C-001].
- F-03: La0.7Sr0.3MnO3 is a ferromagnet [C-004]. F-04: references 6 and 7 do not support the statements [C-005] [C-006].
- F-05: bulk BiFeO3 (3.96 Å) is closer to YBCO than BTO is [C-009].
- Also: empty parentheses after "top YBCO" (p. 6); Fig. 4 is labelled resistivity in ohm; its "75 K" and "86 K" arrows point at the extrapolation intersections, which read about 79 and 89 K.

## 6. References

Supports in part: 13 (values in the abstract), 31 (general Tc–c trend), 33 (percolation, but with a different 3D threshold). Does not support: 6, 10, 23, 36, 37, 7, and 40 for the way it bears on the novelty statement. Could not access or not settled by the abstract: 29, 32, 38. Reference 36 concerns LaNiO3–BaTiO3 superlattices and contains no YBCO, although it is cited for electrostatic modulation in YBCO [C-012]. References 5 and 8 support the existence of theoretical coupling mechanisms [C-016] [C-017]. References 9 and 12 report ferroelectric/YBCO structures but their abstracts report no polarisation-driven change of superconductivity [C-018] [C-019].

## 7. Methods

- Growth: temperatures and pressures given; cool-down oxygenation missing.
- XRD and AFM: adequate for c-axis orientation and morphology; no in-plane data; AFM scales conflict.
- PFM: a useful Nb:SrTiO3 reference; no controls against non-ferroelectric signals; room temperature only.
- Neutron reflectometry: the right tool for buried interfaces; model and fit not reported and values inconsistent.
- Transport and magnetisation: two probes and a reference film are a strength; geometry, the pieces measured, normalisation and Tc definitions are missing.
- Controls and availability: one sample of each, no control for the claimed cause, no data statement.

## 8. What would settle the open questions

The first three form the smallest set that addresses the Critical findings.

1. A YBCO/SrTiO3/YBCO trilayer grown with the same sequence.
2. Polarisation switching on a thin YBCO/BTO device with Tc or Ic for both states.
3. R(T), M(T) and AC susceptibility on the same specimens with known geometry, layer by layer.
4. An O2 anneal of the trilayer and a spectroscopic doping measurement.
5. Cross-sectional STEM-EELS and a fully reported neutron fit.
6. Written-domain PFM with retention on the measured stack.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: PFM switching | established in part |
| C-07: low buried-interface roughness | established in part |
| D-01: single-film resistive Tc | established |
| D-03: single-film magnetic Tc | established |
| D-05: lower Tc in the trilayer | established |
| D-06: lower susceptibility | established in part |
| E-03: percolation and grain decoupling | not established |
| E-13: ferroelectric-superconducting coupling | not established |
| E-15: need for several probes | established |
| F-09: promise for devices | established in part |
| F-10: integration and quality | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | control of growth and oxygen | 1 | Unsupported | Minor | High |
| A-02 | optimised parameters | 1 | Unsupported | Minor | High |
| A-03 | c-axis orientation and epitaxy | 1 | Partially Supported | Minor | High |
| A-04 | no secondary phases | 1 | Partially Supported | Minor | High |
| A-05 | strain from YBCO c parameter | 1 | Unsupported | Minor | Medium |
| A-06 | BTO strain | 1 | Contradicted | Minor | High |
| A-07 | YBCO c in the trilayer | 2 | Supported | none | Low |
| A-08 | AFM roughness values | 1 | Partially Supported | Minor | High |
| A-09 | AFM supports epitaxy | 1 | Unsupported | Minor | High |
| B-01 | PFM switching | 1 | Partially Supported | Major | Medium |
| B-02 | phase reversal and butterfly loops | 1 | Supported | none | High |
| B-03 | switching bias | 1 | Partially Supported | Cosmetic | High |
| B-04 | higher coercive voltage | 1 | Supported | none | High |
| B-05 | reduced amplitude | 1 | Unsupported | Minor | High |
| B-06 | cause of modified switching | 2 | Unsupported | Minor | High |
| C-01 | NR: epitaxy and sharp interfaces | 2 | Partially Supported | Minor | High |
| C-02 | NR thicknesses and SLDs | 2 | Contradicted | Major | High |
| C-03 | Kiessig fringes and surface roughness | 1 | Partially Supported | Minor | High |
| C-04 | bottom-layer SLD and δ | 2 | Partially Supported | Minor | Medium |
| C-05 | top-layer δ | 2 | Unsupported | Major | Medium |
| C-06 | buried roughness values | 1 | Partially Supported | Minor | High |
| C-07 | low buried-interface roughness | 1 | Partially Supported | Major | High |
| C-08 | film quality close to ideal | 1 | Unsupported | Minor | High |
| D-01 | single-film resistive Tc | 1 | Supported | none | High |
| D-02 | transition width and onset | 1 | Partially Supported | Minor | Medium |
| D-03 | single-film magnetic Tc | 1 | Supported | none | Medium |
| D-04 | metallic normal state | 1 | Supported | none | Medium |
| D-05 | lower Tc in the trilayer | 2 | Supported | none | High |
| D-06 | lower susceptibility | 2 | Partially Supported | Major | High |
| D-07 | single film: both probes agree | 1 | Supported | none | High |
| D-08 | trilayer: probes disagree | 2 | Supported | none | High |
| D-09 | both layers superconducting, partly suppressed | 2 | Partially Supported | Major | High |
| E-01 | δ from c-axis | 2 | Contradicted | Major | Medium |
| E-02 | origin of the elongation | 2 | Unsupported | Minor | High |
| E-03 | percolation and grain decoupling | 2 | Unsupported | Critical | High |
| E-04 | percolation threshold | 1 | Contradicted | Minor | High |
| E-05 | ZFC as volume average | 2 | Unsupported | Major | Medium |
| E-06 | carrier-density gap law | 2 | Unsupported | Minor | Medium |
| E-07 | Josephson weak links | 2 | Unsupported | Major | High |
| E-08 | transition width 20 K | 2 | Partially Supported | Minor | High |
| E-09 | reference film agrees in both probes | 1 | Supported | none | Medium |
| E-10 | strain contribution | 2 | Unsupported | Minor | High |
| E-11 | underdoping dominates | 2 | Unsupported | Major | Medium |
| E-12 | roughness and coherence length | 2 | Contradicted | Minor | Medium |
| E-13 | ferroelectric-superconducting coupling | 3 | Unsupported | Critical | High |
| E-14 | probes separate artefacts | 2 | Unsupported | Major | High |
| E-15 | need for several probes | 1 | Supported | none | Medium |
| F-01 | experimental evidence lacking | 2 | Contradicted | Minor | High |
| F-02 | no enhancement demonstrated | 2 | Contradicted | Minor | Medium |
| F-03 | LSMO as ferroelectric | 1 | Contradicted | Minor | High |
| F-04 | theory and size-effect citations | 1 | Unsupported | Minor | Medium |
| F-05 | lattice match advantage | 1 | Contradicted | Minor | High |
| F-06 | prior YBCO/BTO values | 1 | Supported | none | Medium |
| F-07 | reconciles prior studies | 3 | Unsupported | Major | High |
| F-08 | platform for percolative states | 2 | Unsupported | Major | High |
| F-09 | promise for devices | 2 | Partially Supported | Major | High |
| F-10 | integration and quality | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Zhang et al., Enhanced superconductivity and coexisting ferroelectricity at oxide interfaces, Nature Communications 17 (2025) | full_text | confirmed |
| C-002 | C. H. Ahn et al., Electrostatic Modulation of Superconductivity in Ultrathin GdBa2Cu3O7-x Films, Science 284, 1152 (1999) | abstract | confirmed |
| C-003 | A. Crassous et al., BiFeO3/YBa2Cu3O7-δ heterostructures for strong ferroelectric modulation of superconductivity, J. Appl. Phys. 113 (2013) | abstract | confirmed |
| C-004 | S. M. Kumawat et al., Magnetic Field Enhancement in Critical Current and Possible Triplet Superconductivity in LSMO/YBCO/LSMO Heterostructures, J. Phys. Chem. C 127, 6861 (2023) | abstract | confirmed |
| C-005 | J. Ruhman and P. A. Lee, Superconductivity at very low density: The case of strontium titanate, Phys. Rev. B 94, 224515 (2016) | full_text | confirmed |
| C-006 | P. Zolotavin and P. Guyot-Sionnest, Meissner Effect in Colloidal Pb Nanoparticles, ACS Nano 4, 5599 (2010) | abstract | confirmed |
| C-007 | D. Pelc et al., Emergence of superconductivity in the cuprates via a universal percolation process, Nat. Commun. 9 (2018) | full_text | confirmed |
| C-008 | R. Liang, D. A. Bonn and W. N. Hardy, Evaluation of CuO2 plane hole doping in YBa2Cu3O6+x single crystals, Phys. Rev. B 73, 180505 (2006) | full_text | confirmed |
| C-009 | L. Bégon-Lours et al., Factors limiting ferroelectric field-effect doping in complex oxide heterostructures, Phys. Rev. Materials 2, 084405 (2018) | full_text | confirmed |
| C-010 | A. Stangl et al., Ultra-high critical current densities of superconducting YBa2Cu3O7-δ thin films in the overdoped state, Sci. Rep. 11 (2021) | full_text | confirmed |
| C-011 | S. Hontsu et al., Formation of YBa2Cu3O7-y/BaTiO3 multistructures by pulsed laser deposition, Appl. Phys. Lett. 67, 554 (1995) | abstract | confirmed |
| C-012 | Y. Z. Wu et al., Interface control of ferroelectricity in LaNiO3-BaTiO3 superlattices, AIP Advances 4 (2014) | full_text | confirmed |
| C-013 | N. Balke et al., Differentiating Ferroelectric and Nonferroelectric Electromechanical Effects with Scanning Probe Microscopy, ACS Nano 9, 6484 (2015) | abstract | confirmed |
| C-014 | R. Arpaia et al., Probing the phase diagram of cuprates with YBa2Cu3O7-δ thin films and nanowires, Phys. Rev. Materials 2, 024804 (2018) | full_text | confirmed |
| C-015 | P. A. Kienzle, periodictable (Python package, version 2.1.0), coherent neutron scattering lengths | full_text | confirmed |
| C-016 | N. Pavlenko and F. Schwabl, Electron-polarization coupling in superconductor-ferroelectric superlattices, Appl. Phys. A 80, 217 (2005) | full_text | confirmed |
| C-017 | N. Pavlenko and F. Schwabl, Microscopic theory of superconductor-ferroelectric heterostructures: Interface charge redistribution, Phys. Rev. B 67, 094516 (2003) | abstract | confirmed |
| C-018 | Ravikant et al., Enhanced ferroelectric polarization in epitaxial superconducting-ferroelectric heterostructure for non-volatile memory cell, AIP Advances 10, 075206 (2020) | abstract | confirmed |
| C-019 | C. L. Lu et al., Superconducting gap induced barrier enhancement in a BiFeO3-based heterostructure, Appl. Phys. Lett. 97 (2010) | abstract | confirmed |
| C-020 | P. Benzi, E. Bottizzo and N. Rizzi, Oxygen determination from cell dimensions in YBCO superconductors, J. Cryst. Growth 269, 625 (2004) | metadata | unverified |
| C-021 | A. Kujur and D. Behera, DC electrical resistivity and magnetic studies in YBCO/barium titanate composite thin films, Thin Solid Films 520, 2195 (2012) | metadata | unverified |

## Appendix C: Limits of this review

- References 29 and 32 were not reached beyond their records, after publisher, OpenAlex and arXiv searches. Reference 38 was read only as an abstract.
- Preprints were read in place of published versions for several sources, including Liang et al. [C-008], on which I-3 rests.
- References 17 and 35 were not returned by the record lookup; references without a DOI were not checked.
- The NIST scattering-length page could not be reached; values come from the periodictable package [C-015].
- No raw data or supplementary material exists with the preprint. Values read from figures carry the reading uncertainties stated.
- The arXiv listing's abstract was compared with the PDF only through a summarising fetch.
- Items marked "unverified judgement" in the checklist have no checked benchmark.
