# Review of "High-pressure behavior of the low-frequency mode of water"

| | |
|---|---|
| Paper | arXiv:2611.17096v1, with its supplementary file |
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

The paper reports inelastic X-ray scattering on liquid D2O (0.1–0.7 GPa) and H2O (0.2 and 0.4 GPa), on ice VI at 1.0 GPa, a calculation of ice VI phonons, and a small neutron study. It argues that the low-frequency (LF) feature of water near 10 meV is not one excitation but a superposition of several transverse acoustic and optic branches. The measurements are a real contribution: two damped oscillators describe the liquid spectra, the LF frequency rises with pressure, and its damping ratio at high Q does not change with pressure within errors. The interpretation is much weaker than stated. The main reason is that none of the three tests separates the leading alternatives: the modulus test applies a long-wavelength quantity to a high-Q plateau, the isotope ratio is the same for acoustic and molecular optic modes, and the ice VI comparison is an analogy of energies. A single molecular transverse-optic branch passes all three.

**In plain language.** The authors squeezed water and watched how a poorly understood vibration changes, using X-rays. The vibration clearly gets faster as the water is compressed. The data do not yet show what kind of motion it is, and the paper's answer should be read as a proposal.

## 2. What the paper establishes

- Liquid spectra at 1–7 kbar are not described by one damped oscillator, and two describe them (A-05, B-01 at the higher Q). The mode-number analysis, with prior tests and a three-mode rerun, is done in detail.
- The longitudinal mode behaves as expected, with c∞ rising from about 3150 to 3540 m/s in D2O (B-02).
- The LF damping ratio at Q ≥ 10 nm^-1 shows no pressure dependence beyond about ±15 % (B-04).
- The LF frequency rises with pressure, by about 55 % in the Q ≥ 10 nm^-1 average (B-06; see section 4 for other windows).
- The LF mode stays heavily damped across the pressure range, near critical damping at the high-Q plateau of the two-mode fit (B-05).
- The data exclude an LF mode carried by protons alone (C-05).
- Ice VI forms at 10 kbar, its spectra are qualitatively reproduced by a 45-configuration calculation, and it has weakly dispersive modes near 10 meV (D-01, D-03, D-04, D-05).

## 3. Main problems

### 3.1 Critical

No finding is Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The three observations do not rule out a single branch or show a superposition (E-01, E-02, E-03)

The modulus test bears only on one form of acoustic mode (I-2). The isotope ratio does not bear on acoustic versus molecular optic (I-3). Ice VI shows that a crystal has several branches near 10 meV; in the liquid the LF intensity is fitted by one oscillator, and a three-oscillator analysis adds only a weak, overdamped component that is not consistently preferred (Table S3). No measurement or simulation gives polarization or branch content in the liquid. Earlier work the paper cites reads the same feature as transverse [C-010], optic-like [C-003], or a single mode crossing from acoustic to optic character [C-005]; the data here do not choose against these. The conclusion's "strongly support" goes beyond the abstract's "suggesting", which is closer to what is shown. A liquid simulation at the measured pressures, with longitudinal and transverse currents and isotope substitution, would test it.

#### I-2: The argument against a transverse acoustic mode uses a long-wavelength modulus at high Q (C-02)

G∞ comes from a single-relaxation-time analysis of Brillouin, viscosity and IXS velocity data on H2O [C-001]. Its square root over density changes by under 1 % (recomputed: 1.007), and this is compared with the LF frequency averaged over Q ≥ 10 nm^-1. There the dispersion is flat, so frequency is not proportional to Q√(G∞/ρ), and zone-boundary-like frequencies depend on short-range structure and force constants. An earlier study finds the transverse-acoustic character of this feature established up to about half the first structure-factor peak and undecidable above that peak, at about 8–9 nm^-1 [C-011]. At lower Q the measured rise is smaller and less certain (about 15–40 %). The data count against a branch that scales rigidly with G∞, not against every transverse-acoustic-derived mode.

#### I-3: The isotope ratio cannot argue against an optic mode (C-04)

A ratio of 0.92±0.06 matches the whole-molecule mass ratio, 0.948. Acoustic and rigid-molecule optic modes both scale this way, including the out-of-phase sub-network modes the paper itself proposes for ice VI (p.4). The result excludes proton-only motion and nothing further. The paper's conclusion draws only that exclusion from the ratio (p.4), yet still states that the mode is not purely optic.

## 4. Minor and cosmetic points

