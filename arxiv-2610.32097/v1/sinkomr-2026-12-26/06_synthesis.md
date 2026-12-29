# Review of "Heterogeneous superconductivity emerging from a charge-stripe state in kagome lattices"

| | |
|---|---|
| Paper | arXiv:2610.32097v1 |
| Notices on the paper | none found (arXiv abstract page; comment "Accepted by Nature Communications") |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that when long-range charge order in CsV3Sb5-xSnx gives way to a short-range stripe (x = 0.07), superconductivity becomes heterogeneous, keeps a large normal fluid and, the authors argue, shows sign-changing pairing driven by stripe scattering. The sharp change in behaviour between x = 0.06 and 0.07, the split onset temperatures, the large low-energy density of states and the x = 0.09 gap-map variation are supported by the measurements. The percolation analysis, the exclusion of inhomogeneity and strain, and the pairing conclusions go further than the evidence. The most important reason is that the ordinary alternative, composition variation near a steep step in Tc(x), is not closed, so the step from "heterogeneous" to "intrinsic and unconventional" is not secured.

**In plain language.** The material changes its behaviour sharply when a small amount of tin is added. Part of it stops pairing up its electrons even at very low temperature, and the superconducting strength varies from place to place. The measurements show this. They do not yet show why, or that the superconductivity is of an exotic kind.

## 2. What the paper establishes

- A sharp change in superconducting properties between nominal x = 0.06 and 0.07 (B-01), with separated onset temperatures at x = 0.07 and 0.09 (B-02).
- A heterogeneous superconducting state in the stripe window, seen by macroscopic probes at x = 0.07 and 0.09 and in gap maps at x = 0.09 (D-01).
- Homogeneous fluctuation theory does not account for the precursor amplitude (C-01, C-03).
- At x = 0.09 the gap varies smoothly by about 5 % (standard deviation), unlike at x = 0.06, 0.12 and 0.30, and without following dopant positions (D-02, D-03, D-05, D-06, D-08).
- A large residual specific heat at x = 0.07 and 0.09 and filled-in low-temperature spectra at x = 0.09 (E-01, E-02, E-04).
- No periodic pair-density-wave pattern in the gap maps (F-10), and no vortex-core zero-bias peak at x = 0.09 (F-11).
- Sound practice: several independent probes on a doping series, control compositions in STM, cross-correlation of the gap with dopants and strain, an entropy-balance check on the specific heat, and repeated torque measurements.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The percolation fit cannot be reproduced from what is stated (C-04)

Methods Eqs. (1), (2) with the parameters of Supplementary Note 5 do not give the curves of Fig. 2a, c. At x = 0.09 and 3.0 K the standard form of the model gives 0.0014 x 10^6 S/m and the equation as printed gives 1.2, against about 0.22 in the data. The 0.1 % volume fraction used to explain why STM would miss the high-Tc tail rests on the same weights (C-06, Minor). This was recomputed by the review; the authors' code may differ from the printed text. **Resolved by:** the fitting code, or corrected equations and parameter definitions that regenerate Fig. 2.

#### I-2: Inhomogeneity and strain are not excluded as causes (B-04, B-05, B-07)

Tc0 changes by 2.1 K between nominal x = 0.06 and 0.07, while EDS areas of the x = 0.07 sample range from 0.062 to 0.080 (Table S1). That the anomalies vanish at x = 0.06 and 0.12 does not exclude composition variation where Tc(x) is steep. The transport strain test cycles the sample between 1.8 and 5 K, which is not expected to change residual strain; the work cited for the method [C-013] uses much higher temperatures for a different purpose. The paper also argues that strain would affect every doping level, not one window; a step in Tc(x) would make it matter most in that window. The STM maps do show that the gap does not follow individual dopants or topographic strain. **Resolved by:** composition maps on the measured crystals, intermediate compositions, and an applied-strain test.

#### I-3: The gap spread is not quantitatively tied to the Tc distribution (C-02)

Gap maps exist only at x = 0.09, with a relative spread of 5 %. No quantitative step links that spread to the Tc distribution inferred from transport. The fitted narrow component (0.2 K half width on 2.0 K) is of the same order as the gap spread, but it comes from the fit of I-1. **Resolved by:** gap maps at x = 0.07 and a comparison of the measured gap distribution with the precursor curves.

