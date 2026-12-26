# Review of "Electric and magnetic control of proximity coupling in WSe2/CrI3 heterostructures"

| | |
|---|---|
| Paper | arXiv:2612.29056v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that an electric displacement field D raises the exciton valley splitting of monolayer WSe2 on trilayer CrI3, and that reversing the middle CrI3 layer shifts both valley excitons equally. The second result is well shown: two helicities, hysteresis that matches magnetic circular dichroism, and a second device. The splitting does grow with D, but the headline figure of 50 %, from 2 to 3 meV, depends on the starting point: from zero field to 0.5 V/nm the plotted gain is 38 % and 24 % at the two undoped gate voltages shown (43-48 % from the negative-field level). The microscopic reading (valence-band hybridization, a charge-transfer exciton, conduction-band hybridization) is plausible but not isolated by the measurements.

**In plain language.** A sheet of semiconductor on a magnetic crystal behaves as if it sat in a magnetic field, and a voltage can change how strong that effect is. The experiment shows this, and also shows that flipping a buried magnetic layer is felt by the semiconductor. The size of the voltage effect is somewhat less clear-cut than the summary says, and the explanation of why it happens is still a proposal.

## 2. What the paper establishes

- A hysteretic exciton shift of up to about 1.6 meV appears at high D when the middle CrI3 layer reverses, equal in both valleys and so absent from the valley splitting (B-01, B-02, B-03, B-04, B-05, B-06). The layer assignment uses MCD and agrees with published work.
- Both exciton energies redshift by several meV at positive D, with the slope turning back near 0.6 V/nm (C-01, C-02), and the redshift starts at smaller D with CrI3 ferromagnetically aligned (C-08, C-09).
- |ΔE| rises with D over a wide gate range without a magnetic switch (D-02, D-03), reaching a local 3.5 meV (D-04), and behaves differently when holes are doped in (D-05, D-06).
- Both main effects recur in a second device, the shift at about half the size (F-01).
- Raw spectral maps for both helicities are shown, and the fit model with all its bounds is listed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 50 % enhancement depends on the reference field (D-01)

The text gives a rise from 2 to 3 meV as D goes from 0 to about 0.5 V/nm. The curves of Fig. 4c, read from the PDF's vector paths (about 0.05 meV), give 2.11 to 2.91 meV (38 %) at V_G = 0 and 2.24 to 2.78 meV (24 %) at 1.6 V. Both traces are nearly flat near 2.0 meV at negative D, and from that level to the maximum the gain is 48 % and 43 % (about 55 % from the lowest point, 1.90 meV, at V_G = 0). The field sweeps of Fig. 2d give a mean |ΔE| of 2.86 meV at D = 0 and 3.37 meV at 0.7 V/nm (18 %). No uncertainty is quoted, and the two time-reversed zero-field states in Fig. 2 differ by about 0.65 meV. The narrower statement that holds is a rise of about 1 meV, or up to about 50 %, relative to negative D, and 25-40 % from zero field.

#### I-2: The data do not single out the hybridization mechanism (C-03)

An exciton energy is the band gap minus the binding energy, so a redshift does not by itself show a valence-band shift; the paper assumes that binding-energy changes are small. The dependence on the CrI3 configuration ties the response to the magnet but does not separate these terms. The second line of evidence, the MCD hole-filling analysis, is qualitative, as the paper says: its threshold lines have no stated extraction criterion (Fig. S6 follows them, mainly at D up to about 0.1 V/nm for the upper line), and Fig. 5c matches the splitting with a free slope and offset (a = 0.98 meV/V, b = 1.74 meV). Calculations [C-003, C-004, C-011] make valence-band hybridization a reasonable proposal. A same-device WSe2 region without CrI3, a stated threshold criterion and a capacitance-based conversion would test it.

#### I-3: The charge-transfer exciton assignment is untested (C-04)

