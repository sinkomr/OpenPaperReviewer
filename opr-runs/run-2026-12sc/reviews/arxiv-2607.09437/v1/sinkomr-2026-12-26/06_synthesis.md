# Review of "Anisotropic Superconductivity with Enhanced Critical Field in Strained RuO2"

| | |
|---|---|
| Paper | arXiv:2607.09437v1 |
| Notices on the paper | none found on arXiv or Crossref |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

A journal version exists (doi:10.1002/adfm.80313). Its text was not read; some points below may differ there. Its abstract (Crossref record) also states a direction dependence of the critical-current asymmetry. In that version I-1 would concern a headline claim and would be Critical; in v1, reviewed here, it is Major.

## 1. Summary

The paper reports transport in thin RuO2 films on TiO2(100) and TiO2(110): superconductivity in both, different behaviour for different orientations and current directions, and in-plane critical fields far above the Pauli limit, attributed to spin-orbit scattering. The superconductivity and the Pauli-limit excess are established. The reported asymmetry of the critical current is not: the two sweep directions in Fig. 2 are mirror images, which is ordinary switching/retrapping hysteresis. The headline ratio of 5.5 compares a critical field defined at 90 % of the normal resistance with a critical temperature close to zero resistance; with matched criteria it is about 3.5.

**In plain language.** The films do superconduct, and they keep doing so in stronger magnetic fields than the simplest theory allows, though by less than stated. The apparent one-way behaviour of the current comes from which way the current was swept. The proposed cause of the field resistance is reasonable but not tested.

## 2. What the paper establishes

- Both film orientations superconduct (C-01), with much larger critical currents on (100) (C-03) and a higher in-plane critical field there (E-01).
- The two films differ strongly in their superconducting properties (C-04), on what appears to be one film each.
- In-plane critical fields exceed the weak-coupling Pauli limit by about 3 to 3.5 even with matched criteria (E-06), rising monotonically on cooling (E-08).
- The films are in the dirty limit (D-05), which disfavours an FFLO state (F-09); the √2 Rashba bound is correctly applied (F-07).
- DFT shows the d_xy peak moving toward the Fermi level under strain (B-01).
- Both sweep directions are shown (C-08), which lets a reader test the asymmetry.

## 3. Main problems

### 3.1 Critical

None. No headline claim of arXiv v1 falls in every form.

### 3.2 Major

#### I-1: The critical-current asymmetry is sweep hysteresis (C-07, F-01)

This removes one of the two forms of anisotropy the paper describes (p. 3) and the premise of much of Sec. II.B. The v1 abstract and conclusions do not state an asymmetry and survive without it.

In a downward sweep the film is recovering superconductivity on the positive side and losing it on the negative side; upward is the reverse. Fig. 2(c) gives +11.5 and −20 µA, Fig. 2(d) +20 and −11.5 µA (±0.5). So the current at which superconductivity is lost is 20 µA for both polarities, and the current at which it returns is 11.5 µA for both. Fig. 2(a,b) gives about 1.8 and 1.5 µA in the same pattern (±0.1). Such hysteresis is routine in superconducting weak links [C-004]. No difference between +Ic and −Ic is shown, so the discussion of defects, vortices and junction arrays explains an effect that the data do not show. Bipolar sweeps starting from zero would settle it.

![Fig. 2(c,d): the two sweep directions are mirror images](figures/fig2cd_sweeps.png)

*What to look at: the wider edge is at negative current in (c), sweeping down, and at positive current in (d), sweeping up. From Fig. 2 of Ghorbani et al., arXiv:2607.09437v1; cropped to panels (c) and (d) and resized.*

#### I-2: Critical temperature and the Pauli ratio use different criteria (C-02, E-05, E-07)

Tc = 0.28 and 0.55 K have no stated criterion. In Fig. 4 the resistance is still below 90 % of normal at 0.42 K on (110) and at 0.66 K on (100), and Fig. 4(c,d) reports a finite critical field above each quoted Tc. Hc2 is defined at 0.9 R_n. Using half resistance for both (read from Fig. 4) gives Tc ≈ 0.34 and 0.63 K, H_P ≈ 0.63 and 1.17 T, fields ≈ 2.2 and 3.5 T, and ratios ≈ 3.5 and 3.0. Reading uncertainty is about ±0.1 T and ±0.03 K. The violation survives; "5.5" does not.

