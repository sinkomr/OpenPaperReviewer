# Review of "Correlating orbital order and photovoltaic effect in Layered Ruddlesden-Popper Pr0.5Ca1.5MnO4 and PrCa2Mn2O7"

| | |
|---|---|
| Paper | arXiv:2611.17985v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports epitaxial PrCa2Mn2O7 films (n=2) and compares their structure, order, transport, optics and junction photovoltage with Pr0.5Ca1.5MnO4 films (n=1). Growth of oriented n=2 films with n=3 intergrowths is shown, weak temperature-dependent diffraction features appear below about 320 K, and both junctions show a photovoltage. The explanatory chain is much weaker than the wording: the attribution of the lower order temperature and coherence to stacking faults is not tested (F-02), the in-plane strain is not resolved within the quoted errors (A-04, A-05), and the link between order and photovoltage rests on curves that an ordinary diode would also produce (E-04). The single most important reason is that no experiment varies one suspected cause while holding the others fixed.

**In plain language.** The team made a new thin film and saw signs of an ordered electron pattern and a light-generated voltage. They suggest that crystal defects weaken the order and that even weak order is enough for the voltage. The measurements fit that story but do not rule out simpler ones. Some statements in the text also do not match the paper's own graphs.

## 2. What the paper establishes

- Oriented, epitaxial n=2 films with the bilayer stacking (A-01, A-02).
- A c-axis resistivity about 100 times the in-plane value (C-01).
- A DFT orbital-energy separation that matches the absorption band near 1.35 eV in scale (D-03).
- Satellite intensity reaching background near 270 K and 320 K, within a 26 K step (B-02).
- Similar temperature slopes of the open-circuit voltage in the three materials (E-03).
- In narrower form: n=3 intergrowths occur (A-03); diffuse intensity disappears on heating (B-01); both junctions give a photovoltage with similar trends, matching at ≤1.6 eV (E-02).

Done well: film composition is reported with uncertainties; both transport axes are measured; cut-off filters exclude band-gap excitation of the substrate.

## 3. Main problems

### 3.1 Critical

#### I-1: The structural cause of the weaker order is not tested (F-02)

The abstract says the faults' enhanced density "seems to be the origin" for the reduced Tc and coherence. The argument is elimination: point defects are assumed equal because growth was similar (F-03). The two films differ in n, composition, strain and perhaps oxygen content, and the paper gives the same 320 K for the n=1 film, so the Tc reduction is only relative to n=2 single crystals. The wording is hedged; the severity reflects that no narrower causal form is supported. Resolution: n=2 films with different measured fault densities.

### 3.2 Major

#### I-2: Strain state and the role of faults in relaxing it (A-04, A-05, F-01)

Table II quotes b_f,i = 5.469±0.095 Å and c_f,i = 19.201±0.512 Å, that is ±1.7% and ±2.7%, against claimed strains of 0.3% and 0.01% and a full in-plane mismatch of 1.25%. The degree of relaxation is therefore not shown (the errors may be misprinted). The near-bulk out-of-plane value does suggest the 300 nm film is not fully strained. The structure was measured on a 300 nm film, the devices are 100 nm. Table I gives (Pr+Ca)/Mn = 1.43 instead of 1.50, which by itself favours n=3 intergrowths (about 45±20% of Mn in n=3 blocks if the whole deficit sat there; a calculation from Table I, not a measurement).

#### I-3: Fault density comparison is not available (A-07)

"One per ≈10 nm" is quoted for n=1 from ref 26; no n=2 number is in the text and the figure is in the missing supplement (verdict: Cannot Evaluate).

#### I-4: Identification and coherence of the order (B-01, B-03, B-05)