A weak shoulder is fitted with bounds that keep it above 1.721 eV and below an amplitude of 0.15, because it overlaps X0. Its energy and width against D are not shown. A charge-transfer state should move strongly with D (reviewer's estimate: up to tens of meV for a pure interlayer state), which is the most direct test available in the data already taken. The theory cited for the assignment could not be read [C-012].

## 4. Minor and cosmetic points

- A-01 (Minor): Fig. 2 gives |ΔE| of 2.5 and 3.2 meV at D = 0 and energies about 7 meV below those of Figs. 1, 3 and 4; its gate voltage is not stated.
- A-04 (Minor): Fig. S1 outlines a WS2 flake over part of the WSe2/CrI3 region in both devices; nothing else mentions it.
- B-07 (Minor): ΔE_SW is the difference of the two redshift curves, so their resemblance is not independent evidence.
- C-06 (Minor): fitted amplitudes without widths do not show a transfer of spectral weight.
- C-07 (Minor): the crossover to conduction-band dominance is not established.
- C-10 (Minor): "control parameters for the hybridization" assumes the mechanism.
- F-02 (Minor): two effects moving together between devices does not identify their origin.
- F-05 (Minor): the data DOI 10.5281/zenodo.25315893 was not registered when checked.
- A-02 (Cosmetic): the D arrow in Fig. 1a disagrees with the sign given by the Methods formula and needed by Fig. 1c.
- F-04 (Cosmetic): the works cited for "2 meV, about 10 T" report about 3.5 meV or 13 T.
- Also: the X0 dip in Fig. 5b lies near 1.729 eV, about 10 meV above other panels (E-04); the field history of the 1.6 T and 1.8 T data is not stated (C-08).

## 6. References

Refs. 14, 19, 20, 21, 26, 27, 31 support their use. Refs. 17, 18 and 40 support it in part (other number, or other material and carrier sign). Ref. 28 was read as an abstract, which supports it. Ref. 37 could not be read [C-012]. The passage of ref. 33 relevant to type-II alignment was not located [C-013]; ref. 17 carries that statement. Most sources were read as preprints.

## 7. Methods

Sound: two helicities with MCD to identify magnetic states, hysteresis as an internal control, listed fit bounds, raw maps and a second device. Gaps: no uncertainties; unexplained differences between data sets; no reference region without CrI3; hBN thicknesses, twist angle and WS2 role unstated; threshold extraction not described; data not yet reachable.

## 8. What would settle the open questions

The first three resolve the Major findings.

1. Plot the charge-transfer resonance energy and width against D, with fits with and without it (I-3).
2. Quote the splitting gain with reference field and uncertainty, repeated in the time-reversed state, and explain the Fig. 2 offsets (I-1).
3. Sweep D on WSe2 away from CrI3; state the threshold criterion and convert gate voltage to energy from the capacitance (I-2).
4. State the stacking order including WS2 and mark the measured spot.
5. Publish the data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: extra transition and 1.6 meV step at high D | established |
| B-02: it is the middle-layer reversal | established |
| B-03: valley-independent, D-tunable shift | established |
| C-03: evidence for enhanced valence-band hybridization | established in part |
| C-04: charge-transfer exciton, conduction-band hybridization | established in part |
| C-08: earlier redshift onset in the FM state | established |
| C-09: internal order modifies hybridization (suggestion) | established |
| D-01: 50 % enhancement, 2 to 3 meV | established in part |
| D-02: without changing magnetic configuration | established |
| E-01: two thresholds are the two valence bands | established |
| E-03: threshold separation supports valence-band contribution | established |
| F-01: reproduced in a second sample | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-field valley splitting of about -2 meV | 1 | Partially Supported | Minor | High |
| A-02 | Independent control of V_G and D | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | Gate-voltage response: electron side inert, hole side shows X+ | 1 | Supported | none | High |
| A-04 | Device composition | 1 | Partially Supported | Minor | Medium |
| B-01 | Additional transition at high D | 2 | Supported | none | High |
| B-02 | Outer transition is the middle-layer reversal | 2 | Supported | none | High |
| B-03 | Valley-independent, D-tunable shift from the middle layer | 2 | Supported | none | Medium |
| B-04 | Shifts cancel in ΔE | 1 | Supported | none | High |
| B-05 | WSe2 senses CrI3 beyond the interfacial layer | 2 | Supported | none | High |
| B-06 | D dependence of ΔE_SW | 2 | Supported | none | High |
| B-07 | Shift follows the redshift, suggesting a link to hybridization | 2 | Partially Supported | Minor | Medium |
| C-01 | Redshift at positive D | 1 | Supported | none | High |
| C-02 | Derivative grows negative, then partly recovers | 1 | Supported | none | High |
| C-03 | Evidence for enhanced spin-selective VB hybridization | 2 | Partially Supported | Major | Medium |
| C-04 | Charge-transfer exciton and growing CB hybridization | 2 | Partially Supported | Major | Medium |
| C-05 | X0 loses and X_CT gains amplitude | 1 | Supported | none | Medium |
| C-06 | Redistribution of spectral weight | 2 | Unsupported | Minor | Medium |
| C-07 | Crossover to CB-dominated regime | 2 | Unsupported | Minor | Medium |
| C-08 | FM alignment brings the redshift in at smaller D | 2 | Supported | none | Medium |
| C-09 | Internal order modifies the interlayer hybridization (suggestion) | 2 | Supported | none | Medium |
| C-10 | Two control parameters for the hybridization | 2 | Partially Supported | Minor | Medium |
| D-01 | 50 % electrical enhancement of the valley splitting | 2 | Partially Supported | Major | Medium |
| D-02 | Enhancement without changing the magnetic configuration | 2 | Supported | none | Medium |
| D-03 | Tunability robust over gate voltage | 1 | Supported | none | High |
| D-04 | Maximum splitting of 3.5 meV | 1 | Supported | none | Medium |
| D-05 | Hole-doped behaviour | 1 | Supported | none | High |
| D-06 | Blueshift on hole doping from screening | 1 | Supported | none | Medium |
| D-07 | Agreement with theory | 1 | Supported | none | Medium |
| E-01 | Two MCD features assigned to the two valence-band fillings | 2 | Supported | none | Medium |
| E-02 | Threshold separation increases at positive D | 2 | Supported | none | Low |
| E-03 | Threshold separation as evidence for VB contribution to ΔE | 2 | Supported | none | Low |
| E-04 | Spectra support the filling assignment | 1 | Supported | none | Medium |
| F-01 | Reproduction in a second sample | 2 | Supported | none | Medium |
| F-02 | Common origin of the two effects | 2 | Unsupported | Minor | Medium |
| F-03 | Electrical tunability was not yet established experimentally | 1 | Supported | none | Medium |
| F-04 | Cited equivalence of 2 meV to about 10 T | 1 | Partially Supported | Cosmetic | High |
| F-05 | Data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | D. Zhong et al., Layer-resolved magnetic proximity effect in van der Waals heterostructures, Nat. Nanotechnol. 15, 187 (2020) | full_text | confirmed |
| C-002 | N. Kuhn et al., Magnetic proximity beyond the interface: Layer-sequence-dependent exchange in WSe2/CrI3 heterostructures, Phys. Rev. Mater. 10, 114004 (2026) | full_text | confirmed |
| C-003 | K. Zollner, P. E. Faria Junior, J. Fabian, Proximity exchange effects in MoSe2 and WSe2 heterostructures with CrI3: Twist angle, layer, and gate dependence, Phys. Rev. B 100, 085128 (2019) | full_text | confirmed |
| C-004 | K. Zollner, P. E. Faria Junior, J. Fabian, Strong manipulation of the valley splitting upon twisting and gating in MoSe2/CrI3 and WSe2/CrI3 van der Waals heterostructures, Phys. Rev. B 107, 035112 (2023) | full_text | confirmed |
| C-005 | D. Zhong et al., Van der Waals engineering of ferromagnetic semiconductor heterostructures for spin and valleytronics, Sci. Adv. 3, e1603113 (2017) | full_text | confirmed |
| C-006 | K. L. Seyler et al., Valley manipulation by optically tuning the magnetic proximity effect in WSe2/CrI3 heterostructures, Nano Lett. 18, 3823 (2018) | full_text | confirmed |
| C-007 | A. Chernikov et al., Electrical tuning of exciton binding energies in monolayer WS2, Phys. Rev. Lett. 115, 126802 (2015) | full_text | confirmed |
| C-008 | A. Srivastava et al., Valley Zeeman effect in elementary optical excitations of monolayer WSe2, Nat. Phys. 11, 141 (2015) | full_text | confirmed |
| C-009 | L. Ciorciaro et al., Observation of Magnetic Proximity Effect Using Resonant Optical Spectroscopy of an Electrically Tunable MoSe2/CrBr3 Heterostructure, Phys. Rev. Lett. 124, 197401 (2020) | full_text | confirmed |
| C-010 | J. Choi et al., Asymmetric magnetic proximity interactions in MoSe2/CrBr3 van der Waals heterostructures, Nat. Mater. 22, 305 (2023) | full_text | confirmed |
| C-011 | J. Xie et al., Electric field mediated large valley splitting in the van der Waals heterostructure WSe2/CrI3, Jpn. J. Appl. Phys. 58, 010906 (2019) | abstract | confirmed |
| C-012 | M.-C. Heißenbüttel, T. Deilmann, P. Krüger, M. Rohlfing, Valley-dependent interlayer excitons in magnetic WSe2/CrI3, Nano Lett. 21, 5173 (2021) | metadata | unverified |
| C-013 | Z. Zhang et al., Valley splitting in the van der Waals heterostructure WSe2/CrI3: The role of atom superposition, Phys. Rev. B 99, 115441 (2019) | full_text | unverified |

## Appendix C: Limits of this review

- Ref. 37 was not read; ref. 28 only as an abstract; most other sources as preprints.
- The text of the two corrections to ref. 21 could not be fetched.
- The data deposit could not be opened, so no raw spectrum was refitted. Curve values come from the vector paths of the figures; map values from colour.
- The Stark and interlayer-dipole estimates are the reviewer's order-of-magnitude judgements, not verified against a source. The ad hoc checklist items rest on unverified judgement.
- No person has checked this review.