- B-06: the 55 % depends on the Q window of Fig. 3a (Q ≥ 10 nm^-1). Read from Fig. S10, the 7 to 1 kbar ratio is about 1.15–1.17 at Q = 5.54–8.74 nm^-1 and 1.38 at 4.00; averaging from 7 nm^-1, where the supplement calls the mode flat, gives about +40 %, and all Q about +33 %. The conclusion that the rise far exceeds the modulus expectation is unaffected. A Ω_LF(Q, P) table and the reason for the window would help.
- B-05: "close to critical damping" holds at the high-Q plateau, not at Q = 4 nm^-1 (Γ/Ω about 0.65–1.05), and the supplement states that its absolute value depends on the model (a third component takes part of the LF damping). The abstract would be clearer with both limits.
- C-06: the neutron data do not test the mode-mode model quantitatively: no upper-mode energies or fit statistics are given, and the supplement finds no clear discrimination at 4 and 2 nm^-1. The paper hedges ("suggest") and its conclusions do not use the result.
- D-06: the out-of-phase sub-network origin of the ice VI optic modes is not shown; eigenvector projections would show it. The superposition argument needs only the existence of the branches.
- A-01: the velocity is not adiabatic up to 4 nm^-1; it changes across 1–4 nm^-1 [C-003, C-010].
- A-03: liquid data reach 0.7 GPa (D2O) and 0.4 GPa (H2O); 1 GPa is ice.
- A-06, B-01: at Q = 4 nm^-1 a quasi-elastic–acoustic interaction [C-002] was not fitted, although the paper uses that work to say no second mode is needed below 4.2 nm^-1.
- B-03: the paper's H2O velocities are up to about 7 % above earlier IXS values [C-001].
- C-03: the isotope ratio is also within 1.3σ of no shift, and is shown at one pressure.
- C-07: Ishikawa and Baron show an extra mode is unnecessary, not that the two-branch model is ruled out [C-002].
- C-08: agreement with that model is stated without a fit.
- E-04: the closing statement on tetrahedral coordination and ring interpenetration has no data or citation.
- Ref. [25] is printed as "J. Fink and A. Cunsolo"; the article's author is A. Cunsolo, and J. Fink was its academic editor [C-009].
- Ref. [45] is a placeholder, "[. . . ]".
- No data or code statement.

## 5. Concerns raised at intake

None; this is a standard review.

## 6. References

[48] supports the modulus values but not their use at high Q. [50] supports less than "ruling out". [57], [37], [27], [16] and [23] support their uses as read (the last two from abstracts). [42], [43], [56] and [58] could not be judged beyond their abstracts. [25] has an author-list error. The other references with identifiers matched their records, except a year difference for [65] and the data DOI [49], which the script did not find.

## 7. Methods

Sound: large-volume cell with measured resolution; Bayesian mode-number selection with prior, chain and three-mode tests, backed by least-squares and F/AIC/BIC checks; a weighted 45-configuration treatment of proton disorder in ice VI. Gaps: no empty-cell IXS spectrum mentioned; no interference term or alternative central line; Q window not varied; no liquid simulation; no eigenvectors; neutron fits without statistics; no data or code deposit.

## 8. What would settle the open questions

1. Liquid-water simulations at 0.1–0.7 GPa with longitudinal and transverse current spectra, H2O and D2O (I-1, I-2). This is the smallest step that would decide the main interpretation.
2. Ω_LF(Q, P) tables and alternative Q windows (B-06).
3. Refits with the interaction term and other central lines (B-05, A-06).
4. Eigenvector projections for ice VI (D-06).
5. Neutron fits with statistics at all five Q (C-06).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: damping ratio independent of pressure | established |
| B-05: close to critical damping throughout | established, with the caveats in section 4 |
| B-06: frequency rises 55 % | established for the stated Q window |
| C-02: not a purely transverse acoustic mode | established in part |
| D-05: cluster of weakly dispersive modes in ice VI | established |
| E-01: single-branch assignment ruled out | established in part |
| E-02: superposition of several branches | established in part |
| E-03: superposition of transverse acoustic and optic branches | established in part |

