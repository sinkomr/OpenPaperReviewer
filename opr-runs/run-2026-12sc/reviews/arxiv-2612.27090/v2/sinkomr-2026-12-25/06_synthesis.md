# Review of "Bulk superconducting gap and pair-breaking excitation in bilayer nickelates"

| | |
|---|---|
| Paper | arXiv:2612.27090 v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-25 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports electronic Raman scattering on La2SmNi2O7 under about 21 GPa. A broad peak near 23-25 meV appears on cooling at high pressure and not at 0 or 8.7 GPa, and is convincingly read as superconducting pair breaking. The stronger conclusions are less secure. That the peak sets in at the 60 K diamagnetic transition, and not higher, rests on a nominal cell temperature with no laser-heating estimate and on transition temperatures measured on other crystals. That most of the sample pairs only there is not measured. That the gap sits mainly on one Fermi-surface sheet depends on the chosen s± model: the paper's own on-site s state with nearly equal gaps on all sheets also gives coincident A1g and B1g peaks and weak B2g, and is set aside mainly by a lineshape that is not fitted to the data.

**In plain language.** The experiment very probably sees electron pairs being broken by light in this nickelate. It does not yet pin down the temperature at which most of the material forms pairs, or which groups of electrons pair most strongly.

## 2. What the paper establishes

