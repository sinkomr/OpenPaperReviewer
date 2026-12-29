# Review of "Photoluminescence from quaternary layered metal chalcophosphates under deep UV excitation"

| | |
|---|---|
| Paper | arXiv:2612.00303, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports deep-UV (248.6 nm) photoluminescence of CuInP2S6, AgInP2S6, AgScP2S6 and CuScP2S6 crystals, assigns the broad bands to band-edge, high-energy and defect emission, and explains their shapes by the orbitals of the trivalent cation. The spectra themselves, their dependence on composition, and a sub-linear power dependence at 2.2 eV in CuInP2S6 stand. The assignments are much weaker than stated. The single most important reason is that no control separates the recorded signal above the gap, or the signal that grows on cooling, from sources other than high-lying states of the crystal, and no measurement identifies the origin of any band. No claim is rated Critical. Several statements also disagree with the paper's own figures (peak counts, the 48 meV shift, two peak labels, and empty Sc 3d states called the HOMO).

**In plain language.** The researchers shone high-energy ultraviolet light on four layered crystals and recorded the light they gave off. The crystals glow over a wide range of colours, and the pattern differs between materials. The explanations for which part of the glow comes from where are reasonable guesses that the experiments shown do not yet test.

## 2. What the paper establishes

- Broad, structured emission bands are recorded from all four compounds at room temperature (B-01), and their shapes differ with composition, which supports a potential for tuning (F-02).
- In CuInP2S6 the signal at 2.2 eV rises sub-linearly with pulse energy (C-02); this holds for any constant offset up to 100 counts.
- On cooling CuInP2S6 the recorded intensity rises (D-01), the fitted P3 narrows by about 240 meV (D-03), and the signal near 3.5 eV grows more than that near 2.7 eV (D-05).
- Methods that serve these results: excitation well above all the gaps, averaging over at least six spots, an eight-point power series with little scatter, and a ten-temperature series with fitted position and width.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The origin of the emission above the gap is not established (B-06, B-07, D-08, D-09)

Signal extends to 4.5 eV and beyond (Figs. 2, 4b) under 4.99 eV excitation. No blank, substrate, window or empty-cell spectrum is shown, no response correction is described, and the cryostat was at only 100 mTorr, where condensation on a cold sample or window is possible (p. 3). The paper explains the high-energy components as low-probability emission from excited states, yet the fitted areas of P4-P6 are about equal to those of P2+P3. A simple estimate (relaxation in 0.1-1 ps against radiative times of order 1 ns, both general-knowledge values) would give a ratio near 1e-4 to 1e-3. The signal is not a single fixed instrumental background, since it differs between compounds and changes with temperature, so it may well come from the samples; which states emit it is open. The conclusion that the trends are "universal to the MCPs" and the high-energy peaks "intrinsic to the P2S6 framework" (D-08) rests on one trend in three materials, two of them shown only in missing supplementary figures, and a common external cause would give the same trend. Resolution: blank and reference runs, damage checks, and time-resolved PL.

#### I-2: The power-law results carry less than is drawn from them (C-01, C-03, C-04)

Fig. 4a covers one compound and two fixed energies. Digitized, a plain power law gives n = 0.72 at 2.6 eV and 0.55 at 2.2 eV. The quoted 1 and 0.7 are recovered if a constant of about 70 counts is removed first, which the paper does not state. The 2.2 eV dependence is sub-linear either way; linearity at 2.6 eV depends on the offset. The cited model allows excitonic exponents from 1 to 2 [C-001], and other channels can also be linear (general knowledge), so n = 1 does not identify excitons; a sub-linear law is consistent with defects without proving them. Resolution: stated background subtraction, fitted component areas, all compounds, and a second signature (absorption resonance, lifetime, defect-density variation).

#### I-3: The orbital explanation is asserted rather than tested (E-01, E-02, E-04)

The two In spectra resemble each other, but the two Sc spectra differ substantially (Fig. 2c-d), and growth route is not controlled. Similar shapes do not identify In 5s as the emitting level: calculation puts In 5s and S 3p at the AgInP2S6 conduction-band bottom [C-005], but Fig. 3 itself starts several components from other levels. The width difference is attributed to orbital localization with no calculation or linewidth analysis. Resolution: orbital-projected band structures with matrix elements, temperature-dependent linewidths, and several same-route batches.

#### I-4: The band-edge assignment is firmer than the evidence (B-05)

In the In compounds the envelope maximum lies above the marked gap, and the gaps themselves are loosely determined (A-03, section 4). "Band edge" for the 2.6-2.9 eV components is called tentative once (p. 4) and then stated firmly in the abstract and conclusions. Defect-assisted PL has been reported for AgInP2S6 under other excitation [C-016]. Resolution: a reliable absorption measurement and low-temperature, near-edge PL.