For E-02 and E-03 "in part" means no more than a hypothesis compatible with the data.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Low-Q sound velocity | 1 | Contradicted | Minor | Medium |
| A-02 | Prior pressure range of high-resolution IXS | 1 | Cannot Evaluate | Minor | Low |
| A-03 | Range covered | 1 | Partially Supported | Minor | High |
| A-04 | Large-volume cell | 1 | Supported | none | High |
| A-05 | Bayesian selection of two modes | 2 | Supported | none | Medium |
| A-06 | Frequentist tests | 2 | Partially Supported | Minor | Medium |
| A-07 | Least-squares cross-check | 1 | Supported | none | Medium |
| B-01 | Two modes for Q ≥ 4 | 1 | Partially Supported | Minor | Medium |
| B-02 | LA mode behaviour | 1 | Supported | none | High |
| B-03 | LA velocities versus literature | 1 | Partially Supported | Minor | Medium |
| B-04 | Damping ratio independent of pressure | 2 | Supported | none | High |
| B-05 | LF mode close to critical damping | 2 | Supported | none | Medium |
| B-06 | LF hardening of 55 % | 2 | Supported | none | Medium |
| C-01 | Shear-modulus prediction | 2 | Supported | none | High |
| C-02 | Incompatible with a pure TA mode | 2 | Partially Supported | Major | Medium |
| C-03 | Isotope frequency ratio | 2 | Partially Supported | Minor | High |
| C-04 | Isotope ratio against an optic mode | 2 | Unsupported | Major | High |
| C-05 | No proton-dominated optic mode | 1 | Supported | none | High |
| C-06 | Mode-mode model and low Q | 2 | Unsupported | Minor | Medium |
| C-07 | Ishikawa rules out the mode-mode model | 2 | Partially Supported | Minor | High |
| C-08 | INS residual and Ishikawa model | 1 | Unsupported | Minor | Medium |
| D-01 | Crystallisation to ice VI | 1 | Supported | none | High |
| D-02 | Ice VI sound velocity | 1 | Cannot Evaluate | Minor | Low |
| D-03 | Calculation reproduces ice VI spectra | 2 | Supported | none | Medium |
| D-04 | Mode near 10 meV in ice VI | 2 | Supported | none | High |
| D-05 | Cluster of weakly dispersive modes | 2 | Supported | none | Medium |
| D-06 | Origin in out-of-phase sub-networks | 2 | Unsupported | Minor | Medium |
| D-07 | Ice Ih study | 1 | Supported | none | High |
| D-08 | Single-crystal ice Ih | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Single-branch assignment ruled out | 3 | Partially Supported | Major | Medium |
| E-02 | Superposition of several branches | 3 | Partially Supported | Major | Medium |
| E-03 | Superposition of TA and TO branches | 3 | Partially Supported | Major | Medium |
| E-04 | Structural origin of the robustness | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Eichler et al., Shear and bulk viscosities of water up to 1.6 GPa and anomaly in the structural relaxation time, Phys. Rev. Lett. 134, 134101 (2025) | full_text | confirmed |
| C-002 | D. Ishikawa and A. Q. R. Baron, Interaction of acoustic and quasi-elastic modes in liquid water on nanometer length scales, J. Phys. Soc. Jpn. 90, 083602 (2021) | full_text | confirmed |
| C-003 | F. Sette et al., Transition from normal to fast sound in liquid water, Phys. Rev. Lett. 77, 83 (1996) | abstract | confirmed |
| C-004 | R. E. Gagnon et al., Acoustic velocities and densities of polycrystalline ice Ih, II, III, V, and VI by Brillouin spectroscopy, J. Chem. Phys. 92, 1909 (1990) | abstract | confirmed |
| C-005 | A. De Francesco et al., Ice phonon spectra and Bayes inference: a gateway to a new understanding of terahertz sound propagation in water, J. Chem. Phys. 158, 134509 (2023) | full_text | confirmed |
| C-006 | M. Krisch et al., Pressure evolution of the high-frequency sound velocity in liquid water, Phys. Rev. Lett. 89, 125502 (2002) | abstract | confirmed |
| C-007 | M. Santoro et al., Pressure behavior of the sound velocity of liquid water at room temperature in the terahertz regime, Phys. Rev. B 84, 092301 (2011) | abstract | confirmed |
| C-008 | J. Li, Inelastic neutron scattering studies of hydrogen bonding in ices, J. Chem. Phys. 105, 6733 (1996) | abstract | confirmed |
| C-009 | A. Cunsolo, The THz spectrum of density fluctuations of water: the viscoelastic regime, Adv. Condens. Matter Phys. 2015, 137435 (2015) | full_text | confirmed |
| C-010 | E. Pontecorvo et al., High-frequency longitudinal and transverse dynamics in water, Phys. Rev. E 71, 011501 (2005) | full_text | confirmed |
| C-011 | A. Cimatoribus et al., The mixed longitudinal–transverse nature of collective modes in water, New J. Phys. 12, 053008 (2010) | full_text | confirmed |
| C-012 | F. Sacchetti et al., Brillouin neutron scattering in heavy water: evidence for two-mode collective dynamics, Phys. Rev. E 69, 061203 (2004) | abstract | confirmed |
| C-013 | G. Monaco et al., Viscoelastic behavior of water in the terahertz-frequency range: an inelastic x-ray scattering study, Phys. Rev. E 60, 5505 (1999) | abstract | confirmed |

## Appendix C: Limits of this review

- References [48], [57] and [37] were read as arXiv versions and [50] as an arXiv copy; findings that rest on [48] rest on its preprint.
- [16], [23], [42], [43], [56] and [58] were read only as abstracts (OpenAlex; arXiv title search found no copy), and so was [41]. All are confirmed for the statements the review attaches to them, but [42], [43], [56] and [58] could not be judged for what the paper cites them for.
- Checklist benchmark papers in the core cards were not opened; no finding rests on them.
- Values from figures were read by eye at high resolution, except those from Fig. S10 behind B-06, rechecked in Phase 7 from pixel positions; they are approximate.
- Raw spectra, fit code and DFT inputs are not available; no fit was rerun.
- [11], [12], [66], [67] have no identifier in the file and were not checked; [49] could not be resolved.