#### I-4: Pair breaking by stripes and unconventional pairing are inferred, not shown (F-01, F-02, F-05, F-06, E-05)

The abundant normal fluid is real in the data. Its assignment to sign-reversal superconductivity rests on premises that are not shown (nonmagnetic, time-reversal-symmetric scatterers in a single phase), and on an argument about disorder. Point-like disorder discriminates weakly on the kagome lattice [C-012]; the paper says so and proposes that extended stripe disorder breaks pairs, which is not tested here. The paper's Note 17 finds no phase-sensitive signature. The zero-energy QPI assignment to specific bands lacks a reference and a stated normalization. **Resolved by:** a phase-sensitive probe or controlled irradiation at x = 0.09, and absolute QPI intensities against a gapped reference.

#### I-5: Competition between stripes and superconductivity is not ruled out (F-04)

Two pairs of regions with 15-20 % different QPI intensity, without uncertainties, cannot rule out competition, and the doping series itself shows Tc0 falling where stripes appear. **Resolved by:** a spatial correlation with uncertainties, or strain tuning of the stripes.

#### I-6: Sign reversal is extended to the whole CsV3Sb5 family (F-07)

No measurement here concerns phase in pristine CsV3Sb5, where the anomalies are absent, and irradiation work reports no sign change there [C-001]. **Resolved by:** removing the extension or supplying phase-sensitive data.

## 4. Minor and cosmetic points

- A-06 (Partially Supported): The x = 0.07 and 0.09 derivative curves show only a faint change of slope; the onset temperatures are approximate and carry no uncertainty.
- A-07 (Partially Supported): This paper shows the stripe QPI features only at x = 0.09; the x = 0.07 evidence is in the cited work by Huai et al.
- B-03 (Partially Supported): A shift of about 0.1 K with current is shown; current densities are not given and Joule heating is not addressed.
- B-06 (Partially Supported): The argument from the ordering of Tc0 and thermodynamic onsets excludes a connected filament above bulk Tc, not all inhomogeneous current paths.
- C-05 (Contradicted): P(Tpi) = 0.31 with the quoted x = 0.07 parameters gives 1.38 K, not 1.5 K; x = 0.09 agrees (2.09 K).
- C-06 (Unsupported): The 0.1 % volume fraction follows from stated weights that do not reproduce the fit (C-04).
- C-07 (Unsupported): Attributing the second Gaussian to proximity effect is an assumption with no independent test.
- C-08 (Partially Supported): Torque signals persist where resistance is near normal in several crystals; field angle, crystal identity and other sources of irreversibility are not addressed.
- D-07 (Partially Supported): The 58 nm comes from a 500 nm map, not the 40 nm one the sentence follows, and consistency with a coherence length of 22 to 41 nm is only an order-of-magnitude agreement.
- D-09 (Partially Supported): Fitted Gamma anticorrelates with Delta, but Gamma, gap anisotropy and set point are correlated in such fits and no fit uncertainty is given.
- E-03 (Partially Supported): The electronic specific heat shown starts near 0.2 K, not 0.1 K.
- F-03 (Partially Supported): Two region pairs show a modest difference in the expected direction, without uncertainties, noise estimate or a correlation coefficient.
- F-08 (Unsupported): With about 30-40 % residual states nodes cannot be resolved, and Note 13 itself says nodal states cannot be completely ruled out.
- F-09 (Unsupported): The preference rests on qualitative arguments the paper itself calls phenomenological; the dominant q1 does not connect opposite signs for s+-.
- F-12 (Partially Supported): Gap-map evidence for this state appears new, but inhomogeneous supercurrent in Sn-doped CsV3Sb5 flakes has been reported and is not cited.
- D-10 (Cannot Evaluate): The value 0.018 was not found in the preprint of the cited work, and the published version was not opened.
- F-13 (Partially Supported): The first work cited for pair breaking as a sign-reversal hallmark argues that the residual term cannot simply be attributed to pair breaking; the general premise can rest on the paper's other citations ([33], [58]; not opened here).
- Supplementary Table 1 prints an average of 0.301 for nominal x = 0.30; its five areas average 0.303.
- Fig. 4 caption cites [58] for the x = 0 spectrum where the text cites [60]. Fig. 4c temperature labels (0.01 and 0.1 Tc) differ from the text (0.015 and 0.09).