- The room-temperature phonons of the low-pressure structure disappear by 21.7 GPa (A-01), and a weak 150 cm−1 feature exists even at 295 K (A-02).
- A broad temperature-dependent feature appears only at high pressure (A-07) and grows on cooling (B-01), with raw spectra shown and a low-pressure null.
- Its energy is 23-25 meV, about twice a gap near 12 meV (C-01).
- Polarization selection was tested with a phonon for the loading used (A-03), a method done well.
- The signal does not need a connected superconducting path and comes from tens of nanometres depth (A-04, A-05).
- Comparison numbers recompute (C-05, C-06), the PCAS limitations are reported as their sources give them (C-07), and the reduced energy is below those of the two comparison compounds (C-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The onset temperature, and so the 60 K assignment and the ratio, is not established (B-02, C-02, C-04)

The temperature is that of a sensor near the gasket while about 1 mW falls on a 5 µm spot, and no heating estimate is given (Methods p. 8-9). Heating would place the true onset higher; reaching 92 K would take more than 30 K of heating at the 50-60 K readings, so the sharper doubt is between 60 and 73 K. A rough estimate of 9-30 K for assumed conductivities of 10 to 3 W/(m K) shows the question matters but does not fix the size. The 60 K, 73 K and 92 K values come from Ref. 4 on other crystals [C-001]. The gap-versus-temperature points do not choose: BCS fits to four values read by eye from Fig. 4a give χ² of roughly 2, below 1 and between 1 and 2 for closing temperatures of 60, 73 and 92 K. With 73 K the ratio would be 3.7-4.0 instead of 4.4-4.8; modest coupling survives. Thermometry on the spot and a diamagnetic onset on the same loading would resolve it.

#### I-2: Nothing measures how much of the sample pairs, or excludes incoherent pairs (A-06, B-03, B-04, B-05, B-06)

The temperature series is one spot on one crystal, and the intensity is not converted to a volume fraction, although superconductivity in the related La3Ni2O7 varies on a few-µm scale [C-002]. The absence of a peak above 60 K is used to prefer heterogeneity over preformed pairs, but no detection limit is given, the claim that the peak appears without phase coherence has no support, and in underdoped cuprates the B1g pair-breaking peak fades with loss of quasiparticle coherence although a gap remains [C-006, C-007]. The paper's own final sentence leaves open whether pairing precedes phase coherence. The identification as pair breaking stands; "bulk" and "most of the sample" do not yet.

#### I-3: The single-sheet gap and the real-space sign change are model-conditional (D-06, D-07)

ED Fig. 6c shows an on-site s state with nearly equal gaps on all sheets whose A1g and B1g peaks coincide and whose B2g is weak; the paper says polarization alone does not clearly discriminate (p. 16). Its A1g peak there is slightly above B1g, unlike the data, which counts somewhat against it (screening is not computed). It is rejected for its sharp low-energy edge, shown with a 4 cm−1 broadening and never fitted to the spectra, which carry a 150 cm−1 component and background terms in that range. A parallel study of La3Ni2O7 reports gaps on several pockets [C-010]. The sign-change statement follows algebra only if the single-sheet premise holds. Fitting all states on equal terms would settle what the data select.

## 4. Minor and cosmetic points

- C-03: the gap values are compatible with BCS closing at 60 K but also at 73 or 92 K.
- D-01: the 20-25% A1g deficit depends on the decomposition and has no uncertainty.
- D-02: calculated A1g/B1g is about 0.9 against 0.75-0.80 measured; the model curves in Fig. 2h,i have a ratio near 0.82 although captioned as the curves of Fig. 2e-g.
- D-03: the peak energy is an input of the model, so agreement in energy is not a test.
- D-04: only the chosen parameter set is compared with data.
- D-05: screened A1g is not calculated for this model.
- D-08: the preference for s± rests on film results and theory as much as on the present lineshape, which the Methods say cannot discard the d-wave states; the s and s++ lineshapes are not fitted to the data.
- Methods p. 16 says B1g exceeds A1g in all five states, but ED Fig. 6c shows the s-state A1g peak slightly above B1g.
- E-01: the proposed strategy needs thermometry and a detection limit.
- The note added cites Ref. 50 without comparing its weak A1g and visible B2g with the present data.
- Supplementary Figs. 1-3 are not available.

## 6. References

Refs. 4 (abstract only), 5, 12, 13, 14 (abstract only), 25, 27, 28, 31 and 50 were opened; each contains what the review uses it for. Ref. 50 differs from this paper in which channels show pair breaking. Ref. 27 also reports suppressed pair-breaking peaks where gaps exist, which bears on I-2. Ref. 2, cited as background, has a publisher correction on record [C-014; the notice itself was not opened, so unverified]. Refs. 36, 37, 41 and the film papers other than Ref. 14 (abstract) were not read.

## 7. Methods

Sound: low-pressure null, raw spectra shown, phonon test of selection rules, disclosed model parameters and alternatives. Gaps: no spot thermometry, one temperature series, unstated background shift and free amplitudes, no fit uncertainties, alternatives not fitted, data on request only.

## 8. What would settle the open questions

1. Stokes/anti-Stokes or laser-power series at 40-70 K (smallest set for I-1, with item 2).
2. Diamagnetic onset on the measured crystals or loading.
3. Temperature series on several spots and crystals, with a stated detection limit above 60 K.
4. Equal-footing fits of s, s++ and s± states to all three channels, with screened A1g.
5. Upload of the supplementary figures, spectra and fit parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: peak at 23-25 meV, about twice the gap | established |
| B-02: emerges only near the diamagnetic onset | established in part |
| B-03: most of the sample pairs only there | established in part |
| C-02: gap belongs to the diamagnetic-onset volume | established in part |
| C-04: ratio 4.4-4.8 | established in part |
| D-06: gap mainly on one sheet | established in part |
| D-07: sign change in real space | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-pressure phase from phonons | 1 | Supported | none | High |
| A-02 | 150 cm-1 feature is not a collective mode | 1 | Supported | none | Medium |
| A-03 | Polarization selection rules hold | 2 | Supported | none | Medium |
| A-04 | Raman is a bulk-sensitive gap probe | 1 | Supported | none | Medium |
| A-05 | Signal independent of connectivity | 1 | Supported | none | Medium |
| A-06 | Signal independent of phase coherence | 2 | Partially Supported | Major | Medium |
| A-07 | Temperature dependence appears only at high pressure | 2 | Supported | none | High |
| B-01 | Peak grows below about 60 K | 2 | Supported | none | Medium |
| B-02 | Onset at the diamagnetic transition | 2 | Partially Supported | Major | Medium |
| B-03 | Most of the sample pairs only at this transition | 2 | Partially Supported | Major | Medium |
| B-04 | Heterogeneity rather than preformed pairs | 2 | Unsupported | Major | Medium |
| B-05 | Resistive onset reflects a small fraction | 2 | Partially Supported | Major | Medium |
| B-06 | Identification as pair-breaking peak of the bulk phase | 2 | Partially Supported | Major | Medium |
| C-01 | Peak energy 23-25 meV, about twice the gap | 2 | Supported | none | Medium |
| C-02 | Gap belongs to the diamagnetic-onset volume | 2 | Partially Supported | Major | Medium |
| C-03 | Gap consistent with BCS closing near diamagnetic onset | 2 | Partially Supported | Minor | Medium |
| C-04 | Ratio 4.4-4.8 and modest pairing strength | 2 | Partially Supported | Major | Medium |
| C-05 | Resistive onset would give 2.9-3.2 | 1 | Supported | none | High |
| C-06 | Film ratios span 6 to 21 | 2 | Supported | none | Medium |
| C-07 | PCAS carries a similar limitation | 1 | Supported | none | Medium |
| C-08 | Reduced peak energy compared with other families | 2 | Supported | none | Medium |
| D-01 | Polarization dependence of the peak | 2 | Partially Supported | Minor | Medium |
| D-02 | Calculation reproduces the B1g/A1g ratio | 2 | Partially Supported | Minor | Medium |
| D-03 | Peak sits near twice the largest beta gap | 2 | Partially Supported | Minor | Medium |
| D-04 | Delta prime 1 gives the closest lineshape | 2 | Unsupported | Minor | Medium |
| D-05 | Weak screening of the A1g response | 2 | Partially Supported | Minor | Medium |
| D-06 | Gap resides mainly on one sheet | 2 | Partially Supported | Major | Medium |
| D-07 | Sign change in real space | 3 | Partially Supported | Major | Medium |
| D-08 | s± is most consistent | 2 | Partially Supported | Minor | Medium |
| E-01 | Strategy for other superconductors | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li, F. et al., Bulk superconductivity up to 96 K in pressurized nickelate single crystals, Nature 649, 871-878 (2026), doi:10.1038/s41586-025-09954-4 (https://doi.org/10.1038/s41586-025-09954-4; abstract read through Europe PMC) | abstract | confirmed |
| C-002 | Mandyam, S. V. et al., Uncovering origins of heterogeneous superconductivity in La3Ni2O7, Nature 651, 54-60 (2026), doi:10.1038/s41586-025-10095-x (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12960231/fullTextXML) | full_text | confirmed |
| C-003 | Guo, J. et al., Revealing superconducting gap in La3Ni2O7-δ by Andreev reflection spectroscopy under high pressure, Nat. Commun. 16, 10838 (2025), doi:10.1038/s41467-025-65865-y (https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12672831/fullTextXML) | full_text | confirmed |
| C-004 | Cao, Z.-Y. et al., Direct observation of d-wave superconducting gap symmetry in pressurized La3Ni2O7-δ single crystals (2025), arXiv:2509.12606 (https://arxiv.org/abs/2509.12606) | full_text | confirmed |
| C-005 | Inosov, D. S. et al., Crossover from weak to strong pairing in unconventional superconductors, Phys. Rev. B 83, 214520 (2011), doi:10.1103/PhysRevB.83.214520 (https://arxiv.org/abs/1012.4041) | full_text | confirmed |
| C-006 | Devereaux, T. P. & Hackl, R., Inelastic light scattering from correlated electrons, Rev. Mod. Phys. 79, 175-233 (2007), doi:10.1103/RevModPhys.79.175 (https://arxiv.org/abs/cond-mat/0607554) | full_text | confirmed |
| C-007 | Sacuto, A. et al., Electronic Raman scattering in copper oxide superconductors: understanding the phase diagram (2011), arXiv:1103.5675 (https://arxiv.org/abs/1103.5675) | full_text | confirmed |
| C-008 | Bejas, M. et al., Raman response in superconducting multiorbital systems with application to nickelates, Phys. Rev. B 113, 144504 (2026), doi:10.1103/mvc9-3dhq (https://arxiv.org/abs/2604.11997) | full_text | confirmed |
| C-009 | Jiang, K.-Y. et al., Theory of pressure dependence of superconductivity in bilayer nickelate La3Ni2O7 (2024), arXiv:2409.17861 (https://arxiv.org/abs/2409.17861) | full_text | confirmed |
| C-010 | Zhang, H. et al., Competing magnetism and weakly anisotropic superconductivity in pressurized single-crystal La3Ni2O7 (2026), arXiv:2611.39741 (https://arxiv.org/abs/2611.39741) | full_text | confirmed |
| C-011 | Michon, B. et al., Metallic crossover through the tilt-free transition in La3Ni2O7 at high pressure and temperature (2026), arXiv:2605.01651 (https://arxiv.org/abs/2605.01651) | full_text | confirmed |
| C-012 | Shen, J. et al., Nodeless superconducting gap and electron-boson coupling in (La,Pr,Sm)3Ni2O7 films, Science 392, 1396-1400 (2026), doi:10.1126/science.adw8329 (https://doi.org/10.1126/science.adw8329; abstract read through Europe PMC) | abstract | confirmed |
| C-013 | Li, F. et al., preprint version 1 of Ref. 4, arXiv:2501.14584v1 | abstract | corrected |
| C-014 | Author Correction to Ko, E. K. et al. (Ref. 2), Nature (2026), doi:10.1038/s41586-026-10335-8 | metadata | unverified |

## Appendix C: Limits of this review

Supplementary Figs. 1-3 were not available. Raw data were not available. Plot values were read by eye from rendered figures, and the BCS fits use four such values. The laser-heating estimate uses assumed thermal conductivity and absorption. Ref. 4 was read as an abstract only. Most background references were not checked. The publisher correction to Ref. 2 was confirmed only as a bibliographic record (publisher page unavailable), so citation verification is partial. Ref. 31 and Ref. 27 were read as arXiv versions.