Fig. 5 shows temperature-dependent features at roughly half the spacing to the first reflections, much broader than the Bragg spots, so short coherence is visible. They appear only around the direct beam, where satellites from a lattice displacement should be weakest (reviewer's judgement), and no indices, scale bar or modulation vector are given. No width is measured and no single-crystal or n=1 pattern is shown. Absence of signal above 320 K does not separate suppression of the upper transition from a signal below detection.

#### I-5: Photovoltaic comparison and its interpretation (E-02, E-04, E-05)

At 2 eV, Fig. 12 shows n=1 above n=2 by about 0.03-0.05 V from 200 to 320 K (0.095 against 0.045 V at 300 K), so "no significant differences" holds only at 1.6 eV. The scans used different rates. Uoc rises smoothly, no onset criterion is defined, and Uoc ≈ (nkT/q) ln(Jsc/J0+1) with thermally activated J0 gives a similar fall with temperature without any ordering. That a weak order "is sufficient" is not tested by a disordered control.

## 4. Minor and cosmetic points

- E-01: the n=2 "dark" curves (Fig. 11a) do not pass through the origin at 150-200 K (about −2.6×10⁻⁸ A at 0 V and zero near +0.30 V at 150 K; 15-19% of the illuminated current). The text does not mention it; the low-temperature Uoc needs a caveat, the conclusions near 320 K do not depend on it.
- B-02: the disappearance temperatures carry no error bars and rest on 26 K steps.
- C-02: "higher resistance" for n=2 along a/b reverses below about 185 K in Fig. 7a.
- C-04: c-axis activation energies differ by up to 20-25 meV near 240-260 K, not about 10 meV.
- C-03, C-05: the a/b hump assignment and c-axis tunnelling are not tested.
- A-03, A-06: fault dominance and the plastic-zone reading of AFM ridges are not shown.
- B-04: twinning is not separated from intrinsic two-modulation phases.
- C-06: post-annealing data are only in the supplement.
- D-01: the printed absorption formula T/(1−R²) does not evidently follow from the (1−R)² expression in the abstract of the cited work. D-02: the spectra differ by about 30% in places.
- E-06, E-07: hysteresis origin and spectral isolation are stated more firmly than shown.
- E-08: the x=0.5 onset is cited to a study of x=0.36; the x=0.5 data have no stated source.
- F-03: equal point-defect density is assumed.
- Wording: TCO1/TCO2 labels swap between p2 and p21; all supplementary pointers print "S.??"; refs 21 and 43 are one work; Table IV cites [21] and [28] for the same values; Fig. 3 caption gives STO [110] for an in-plane direction; the abstract's "reduced Tc = 320 K … in comparison to Pr0.5Ca1.5MnO4" reads as if n=1 were higher, though it is also given as 320 K.

## 6. References

The abstract of ref 36 gives an exact formula from which the printed one does not evidently follow; ref 40 studied x=0.36, not 0.5; refs 45 and 30 support their sentences only in part (30 is theory on vanadates). Refs 4, 26 and 27 were read only as abstracts, which do not settle the uses that matter; ref 29 was not read. The transition temperature of 370 K was not confirmed in any opened source.

## 7. Methods

Sound: composition with errors, two transport axes, substrate-gap filtering, a temperature series for diffraction. Gaps: strain precision, unindexed diffraction, undocumented Ea(T), absorption inversion, scan conditions and replication for devices, and the missing supplement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) n=2 films with different measured fault densities and composition, with order temperature and satellite width.