## 5. Concerns raised at intake

None: a standard review.

## 6. References

Fifteen sources were opened, all as arXiv versions. [28], [30], [31], [43] and [52] support their use. [29], [32], [37] and [75] support it in part (different composition, lattice or scope). [34] is cited among works establishing that pair breaking signals sign reversal, but argues that the large residual term cannot simply be attributed to pair breaking. The supplement's [29] (a pressure-quenched cuprate study) does not support the thermal-cycling strain test, and [36] is not a source for vanadium orbital dispersion. The value quoted from [55] was not found in its preprint; the published version was not opened. The other references were not checked. A preprint on supercurrent channels in CsV3Sb5-xSnx flakes (arXiv:2606.20157) is not cited. Sources C-016 to C-029 are the paper's references that the review mentions but did not open; statements that depend on them (the x = 0 vortex and spectrum comparisons from [16] and [60], and the general premise in F-13) are unverified.

## 7. Methods

Dopant maps and multiple probes are strengths. The gaps are: composition not tied to the measured crystals; no current densities; a Schottky correction fitted where the residual term is read; an EMT fit that cannot be regenerated; no drift or covariance analysis for STM; and unstated QPI normalization. Details are in 05_methods.md.

## 8. What would settle the open questions

Smallest decisive set first (none of the findings is Critical; these address the Major ones):