#### I-3: Spin-orbit scattering is proposed, not demonstrated (F-05)

The argument is by exclusion and the dirty limit. No spin-orbit scattering time is extracted and no fit of Hc2 is shown, although comparable studies extract such a time from fits [C-006, C-019]. The list of excluded alternatives leaves out band-structure spin-orbit protection and a changed g-factor. The mechanism remains a plausible candidate.

#### I-4: Direction dependence and its link to defects (C-05, C-06, F-04)

Critical currents differ between devices along different directions, but bridge widths, device number, field angle and the sweep direction of Fig. 3 are not stated. On (110) the in-plane critical field is the same along all three directions within about 0.2 T. Defects are documented for (100) films [C-003] but are not correlated with any transport quantity, and none are shown for (110).

## 4. Minor and cosmetic points

- A-01: the cited films reach 2 K, not 1.7 K, and (100) films about 1 K [C-001, C-003]. The paper's Tc order, (100) above (110), is the reverse of that in [12] [C-003] and is not discussed; thickness may differ.
- A-03: strain control was already reported in non-superconducting RuO2.
- B-02, B-03, E-02, E-03, F-03: rest on Figs. S1–S4, not available. The Fig. 3 caption and the text describe S3 differently.
- D-01: n = 8.87e21 cm^-3 is the mean of electron and hole densities in [34]'s preprint. D-02: m* = 2.4 is one of several.
- D-03: a 2D mean-free-path formula is used for a 3D film; the paper's own numbers give about 5 and 10 nm, not 19 and 36.
- D-06: a dirty film does not by itself imply spin-orbit scattering.
- E-09: d_sc = 7 nm in a 10 nm film is not unphysical; 12 nm is the value that exceeds the film.
- F-06: inversion is broken at interfaces, and strained ultrathin films are reported magnetic [C-015].
- F-08: the clean regime is Δτ/ħ >> 1, not << 1.
- F-10: [33] does not discuss asymmetric critical current.
- Methods (p. 6): the plane-wave cutoff has no value.

## 6. References

All 68 records match. Read in full (mostly as preprints): [11]–[13], [28], [32]–[35], [38]–[40], [43], [45], [46], [16], [59], [61]–[63], and Courtois et al. [33] does not support its use; [11], [13], [34] and [35] support it in part. [37] could not be accessed. [44] and other background references were checked for their record only. [59] supports the √2 bound; it was at first also cited by this review for the Pauli-limit formula, which it does not state (corrected).

## 7. Methods

Growth, diffraction and dilution-refrigerator transport along several directions are a suitable design, and showing both sweep directions is good practice. The gaps are analytical: hysteresis is read as asymmetry, Tc and Hc2 use different criteria, device geometry and field angle are missing, and no uncertainties are given.

## 8. What would settle the open questions