Then: (2) dark zero check and scan-rate and direction series on both junctions; (3) several devices each at one protocol; (4) reciprocal-space maps on 100 nm films; (5) indexed SAED with q and widths, including around higher reflections; (6) a junction with a non-ordering absorber and measured dark saturation current; (7) the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: epitaxial n=2 growth | established |
| A-05: film mostly relaxed | established in part |
| A-07: more faults than n=1 | not established |
| B-01: charge/orbital order | established in part |
| B-02: disappears near 320 K | established |
| B-03: reduced coherence | established in part |
| B-05: onset reduced from single crystals | established in part |
| E-02: comparable Uoc | established in part |
| E-04: onset follows Tc | established in part |
| E-05: weak order suffices | established in part |
| F-01: faults relax strain | established in part |
| F-02: faults cause weaker order | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial growth | 2 | Supported | none | High |
| A-02 | Bilayer structure and cation order | 1 | Supported | none | Medium |
| A-03 | n=3 faults are the dominant planar defect | 2 | Partially Supported | Minor | Medium |
| A-04 | Film strain values | 2 | Unsupported | Major | High |
| A-05 | Film is relaxed | 2 | Partially Supported | Major | Medium |
| A-06 | AFM ridges are plastic zones | 2 | Unsupported | Minor | Medium |
| A-07 | Higher fault density than n=1 | 2 | Cannot Evaluate | Major | High |
| B-01 | Charge/orbital order present | 2 | Partially Supported | Major | Medium |
| B-02 | Onset at 320 K | 2 | Supported | none | Medium |
| B-03 | Reduced coherence length | 2 | Partially Supported | Major | Medium |
| B-04 | Two directions from twinning | 2 | Unsupported | Minor | Medium |
| B-05 | Onset reduced from single crystals | 2 | Partially Supported | Major | Medium |
| C-01 | Resistivity anisotropy | 1 | Supported | none | High |
| C-02 | Higher resistivity in n=2 | 1 | Contradicted | Minor | High |
| C-03 | a/b activation energy signature | 2 | Partially Supported | Minor | Medium |
| C-04 | c-axis activation energies | 1 | Partially Supported | Minor | High |
| C-05 | c-axis tunnelling | 2 | Unsupported | Minor | Medium |
| C-06 | Post-annealing has little effect | 1 | Cannot Evaluate | Minor | High |
| D-01 | Absorption coefficient method | 1 | Partially Supported | Minor | Medium |
| D-02 | Similar absorption in both | 1 | Partially Supported | Minor | High |
| D-03 | DFT matches peak B | 1 | Supported | none | Medium |
| E-01 | Dark diode behaviour | 1 | Partially Supported | Minor | High |
| E-02 | Comparable Uoc(T) | 2 | Partially Supported | Major | High |
| E-03 | Similar slopes | 1 | Supported | none | High |
| E-04 | Uoc onset follows ordering temperature | 3 | Partially Supported | Major | Medium |
| E-05 | Weak order suffices | 3 | Partially Supported | Major | Medium |
| E-06 | Hysteresis origin | 2 | Unsupported | Minor | Medium |
| E-07 | Filters isolate intraband excitation | 2 | Partially Supported | Minor | Medium |
| E-08 | PCMO(x=0.5) onset below 250 K | 1 | Partially Supported | Minor | Medium |
| F-01 | Faults relax misfit strain | 2 | Partially Supported | Major | Medium |
| F-02 | Faults cause reduced Tc and coherence | 3 | Unsupported | Critical | Medium |
| F-03 | Similar point defects | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Prellier et al., Stress-induced metallic behavior under magnetic field in Pr1-xCaxMnO3 (x=0.5 and 0.4) thin films, J. Appl. Phys. 89, 6612 (2001) | full_text | confirmed |
| C-002 | Kressdorf et al., Room-temperature hot-polaron photovoltaics in the charge-ordered state of a layered perovskite oxide heterojunction, Phys. Rev. Applied 14, 054006 (2020) | abstract | confirmed |
| C-003 | Flathmann et al., Relationship between structure and charge/orbital order in epitaxial single layer Ruddlesden-Popper manganite thin films, APL Materials 12, 061112 (2024) | abstract | confirmed |
| C-004 | Dehning et al., Anisotropic colossal electro-resistance effect in epitaxial layered Pr0.5Ca1.5MnO4 films, Appl. Phys. Lett. 127, 161902 (2025) | abstract | confirmed |
| C-005 | Look and Leach, On the accurate determination of absorption coefficient from reflectance and transmittance measurements: application to Fe-doped GaN, J. Vac. Sci. Technol. B 34, 04J105 (2016) | abstract | corrected |
| C-006 | Saucke et al., Polaron absorption for photovoltaic energy conversion in a manganite-titanate pn heterojunction, Phys. Rev. B 85, 165315 (2012) | abstract | confirmed |
| C-007 | Deng et al., Chemical pressure effects on crystal and magnetic structures of bilayer manganites PrA2Mn2O7 (A=Sr or Ca), J. Appl. Phys. 119, 214102 (2016) | abstract | confirmed |
| C-008 | Ramadan et al., Simulation studies of the phase stability of the Ruddlesden-Popper phases, J. Am. Ceram. Soc. 96, 2316 (2013) | abstract | confirmed |
| C-009 | Avella et al., Defect-induced orbital polarization and collapse of orbital order in doped vanadium perovskites, Phys. Rev. Lett. 122, 127206 (2019) | full_text | confirmed |
| C-010 | He et al., Microstructure of bilayer manganite PrCa2Mn2O7 showing charge/orbital ordering, Appl. Phys. Lett. 102 (2013) | abstract | confirmed |
| C-011 | Li et al., A checkerboard orbital-stripe phase and charge ordering transitions in Pr(SrxCa2-x)Mn2O7, EPL 86, 67010 (2009) | abstract | corrected |
| C-012 | Mathieu et al., Coexistence of long-ranged charge and orbital order and spin-glass state in single-layered manganites with weak quenched disorder, EPL 80, 37001 (2007) | full_text | confirmed |
| C-013 | Kressdorf et al., Scaling behavior in the spectral and power density dependent photovoltaic response of hot polaronic heterojunctions, Adv. Energy Mater. 14, 2401189 (2024) | abstract | confirmed |
| C-014 | Kressdorf et al., Orbital-order phase transition in Pr1-xCaxMnO3 probed by photovoltaics, Phys. Rev. B 103, 235122 (2021) | full_text | confirmed |
| C-015 | JCGM 100:2008, Evaluation of measurement data: Guide to the expression of uncertainty in measurement | abstract | corrected |
| C-016 | Tokunaga et al., Versatile and competing spin-charge-orbital orders in the bilayered manganite system Pr(Sr1-yCay)2Mn2O7, Phys. Rev. B 77, 064428 (2008) | abstract | confirmed |
| C-017 | He et al., 90 degree rotation of orbital stripes in bilayer manganite PrCa2Mn2O7 studied by in situ transmission electron microscopy, J. Solid State Chem. 200, 287 (2013) | metadata | unverified |

## Appendix C: Limits of this review

The supplementary material was not available: it is not in the PDF, arXiv has no ancillary files, and the data repository host was not reachable under this session's network policy. Refs 4, 6, 7, 11, 15, 25, 26, 27, 36, 38 and 40 were read as abstracts only; ref 29 not at all; only the abstract of the uncertainty guide (C-015) was read, its host not being reachable. Values from plots carry the stated reading uncertainties. The DFT was not rechecked. No person has checked this review.