1. Composition maps and local Tc (scanning SQUID) on the crystals used for transport and heat capacity, plus crystals between x = 0.06 and 0.07.
2. The percolation code, corrected equations and parameter uncertainties.
3. A phase-sensitive probe, or electron irradiation at x = 0.09 tracking Tc and the residual term.
4. STM gap maps at x = 0.07 and at lower-noise, rotated-scan conditions.
5. Applied-strain transport and absolute, referenced zero-bias QPI intensities.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: properties change sharply where the stripe appears | established |
| D-01: heterogeneous superconducting state beyond xc | established |
| C-02: gap variation consistent with a Tc distribution and precursors | established in part |
| E-01: abundant normal fluid | established |
| B-05: unrelated to chemical inhomogeneity and strain | established in part |
| F-01: phenomenology of pair-broken sign-changing superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | established background | 1 | Supported | - | Low |
| A-02 | published result | 1 | Supported | - | High |
| A-03 | routine STM characterization | 1 | Supported | - | Medium |
| A-04 | routine composition check | 1 | Supported | - | High |
| A-05 | assignment from transport and prior work | 1 | Supported | - | Medium |
| A-06 | routine analysis | 1 | Partially Supported | Minor | Medium |
| A-07 | previously reported result | 1 | Partially Supported | Minor | High |
| B-01 | a doping step tied to a change of order | 2 | Supported | - | Medium |
| B-02 | three probes with distinct onsets | 2 | Supported | - | Medium |
| B-03 | standard transport | 1 | Partially Supported | Minor | Medium |
| B-04 | excludes the main ordinary explanation | 2 | Unsupported | Major | Medium |
| B-05 | headline exclusion of ordinary causes | 2 | Partially Supported | Major | Medium |
| B-06 | excludes an alternative | 2 | Partially Supported | Minor | Low |
| B-07 | the transport strain test behind a headline exclusion | 2 | Unsupported | Major | High |
| C-01 | excludes fluctuation origin | 2 | Supported | - | Medium |
| C-02 | links STM gap spread to precursors | 2 | Partially Supported | Major | Medium |
| C-03 | read from data | 1 | Supported | - | Medium |
| C-04 | the quantitative basis of the percolation claim | 2 | Unsupported | Major | Medium |
| C-05 | arithmetic from stated parameters | 1 | Contradicted | Minor | High |
| C-06 | used to explain why probes miss the high-Tc tail | 2 | Unsupported | Minor | Medium |
| C-07 | assigns the second component to proximity effect | 2 | Unsupported | Minor | Low |
| C-08 | independent support for grains | 2 | Partially Supported | Minor | Medium |
| D-01 | central new result | 2 | Supported | - | Medium |
| D-02 | microscopic evidence | 2 | Supported | - | Medium |
| D-03 | descriptive statistic | 1 | Supported | - | High |
| D-04 | comparison with literature | 1 | Supported | - | High |
| D-05 | routine correlation | 1 | Supported | - | Medium |
| D-06 | key control comparison | 2 | Supported | - | Medium |
| D-07 | argues the variation is intrinsic | 2 | Partially Supported | Minor | Medium |
| D-08 | spectral correlation | 1 | Supported | - | Medium |
| D-09 | support for inhomogeneous pair breaking | 2 | Partially Supported | Minor | Medium |
| D-10 | literature value used as the zero-doping control | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | central result | 2 | Supported | - | Medium |
| E-02 | key number | 2 | Supported | - | Medium |
| E-03 | temperature range of the data | 1 | Partially Supported | Minor | High |
| E-04 | microscopic confirmation | 2 | Supported | - | Medium |
| E-05 | assigns the normal fluid to specific bands | 2 | Partially Supported | Major | Medium |
| F-01 | claims unconventional pairing | 3 | Partially Supported | Major | Medium |
| F-02 | discriminates pair breaking from phase separation | 2 | Partially Supported | Major | Medium |
| F-03 | links gap to stripe strength | 2 | Partially Supported | Minor | Medium |
| F-04 | strong negative conclusion | 2 | Unsupported | Major | Medium |
| F-05 | proposed mechanism | 3 | Partially Supported | Major | Low |
| F-06 | premise of the argument against s-wave | 2 | Partially Supported | Major | Medium |
| F-07 | family-wide claim against published evidence | 3 | Unsupported | Major | High |
| F-08 | narrows pairing candidates | 2 | Unsupported | Minor | Medium |
| F-09 | pairing symmetry suggestion | 3 | Unsupported | Minor | Medium |
| F-10 | excludes a PDW explanation | 2 | Supported | - | Medium |
| F-11 | vortex spectroscopy | 1 | Supported | - | Low |
| F-12 | novelty | 2 | Partially Supported | Minor | Low |
| F-13 | literature premise linking residual states to sign reversal | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Roppongi et al., Bulk evidence of anisotropic s-wave pairing with no sign change in CsV3Sb5, Nat. Commun. 14, 667 (2023) | full text (arXiv version) | confirmed |
| C-002 | Oey et al., Fermi level tuning and double-dome superconductivity in CsV3Sb5-xSnx, Phys. Rev. Mater. 6, L041801 (2022) | full text (arXiv version) | confirmed |
| C-003 | Kautzsch et al., Incommensurate charge-stripe correlations in CsV3Sb5-xSnx, npj Quantum Mater. 8, 37 (2023) | full text (arXiv version) | confirmed |
| C-004 | Huai et al., Electron-Correlation-Assisted Charge Stripe Order in a Kagome Superconductor, Phys. Rev. X 15, 041039 (2025) | full text (arXiv version) | confirmed |
| C-005 | Kongruengkit et al., Persistence of charge density wave fluctuations in the absence of long-range order, Phys. Rev. Mater. 10, L022001 (2026) | full text (arXiv version) | confirmed |
| C-006 | Li, Kivelson and Lee, Superconductor-to-metal transition in overdoped cuprates, npj Quantum Mater. 6, 36 (2021) | full text (arXiv version) | confirmed |
| C-007 | Wang et al., Weak-coupling d-wave BCS superconductivity and unpaired electrons in overdoped La2-xSrxCuO4 single crystals, Phys. Rev. B 76, 064512 (2007) | full text (arXiv version) | confirmed |
| C-008 | Ye et al., Emergent normal fluid in the superconducting ground state of overdoped cuprates, Nat. Commun. 15, 4939 (2024) | full text (arXiv version) | confirmed |
| C-009 | Pelc et al., Emergence of superconductivity in the cuprates via a universal percolation process, Nat. Commun. 9, 4327 (2018) | full text (arXiv version) | confirmed |
| C-010 | Sacepe et al., Disorder-induced inhomogeneities of the superconducting state, Phys. Rev. Lett. 101, 157006 (2008) | full text (arXiv version) | confirmed |
| C-011 | Chen et al., Roton pair density wave in a strong-coupling kagome superconductor, Nature 599, 222 (2021) | full text (arXiv version) | confirmed |
| C-012 | Holbæk et al., Unconventional superconductivity protected from disorder on the kagome lattice, Phys. Rev. B 108, 144508 (2023) | full text (arXiv version) | confirmed |
| C-013 | Deng et al., Ambient-pressure 151-K superconductivity in HgBa2Ca2Cu3O8+d via pressure quench, PNAS 123, e2536178123 (2026) | full text (arXiv version) | confirmed |
| C-014 | Tromp et al., Puddle formation and persistent gaps across the non-mean-field breakdown of superconductivity in overdoped (Pb,Bi)2Sr2CuO6+d, Nat. Mater. 22, 703 (2023) | full text (arXiv version) | corrected |
| C-015 | Rog et al., Direct Observation of Channelised Supercurrents in a Kagome Superconductor, arXiv:2606.20157 (2026) | full text (arXiv version) | confirmed |
| C-016 | Fradkin, E., Kivelson, S. A. & Tranquada, J. M. Colloquium: Theory of intertwined orders in high temperature superconductors. Rev. Mod. Phys. 87, 457 (2015). | not opened | unverified |
| C-017 | Hayden, S. M. & Tranquada, J. M. Charge Correlations in Cuprate Superconductors. Annu. Rev. Condens. Matter Phys. 15, 215-235 (2024). | not opened | unverified |
| C-018 | Arpaia, R. & Ghiringhelli, G. Charge Order at High Temperature in Cuprate Superconductors. J. Phys. Soc. Jpn. 90, 111005 (2021). | not opened | unverified |
| C-019 | Hinton, J., et al. The rate of quasiparticle recombination probes the onset of coherence in cuprate superconductors. Sci. Rep. 6, 23610 (2016). | not opened | unverified |
| C-020 | Devarakonda, A., Chen, A., Fang, S. Graf, D., Kriener, M., Akey, A. J., Bell, D. C., Suzuki, T. & Checkelsky, J. G. Evidence of striped electronic phases in a structurally modulated superlattice. Nature 631, 526-530 (2024). | not opened | unverified |
| C-021 | Fang, A. et al. Robust superconductivity intertwined with charge density wave and disorder in Pdintercalated ErTe3. Phys. Rev. Research 2, 043221 (2020). | not opened | unverified |
| C-022 | Liang, Z. et al. Three-dimensional charge density wave and surface-dependent vortex-core states in a kagome superconductor CsV3Sb5. Phys. Rev. X 11, 031026 (2021). | not opened | unverified |
| C-023 | Anderson, P. W. Theory of Dirty Superconductors. J. Phys. Chem. Solids 11, 26-30 (1959). | not opened | unverified |
| C-024 | Sacépé, B. et al. Localization of preformed Cooper pairs in disordered superconductors. Nat. Phys. 7, 239-244 (2011). | not opened | unverified |
| C-025 | Dynes, R. C., Garno, J. P., Hertel, G. B. & Orlando, T. P. Tunneling Study of Superconductivity near the Metal-Insulator Transition. Phys. Rev. Lett. 53, 2437 (1984). | not opened | unverified |
| C-026 | Balatsky, A. V., Vekhter, I. & Zhu, J.-X. Impurity-induced states in conventional and unconventional superconductors. Rev. Mod. Phys. 78, 373 (2006). | not opened | unverified |
| C-027 | Mu, G. et al. Sizable Residual Quasiparticle Density of States Induced by Impurity Scattering Effect in Ba(Fe1-xCox)2As2 Single Crystals. Chin. Phys. Lett. 27, 037402 (2010). | not opened | unverified |
| C-028 | Song, W. et al. Switchable chiral 2×2 pair density wave in pure CsV3Sb5. Phys. Rev. B. 113, 125127 (2026). | not opened | unverified |
| C-029 | Dodaro, J. F. & Kivelson, S. A. Generalization of Anderson’s theorem for disordered superconductors. Phys. Rev. B 98, 174503 (2018). | not opened | unverified |

## Appendix C: Limits of this review

- Only the references listed above were opened, each as an arXiv version; published versions were not compared.
- Most other references, including reviews [1-6], [53], [54], [58], [59], [60], [67], were not opened.
- The data deposit could not be reached from this environment, and no analysis code was available. The EMT finding is a recomputation from the printed equations and parameters.
- Plot values were read from rendered figures and carry reading uncertainty of roughly 10-20 %.
- The search for uncited related work was limited.
- No person has checked this review.