1. Zero-to-±I sweeps at several rates (resolves I-1).
2. Zero-field R(T), with Tc and Hc2 at one criterion (I-2).
3. WHH/KLB fits to Hc2(T) and Hc2(θ) giving τ_so (I-3).
4. A device table, replicate devices and field rotation (I-4).
5. The supplementary figures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: both orientations superconduct | established |
| C-04: depends on growth orientation | established |
| C-05: depends on transport direction | established in part |
| E-06: fields well beyond Pauli limit | established |
| E-07: ratio about 5.5 | established in part |
| F-04: anisotropy from relaxation defects | established in part |
| F-05: spin-orbit scattering explains the excess | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Tc of strained films in earlier work | 1 | Contradicted | Minor | High |
| A-02 | Substrates without superconductivity | 1 | Supported | none | Medium |
| A-03 | Strain control only of known superconductors | 1 | Contradicted | Minor | High |
| B-01 | DFT density of states under strain | 1 | Supported | none | High |
| B-02 | Film quality and orientation | 1 | Cannot Evaluate | Minor | High |
| B-03 | Anisotropic strain relaxation | 1 | Cannot Evaluate | Minor | High |
| B-04 | Critical thicknesses on TiO2(110) | 1 | Supported | none | High |
| C-01 | Both films superconduct | 1 | Supported | none | High |
| C-02 | Critical temperatures and gaps | 2 | Partially Supported | Major | High |
| C-03 | Critical current higher on (100) | 1 | Supported | none | Medium |
| C-04 | Dependence on growth orientation | 2 | Supported | none | Medium |
| C-05 | Dependence on transport direction | 2 | Partially Supported | Major | Medium |
| C-06 | Hc2 depends on current direction | 2 | Partially Supported | Major | Medium |
| C-07 | Asymmetric critical current | 2 | Contradicted | Major | High |
| C-08 | Asymmetry reverses with sweep direction | 1 | Supported | none | High |
| D-01 | Carrier density taken from [34] | 1 | Partially Supported | Minor | Medium |
| D-02 | Effective mass taken from [35] | 1 | Partially Supported | Minor | Medium |
| D-03 | Mean free path | 1 | Contradicted | Minor | High |
| D-04 | Scattering times | 1 | Supported | none | Medium |
| D-05 | Dirty regime | 1 | Supported | none | High |
| D-06 | Dirtiness points to spin-orbit scattering | 2 | Unsupported | Minor | High |
| E-01 | In-plane critical field larger on (100) | 1 | Supported | none | High |
| E-02 | Out-of-plane critical field and coherence length | 1 | Cannot Evaluate | Minor | High |
| E-03 | Anisotropy ratios | 1 | Cannot Evaluate | Minor | High |
| E-04 | Two-dimensional regime | 2 | Supported | none | Medium |
| E-05 | Pauli limit values | 2 | Partially Supported | Major | High |
| E-06 | In-plane fields exceed the Pauli limit | 2 | Supported | none | High |
| E-07 | Ratio of 5.5 | 2 | Partially Supported | Major | High |
| E-08 | Monotonic temperature dependence | 1 | Supported | none | High |
| E-09 | Orbital-limit thickness unphysical | 2 | Unsupported | Minor | High |
| E-10 | Large violations reported elsewhere | 1 | Supported | none | Medium |
| F-01 | Asymmetry ascribed to defects | 2 | Unsupported | Major | High |
| F-02 | Vortex dynamics not the main cause | 1 | Supported | none | Medium |
| F-03 | Planar defects from diffraction | 1 | Cannot Evaluate | Minor | High |
| F-04 | Anisotropy attributed to relaxation defects | 2 | Partially Supported | Major | Medium |
| F-05 | Spin-orbit scattering explains the violation | 2 | Partially Supported | Major | High |
| F-06 | Unconventional pairing disfavoured by symmetry | 2 | Partially Supported | Minor | Medium |
| F-07 | Rashba bound of √2 | 1 | Supported | none | High |
| F-08 | Clean-regime condition for FFLO | 1 | Contradicted | Minor | High |
| F-09 | FFLO excluded | 1 | Supported | none | High |
| F-10 | Sources for origins of asymmetry | 1 | Partially Supported | Minor | Medium |
| F-11 | Outlook | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. P. Ruf et al., Strain-stabilized superconductivity, Nat. Commun. 12, 59 (2021) | full_text | confirmed |
| C-002 | M. Uchida et al., Superconductivity in uniquely strained RuO2 films, Phys. Rev. Lett. 125, 147001 (2020) | full_text | confirmed |
| C-003 | N. Wadehra et al., Strain-induced superconductivity in RuO2(100) thin-films, Commun. Mater. 6, 135 (2025) | full_text | confirmed |
| C-004 | H. Courtois, M. Meschke, J. T. Peltonen, J. P. Pekola, Origin of Hysteresis in a Proximity Josephson Junction, Phys. Rev. Lett. 101, 067002 (2008) | full_text | confirmed |
| C-005 | L. P. Gor'kov, E. I. Rashba, Superconducting 2D system with lifted spin degeneracy: mixed singlet-triplet state, Phys. Rev. Lett. 87, 037004 (2001) | full_text | corrected |
| C-006 | M. Kim, Y. Kozuka, C. Bell, Y. Hikita, H. Y. Hwang, Intrinsic spin-orbit coupling in superconducting δ-doped SrTiO3 heterostructures, Phys. Rev. B 86, 085121 (2012) | full_text | confirmed |
| C-007 | X. Peng et al., Universal scaling behavior of transport properties in non-magnetic RuO2, Commun. Mater. 6, 177 (2025) | full_text | confirmed |
| C-008 | Z. Wu et al., Fermi Surface of RuO2 Measured by Quantum Oscillations, Phys. Rev. X 15, 031044 (2025) | full_text | confirmed |
| C-009 | R. Prozorov et al., Intrinsic pinning on structural domains in underdoped single crystals of Ba(Fe1-xCox)2As2, Phys. Rev. B 80, 174517 (2009) | full_text | confirmed |
| C-010 | J. Ma, R. Zhan, X. Lin, Superconducting diode effects: Mechanisms, materials and applications, Adv. Phys. Res. 4, 2400180 (2025) | full_text | confirmed |
| C-011 | A. H. Al-Tawhid et al., Enhanced critical field of superconductivity at an oxide interface, Nano Lett. 23, 6944 (2023) | full_text | confirmed |
| C-012 | E. G. Arnault et al., Anisotropic superconductivity at KTaO3(111) interfaces, Sci. Adv. 9, eadf1414 (2023) | full_text | confirmed |
| C-013 | S. J. Poage et al., Violation of the Pauli limit at KTaO3(110) interfaces, Phys. Rev. B 111, 214506 (2025) | full_text | confirmed |
| C-014 | S. G. Jeong et al., Anisotropic strain relaxation-induced directional ultrafast carrier dynamics in RuO2 films, Sci. Adv. 11, eadw7125 (2025) | full_text | confirmed |
| C-015 | S. G. Jeong et al., Metallicity and anomalous Hall effect in epitaxially strained, atomically thin RuO2 films, Proc. Natl. Acad. Sci. 122, e2500831122 (2025) | full_text | confirmed |
| C-016 | P. Keßler et al., Absence of magnetic order in RuO2: insights from µSR spectroscopy and neutron diffraction, npj Spintronics 2, 50 (2024) | full_text | confirmed |
| C-017 | M. Hiraishi et al., Nonmagnetic Ground State in RuO2 Revealed by Muon Spin Rotation, Phys. Rev. Lett. 132, 166702 (2024) | full_text | confirmed |
| C-018 | B. Z. Gregory et al., Resonant diffraction and photoemission inconsistent with altermagnetism in epitaxial RuO2 films, arXiv:2510.13781 (2025) | full_text | confirmed |
| C-019 | A. G. Swartz et al., Superconducting tunneling spectroscopy of spin-orbit coupling and orbital depairing in Nb:SrTiO3, Phys. Rev. Lett. 121, 167003 (2018) | full_text | confirmed |
| C-020 | R. A. Klemm, A. Luther, M. R. Beasley, Theory of the upper critical field in layered superconductors, Phys. Rev. B 12, 877 (1975) | metadata | unverified |
| C-021 | Y. F. Lu et al., Superconductivity at 6 K and the violation of Pauli limit in Ta2PdxS5, J. Phys. Soc. Jpn. 83, 023702 (2014) | full_text | confirmed |

## Appendix C: Limits of this review

- Figs. S1–S4 were not available (not in the arXiv source; publisher page HTTP 403). The journal version was not read.
- Most sources were read as preprints; [37] was not reached (no open copy found).
- Values read from Fig. 4 and Fig. 2 carry the reading uncertainties stated.
- No raw data. Sweep rate, device geometry and field angle are unknown; a sweep protocol different from the one the Fig. 2 caption implies would change I-1.
- No human has checked this review.