#### I-5: The 2.2 eV defect component is not seen in all four compounds (C-06)

The abstract places defect emission near 2.2 eV in the bands described for all four. Fig. 2b (AgInP2S6) has no component there (lowest 2.39 eV) and Fig. 2c (CuScP2S6) a barely visible one. Resolution: say for which compounds it is seen.

#### I-6: That deep-UV excitation reveals the richness is not tested (F-01)

No lower excitation energy was used on the same crystals. A preprint of earlier work on AgScP2S6 already shows two-band PL at 325 nm, near 2.60 and 2.16 eV, close to the two maxima of Fig. 2d [C-002]. Resolution: the same spots at 325 or 375 nm on the same, response-corrected system.

## 4. Minor and cosmetic points

- A-01: one reflection shows layer order, not overall crystal quality. A-02: no EDS values.
- A-03: Kubelka-Munk was applied to micro-reflectance from flat crystals, three of the four Tauc curves keep a large sub-gap signal, tangents are extrapolated a long way, and Fig. 2a marks 2.82 eV where Fig. 1d gives 2.76 eV. The values need error bars or a better absorption measurement.
- E-03: the text says empty Sc3+ 3d states constitute the HOMO levels (p. 5); Fig. 3 and p. 4 show these should be conduction (LUMO) states.
- A-04: "direct" gaps cannot be concluded from one Tauc form; the paper's ref. 27 computes an indirect gap for AgInP2S6 [C-005].
- A-05: In4/3P2S6 is not bimetallic.
- B-02: the number of Lorentzians is a fit choice. B-03: the counts 7 and 8 are swapped relative to Fig. 2c-d. B-04: needs the missing SI.
- B-08: Sc main bands are visibly narrower; intensities in arbitrary units cannot be compared. B-09: the match of Sc maxima to the gaps inherits the gap uncertainty.
- C-05, C-07, C-08: vacancy assignment, formation-energy ranking and cited power-law precedents are untested or could not be checked.
- D-02: Fig. 4c shows a 36 meV blue shift, not 48 meV. D-04: mechanisms plausible but not tested. D-06: the 3.5 and 3.9 eV peaks are P5 and P6, not P1 and P2. D-07: needs Fig. S3.
- E-05, E-07: hedged or assumed. E-06: Sc3+ has no d electrons, so the d-d analogy has no shared mechanism.
- Wording: the CuInP2S6 gap is cited to "Figure 2d" (p. 4) and peak P1 to "Figure 1a" (p. 6); Fig. 1b's caption lists AgInP2S6 twice; the pulse-energy range is 0.2-4.6 microjoule on p. 3 and 0.2-4.3 on p. 6.

## 6. References

Supports its use: ref. 30 (a defect band near 2 eV in CuInP2S6), ref. 34 (self-trapped emission in Cu-deficient CuInP2S6, abstract), and, from abstracts, refs. 36, 44 and 45. In part: ref. 13 (a band model for MPS3; abstract), ref. 27 (AgInP2S6 conduction states; it also reports an indirect gap), ref. 39 (an MnPS3 band structure, no comparison with Sc compounds), ref. 40 (d-d emission exists in Mn and Ni compounds, which does not carry to Sc3+). Could not be judged: refs. 22, 25, 26, 28, 29, 32, 33, 35, 38. In particular no opened version of refs. 22, 28, 29, 32 or 33 shows the sub-linear power dependence they are cited for; publisher versions of those were not read, so this is not a finding that they lack it.

## 7. Methods

Sound: above-gap excitation, spot averaging, full power and temperature series. Gaps: no blank or response correction for the PL; no stated offset, baseline, fit constraints or Jacobian conversion; Kubelka-Munk on a specular-type geometry; growth route differing within each cation pair; no EDS numbers; supplementary information not supplied.

## 8. What would settle the open questions

1. Blank, substrate and empty-cell spectra with identical settings, and a cooling run without sample in better vacuum. (Smallest set for I-1, with item 2.)
2. Time-resolved PL of the 3.5 eV and band-edge components, and repeated spectra to test photodamage.
3. Power series with stated background, fitted component areas, in all four compounds.
4. Absorption by transmission, ellipsometry or powder diffuse reflectance.
5. Same-route batches with controlled defect density, and orbital-projected calculations for all four.
6. PL at 325 or 375 nm on the same crystals.
7. Posting of the supplementary information and raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: broad, structured bands with several peaks | established |
| B-05: 2.6-2.9 eV peaks are band-edge emission | established in part |
| B-06: emission from high-energy states | established in part |
| C-01: band-edge emission linear in power | established in part |
| C-02: 2.2 eV emission sub-linear | established |
| C-04: sub-linearity shows lattice defects | established in part |
| C-06: defect emission near 2.2 eV | established in part |
| E-01: dominated by the trivalent cation | established in part |
| F-01: richness revealed by high-energy excitation | established in part |
| F-02: potential for tuning by cation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD and crystal quality | 1 | Partially Supported | Minor | Medium |
| A-02 | Stoichiometry | 1 | Cannot Evaluate | Minor | High |
| A-03 | Band-gap values | 1 | Partially Supported | Minor | Medium |
| A-04 | Direct gaps | 2 | Unsupported | Minor | Medium |
| A-05 | In4/3P2S6 listed as bimetallic | 1 | Contradicted | Cosmetic | High |
| B-01 | Broad structured emission | 1 | Supported | none | Medium |
| B-02 | At least six components in the In compounds | 1 | Partially Supported | Minor | Medium |
| B-03 | Peak counts in the Sc compounds | 1 | Contradicted | Cosmetic | High |
| B-04 | Spot-to-spot reproducibility | 1 | Cannot Evaluate | Minor | High |
| B-05 | Peaks at 2.6-2.9 eV as band-edge emission | 2 | Partially Supported | Major | Medium |
| B-06 | Emission from states at 3.1-3.5 eV | 3 | Partially Supported | Major | Medium |
| B-07 | Excited-state origin of P4-P6 | 3 | Unsupported | Major | Medium |
| B-08 | Sc compounds narrower and more intense | 1 | Partially Supported | Minor | Medium |
| B-09 | Sc maxima at the gap | 2 | Partially Supported | Minor | Medium |
| C-01 | Linear power dependence at the band edge | 1 | Partially Supported | Major | High |
| C-02 | Sub-linear dependence at 2.2 eV | 1 | Supported | none | Medium |
| C-03 | Linear dependence attests excitons | 2 | Unsupported | Major | Medium |
| C-04 | Defect origin proved by sub-linearity | 2 | Partially Supported | Major | Medium |
| C-05 | Oxidized vacancy assignment | 2 | Unsupported | Minor | Medium |
| C-06 | Defect emission near 2.2 eV in the compounds studied | 2 | Partially Supported | Major | Medium |
| C-07 | Vacancy formation energies | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | Prior reports of sub-linear behaviour | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Intensity rises on cooling | 1 | Supported | none | Medium |
| D-02 | Blue shift of P3 | 1 | Contradicted | Minor | High |
| D-03 | Narrowing of P3 | 1 | Supported | none | Medium |
| D-04 | Mechanisms of shift and narrowing | 1 | Partially Supported | Minor | Medium |
| D-05 | High-energy part grows more on cooling | 2 | Supported | none | Medium |
| D-06 | Peak labels | 1 | Contradicted | Cosmetic | High |
| D-07 | Same trend in CuScP2S6 and MnPS3 | 2 | Cannot Evaluate | Minor | High |
| D-08 | Intrinsic to the P2S6 framework | 2 | Unsupported | Major | Medium |
| D-09 | Freeze-out mechanism for high-energy emission | 2 | Unsupported | Major | Medium |
| E-01 | Emission dominated by the trivalent cation | 2 | Partially Supported | Major | Medium |
| E-02 | In 5s origin of both In spectra | 2 | Unsupported | Major | Medium |
| E-03 | Empty Sc 3d states as HOMO | 2 | Contradicted | Minor | High |
| E-04 | Localization explains the width difference | 2 | Unsupported | Major | Medium |
| E-05 | Electron-phonon coupling as second reason | 2 | Unsupported | Minor | Medium |
| E-06 | Analogy with d-d emission | 2 | Unsupported | Minor | High |
| E-07 | Transfer of the ternary band model | 2 | Unsupported | Minor | Medium |
| F-01 | High-energy excitation reveals the richness | 2 | Partially Supported | Major | Medium |
| F-02 | Potential for tuning by cation choice | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Schmidt, K. Lischka, W. Zulehner, Excitation-power dependence of the near-band-edge photoluminescence of semiconductors, Physical Review B 45, 8989 (1992) | abstract | corrected |
| C-002 | A. Mukherjee et al., Synergistic Effects of Defects and Strain on Photoluminescence in Van der Waals Layered Crystal AgScP2S6, Advanced Optical Materials 12, 2400481 (2024) | full_text | confirmed |
| C-003 | A. Mukherjee et al., Thermal and Dimensional Stability of Photocatalytic Material ZnPS3 Under Extreme Environmental Conditions, Advanced Electronic Materials 11, 2500093 (2025) | full_text | confirmed |
| C-004 | F. Kong et al., Tunable photochemical deposition of silver nanostructures on layered ferroelectric CuInP2S6, Journal of Applied Physics 132, 044103 (2022) | full_text | confirmed |
| C-005 | T. Babuka, K. Glukhov, Yu. Vysochanskii, M. Makowska-Janusik, Structural, electronic, vibration and elastic properties of the layered AgInP2S6 semiconducting crystal - DFT approach, RSC Advances 8, 6965 (2018) | full_text | confirmed |
| C-006 | F. M. Oliveira et al., 2D Layered Bimetallic Phosphorous Trisulfides MIMIIIP2S6 for Electrochemical Energy Conversion, Small Methods 7, 2201358 (2023) | abstract | confirmed |
| C-007 | Y. Yan et al., Self-Trapped Excitons and Nonlinear Dielectric Modulation in Van Der Waals Ferroelectric CuInP2S6, Advanced Functional Materials 36, e28961 (2026) | abstract | confirmed |
| C-008 | D. Jana et al., Deconstruction of the Anisotropic Magnetic Interactions from Spin-Entangled Optical Excitations in van der Waals Antiferromagnets, Advanced Science 13, e05834 (2026) | full_text | confirmed |
| C-009 | R.-C. Xiao, D.-F. Shao, Y.-H. Li, H. Jiang, Spin photogalvanic effect in two-dimensional collinear antiferromagnets, npj Quantum Materials 6, 35 (2021) | full_text | confirmed |
| C-010 | F. S. Khumalo, H. P. Hughes, Reflectance spectra of some FePS3-type layer compounds in the vacuum ultraviolet, Physical Review B 23, 5375 (1981) | abstract | confirmed |
| C-011 | J. Mooney, P. Kambhampati, Get the Basics Right: Jacobian Conversion of Wavelength and Energy Scales for Quantitative Analysis of Emission Spectra, J. Phys. Chem. Lett. 4, 3316 (2013) | metadata | unverified |
| C-012 | H. Zhou et al., Size effect on optical and vibrational properties of van der Waals layered In4/3P2S6, APL Materials 10, 061111 (2022) | abstract | confirmed |
| C-013 | Z. Sun et al., First-principle study of sulfur vacancy and O2 adsorption on the electronic and optical properties of ferroelectric CuInP2S6 monolayer, J. Phys.: Condens. Matter 32, 335001 (2020) | abstract | confirmed |
| C-014 | A. Mushtaq et al., AgScP2S6 van der Waals Layered Crystal: A Material with a Unique Combination of Extreme Nonlinear Optical Properties, J. Phys. Chem. Lett. 14, 3527 (2023) | abstract | confirmed |
| C-015 | A. Mushtaq et al., Ultrafast Nonlinear Absorption and Second Harmonic Generation in Cu0.33In1.3P2S6 van der Waals Layered Crystals, J. Phys. Chem. Lett. 13, 10513 (2022) | abstract | confirmed |
| C-016 | X. Zhao et al., Ultrafast Photocarrier Dynamics and Nonlinear Optical Absorption of a Layered Quaternary AgInP2S6 Crystal, J. Phys. Chem. C 126, 6837 (2022) | abstract | confirmed |
| C-017 | K. Huang, A. Rhys, Theory of light absorption and non-radiative transitions in F-centres, Proc. R. Soc. A 204, 406 (1950) | abstract | confirmed |
| C-018 | D. Liu et al., Sulfur vacancies in monolayer MoS2 and its electrical contacts, Applied Physics Letters 103, 183113 (2013) | abstract | confirmed |
| C-019 | K. Bu et al., Enhanced Second-Harmonic Generation of van der Waals CuInP2S6 via Pressure-Regulated Cationic Displacement, Chemistry of Materials 35, 242 (2023) | abstract | unverified |
| C-020 | C.-H. Ho et al., Thermoreflectance characterization of the band-edge excitons observed in multilayered CuInP2S6, FlatChem 29, 100290 (2021) | metadata | unverified |
| C-021 | M. Piacentini et al., X-ray photoemission and optical spectra of NiPS3, FePS3 and ZnPS3, Chemical Physics 72, 61 (1982) | metadata | removed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S3 and Tables S1-S2 were not available (not in the preprint or its arXiv files; no published version located).
- Raw spectra were not available. Values from figures were read by eye from rendered pages; envelope widths and Lorentzian areas are rough estimates.
- Publisher pages for most references refused access. Refs. 32, 33, 30, 39, 40 were read only as preprints; several others only as abstracts; ref. 38 only as a record. Ref. 27 was read in part through a fetch agent.
- The Jacobian source (C-011) was reached only as a record. Time scales used in I-1 and statements about Kubelka-Munk assumptions, d-electron counting and power-law exponents of non-excitonic channels are general knowledge, not checked against a source in this run.
