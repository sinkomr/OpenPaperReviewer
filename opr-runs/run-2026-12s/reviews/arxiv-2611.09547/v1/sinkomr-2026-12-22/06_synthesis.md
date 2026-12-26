# Review of "Josephson current along the domain walls in Weyl fully compensated ferrimagnet Ti2MnAl."

| | |
|---|---|
| Paper | arXiv:2611.09547v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports supercurrent between Nb strips 2 µm apart under a pressed Ti2MnAl flake, an Ic(B) that looks different for field normal and parallel to the plane, and concludes that chiral states along magnetic domain walls carry the current. The zero-resistance state and its suppression by temperature and field are shown. The domain-wall chiral mechanism is not established: no measurement is specific to walls, chirality or surface channels, and the two preprints cited for wall states carrying supercurrent do not contain them. Several numbers also disagree between figures, and the "equidistant" oscillations are not equidistant.

**In plain language.** Two superconducting strips pass a resistance-free current through a magnetic crystal resting on them. The authors say this current runs along boundaries between tiny magnetic regions. The measurements do not show that. They show that a supercurrent flows and changes irregularly with magnetic field, which many ordinary causes could also produce.

## 2. What the paper establishes

- Zero differential resistance between Nb leads patterned 2 µm apart, vanishing on warming and in field (B-01, B-02, B-03, C-01). Measurements extend to 30 mK with four-point lock-in detection.
- A clockwise low-field loop of a few µemu in two flakes at one field angle, absent at the other (A-02, A-03).
- Calculations in the cited literature predict ordered Ti2MnAl to be a compensated Weyl semimetal (E-01).
- Raw Ic(B) points are shown beside the smoothed curves, which lets the scatter be judged.

## 3. Main problems

### 3.1 Critical

#### I-1: The domain-wall chiral-state mechanism is not established (D-03, D-04, D-05, D-06)

The argument (abstract, IV, V, Fig. 7) rests on anisotropy, range, fluctuations and magnetometry, and each has other explanations (I-2, I-3, I-5, I-6, I-7). The step "wall states carry supercurrent" cites refs 38 and 39. Ref. 38 is about triplet pairing at altermagnet textures and ref. 39 about edge states at the physical boundaries of kagome antiferromagnet ribbons [C-002, C-001]. Refs 40-43 concern a kagome ferromagnet, Mn3Sn, or no Chern physics [C-003 to C-006]; none treats Ti2MnAl. Ti2MnAl is predicted to be a Weyl semimetal [C-009], so wall states would coexist with gapless bulk states, and no wall calculation is given for it. No Ic(B) is computed for Fig. 7, and walls spread over tens of micrometres would give structure on a millitesla scale or finer, not a 0.09 T period (the unrepeated fine scatter does not test this). **Resolves it:** supercurrent or wall imaging on a measured device, a length series, a non-topological control and a calculation for Ti2MnAl.

### 3.2 Major

#### I-2: Geometry is not excluded as the source of the anisotropy, and the current distribution is not determined (C-02, D-02)

The flake spans tens of micrometres along the strips (about 50 µm in the Fig. 1 inset design; p.3 gives ≈100 µm flakes). A uniform 50 µm x 2 µm junction has a normal-field period Φ0/(W L) ≈ 20 µT, while in-plane field threads only L times a depth. Orientation dependence is therefore expected from geometry, and equal suppression near 1 T does not test it. Ic surviving to 0.4 T means the phase-coherent current is confined to widths of order Φ0/(B L) ≈ 3 nm, or the true link is much shorter than assumed. A uniform current is excluded; the actual distribution is not found. **Resolves it:** fine-step Ic(B) near zero and current-density reconstruction, with a reference flake.

#### I-3: The data sets do not agree with one another (B-04, C-06)

Fig. 3(a) (30 mK-1.2 K) gives a zero-resistance half-width of about 0.19 mA and resistance near 9 Ω; Figs. 3(b) and 4 (1.4 K) give about 0.09 mA and 18-20 Ω. Smoothed Ic at zero field is about 52 µA in Fig. 5(a) and 80 µA in Fig. 5(b), and normalising each in Fig. 6 hides this. Zero field is one condition, so something besides orientation differed. The 1 T normal-field curve of Fig. 4(a) also breaks down near 0.04-0.05 mA, above the Fig. 5(a) values already at 0.5 T. Fig. 3(a) does show stability within the 30 mK-1.2 K run; the paper does not show it across figures. **Resolves it:** device and cooldown for every panel, and both orientations in one cooldown.

#### I-4: The oscillation analysis does not hold (C-07, C-09, C-10)

Marked minima in Fig. 6 are spaced 0.03-0.20 T (normal) and 0.08-0.56 T (parallel). A straight line through minimum position against index is obtained for any ordered list. The quoted areas match Φ0 = h/4e; with h/2e they are twice as large (C-08). The "near the surface" and "10 nm channel spacing" readings rest on these periods, and ref. 70 gives no 10 nm domain size [C-008]. **Resolves it:** a periodogram of repeated raw sweeps.

#### I-5: Fraunhofer form and fluctuations are stated more strongly than shown (C-04, C-05)

The smoothed parallel-field curve has a broad maximum, no nodes and a weak side lobe. Its smoothing is not stated and no fit is given. The scatter is large but no repeated field sweep shows it is a function of field; flux motion in the Nb strips or magnetic switching would look the same. **Resolves it:** overlaid sweeps and a fit to raw data.

#### I-6: A 2 µm surface link is not demonstrated (B-06, B-07)

eIcRn ≈ 1.6 meV, about 1.2 Δ(Nb). For a long diffusive junction eIcRn = 10.82 E_Th with E_Th << Δ [C-016]; reaching this value over 2 µm would need a diffusion constant of order 1 m²/s or more. A ballistic E_Th = ħv/L is about 0.07-0.3 meV for v = 2e5-1e6 m/s. These are order-of-magnitude estimates, sensitive to L (E_Th varies as 1/L² or 1/L) and to Rn (factor 2 between figures, though IcRn agrees). A continuous Nb short is disfavoured by the field and temperature data (the field test is the one ref. 28 states [C-014]), but a short local link is not. The absence of bulk current is asserted with no ξ or resistivity. **Resolves it:** Ic and Rn against gap length, and transport parameters of the crystals.

#### I-7: Crystal order and magnetic state are not established (A-01, A-05, A-06)

The F-43m ordering reflections 111 and 200 are not resolved in Fig. 1 (expected weak, about 2.5% of 220 by a rough estimate, so this is marginal rather than a proof of disorder). Magnetometry shows almost no net moment at 80 K, which a paramagnetic metal would also give. The inverted loop is consistent with walls, by analogy to one insulating pyrochlore below 0.5 K [C-007], but does not identify them. **Resolves it:** refined long-count XRD, neutron or XMCD data and domain imaging.

## 4. Minor and cosmetic points

- A-04: "below 150 K" rests on 80 K and 150 K only.
- B-05: many dV/dI resonances lie above 2Δ/e (about 2.7 mV) and cannot be subharmonic gap structure.
- C-03: the spread of the 10 sweeps is not shown.
- C-08: quoted areas are half the h/2e values.
- D-01: protection as the cause of long range is stated more firmly than shown.
- D-07: the in-plane field direction relative to the current is not given.
- D-08: Fig. 6 has a local maximum, not a minimum, at zero normal field.
- D-09: domain-wall dynamics are offered without a test.
- D-10 (cosmetic): p.6 says "Nb-CrSb-Nb" for Nb-Ti2MnAl-Nb.
- E-02: refs 35-36 are theory and ref. 37 infers textures from transport.
- E-03: the hysteresis precedent is a single compound.

## 6. References

- Support their use: 35, 36 (predictions), 28 (short-circuit test; Mn3Ge result), 63.
- In part: 37, 40, 43, 49, 69, 24.
- Do not support the use made: 38, 39, 41, 42, 67, 70.
- Not read: 47 (bibliographic record only); 29 and refs 17-23 (other than what is noted) were not opened.

## 7. Methods

Sound: flake transfer without lithography on the crystal, dilution-temperature four-point lock-in transport, holder check in magnetometry, raw Ic points shown. Gaps: ordering not refined; magnetometry on bulk pieces at 80-150 K; junction width, device count and cooldowns not stated; Ic(B) smoothing and repeatability not given; interferometry analysis ignores width, penetration and flux focusing; no data statement.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical finding.

1. Ic and Rn against gap length on one flake, with device and cooldown labels.
2. Fine-step, repeated Ic(B) in both orientations in one cooldown, with current-density reconstruction.
3. Scanning SQUID, MFM or equivalent imaging of walls and current on a measured device, plus a non-topological reference flake.
4. A calculation of domain-wall states in Ti2MnAl and of the Ic(B) they would give.
5. Refined XRD, neutron or XMCD data.

The mechanism would be falsified by current that scales and images like a bulk or local contact, by a reference non-topological flake giving the same Ic(B), or by walls not spanning the gap.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Josephson effect between contacts 2 µm apart | established |
| C-06: Ic(B) differs between field orientations | established in part |
| C-05: Fraunhofer-like pattern in parallel field | established in part |
| C-04: field-controlled aperiodic fluctuations | established in part |
| D-02: non-trivial current distribution | established in part |
| D-03: chiral domain-wall states carry the current | not established |
| A-06: magnetometry reveals domain walls | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase and space group | 1 | Partially Supported | Major | Medium |
| A-02 | Low-field non-linearity | 1 | Supported | none | Medium |
| A-03 | Inverted hysteresis | 2 | Supported | none | Medium |
| A-04 | Temperature insensitivity | 1 | Partially Supported | Minor | Medium |
| A-05 | Compensated ferrimagnetic state | 2 | Partially Supported | Major | Medium |
| A-06 | Domain walls from magnetometry | 2 | Partially Supported | Major | Medium |
| B-01 | Josephson effect over 2 µm | 2 | Supported | none | Medium |
| B-02 | Temperature range | 1 | Supported | none | High |
| B-03 | Temperature independence below 1.2 K | 1 | Supported | none | Medium |
| B-04 | Device stability | 1 | Partially Supported | Major | Medium |
| B-05 | Resonances as multiple Andreev reflection | 1 | Partially Supported | Minor | Medium |
| B-06 | No Nb short | 2 | Partially Supported | Major | Medium |
| B-07 | No bulk Josephson current | 2 | Unsupported | Major | Medium |
| C-01 | Same suppression field | 1 | Supported | none | Medium |
| C-02 | Lead geometry insignificant | 2 | Unsupported | Major | Medium |
| C-03 | Repeatability of Ic | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | Field-controlled fluctuations | 2 | Partially Supported | Major | Medium |
| C-05 | Fraunhofer pattern in parallel field | 2 | Partially Supported | Major | Medium |
| C-06 | Orientation dependence of Ic(B) | 2 | Partially Supported | Major | Medium |
| C-07 | Equidistant oscillations | 2 | Contradicted | Major | High |
| C-08 | Effective area | 1 | Contradicted | Minor | High |
| C-09 | Current near the surface | 3 | Unsupported | Major | Medium |
| C-10 | Channel spacing and domain size | 2 | Unsupported | Major | High |
| D-01 | Topological protection and range | 1 | Partially Supported | Minor | Low |
| D-02 | Non-trivial current distribution | 2 | Partially Supported | Major | Medium |
| D-03 | Chiral states along domain walls carry the current | 3 | Unsupported | Critical | High |
| D-04 | Wall states from Chern numbers | 2 | Partially Supported | Major | Medium |
| D-05 | Wall states carry supercurrent | 3 | Unsupported | Major | High |
| D-06 | Channels giving squid-like oscillations | 3 | Unsupported | Major | High |
| D-07 | No phase in parallel field | 2 | Partially Supported | Minor | Medium |
| D-08 | 0 and π junction competition | 2 | Contradicted | Minor | Medium |
| D-09 | Domain-wall dynamics and fluctuations | 2 | Unsupported | Minor | Medium |
| D-10 | Wrong material named | 1 | Contradicted | Cosmetic | High |
| E-01 | Weyl semimetal prediction | 1 | Supported | none | High |
| E-02 | Spin textures demonstrated | 2 | Partially Supported | Minor | High |
| E-03 | Precedent for inverted hysteresis | 2 | Partially Supported | Minor | High |
| E-04 | Earlier Mn3Ge work | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jin-Xing Hou, Yan-Song Song, James Jun He, Song-Bo Zhang, Nonreciprocal Superconducting Transport from Chiral Edge States, arXiv:2607.18159 (2026) (arXiv:2607.18159) | full_text | confirmed |
| C-002 | Yasir Dar, Mathias S. Scheurer, Constantin Schrade, Altermagnetic spin textures coupled to superconductors: Domain wall spin-triplet superconductivity and supercurrent-induced torques, arXiv:2607.15249 (2026) (arXiv:2607.15249) | full_text | confirmed |
| C-003 | Akihiro Ozawa et al., Magnetic Weyl semimetals: Interplay of band topology and magnetism, arXiv:2603.22568 (2026) (arXiv:2603.22568) | full_text | confirmed |
| C-004 | Naimo Davier, Revaz Ramazashvili, Electron states bound to a texture in a Neel antiferromagnet, Phys. Rev. B 109, 224425 (2024) (doi:10.1103/PhysRevB.109.224425) | full_text | confirmed |
| C-005 | Vishesh Saxena et al., Strain-driven domain wall network with chiral junctions in an antiferromagnet, Nature Communications 16, 10808 (2025) (doi:10.1038/s41467-025-66700-0) | full_text | confirmed |
| C-006 | Jianpeng Liu, Leon Balents, Anomalous Hall effect and topological defects in antiferromagnetic Weyl semimetals: Mn3Sn/Ge, Phys. Rev. Lett. 119, 087202 (2017) (arXiv:1703.08910) | full_text | confirmed |
| C-007 | L. Opherden et al., Inverted hysteresis and negative remanence in a homogeneous antiferromagnet, Phys. Rev. B 98, 180403 (2018) (arXiv:1802.04610) | full_text | confirmed |
| C-008 | Sang-Wook Cheong et al., Seeing is believing: visualization of antiferromagnetic domains, npj Quantum Materials 5, 3 (2020) (doi:10.1038/s41535-019-0204-x) | full_text | confirmed |
| C-009 | Wujun Shi et al., Prediction of a magnetic Weyl semimetal without spin-orbit coupling and strong anomalous Hall effect in the Heusler compensated ferrimagnet Ti2MnAl, Phys. Rev. B 97, 060406 (2018) (arXiv:1801.03273) | full_text | confirmed |
| C-010 | J. Noky et al., Strong anomalous Nernst effect in collinear magnetic Weyl semimetals without net magnetic moments, Phys. Rev. B 97, 220405 (2018) (arXiv:1803.03439) | full_text | confirmed |
| C-011 | V. D. Esin et al., Spin-dependent transport through a Weyl semimetal surface, Phys. Rev. B 101, 155309 (2020) (arXiv:2002.02673) | full_text | confirmed |
| C-012 | Maarten J.G. Kamphuis et al., Induced superconductivity in selective-area grown SnTe devices, arXiv:2609.15778 (2026) (arXiv:2609.15778) | full_text | confirmed |
| C-013 | J. C. Cuevas, F. S. Bergeret, Magnetic interference patterns and vortices in diffusive SNS junctions, Phys. Rev. Lett. 99, 217002 (2007) (arXiv:0707.2460) | full_text | confirmed |
| C-014 | Kun-Rok Jeon et al., Long-range supercurrents through a chiral non-collinear antiferromagnet in lateral Josephson junctions, Nature Materials 20, 1358 (2021) (doi:10.1038/s41563-021-01061-9) | full_text | confirmed |
| C-015 | P. V. Lukashev et al., Effect of atomic disorder on electronic, magnetic and electron-transport properties of Ti2MnAl, J. Alloys Compd. 895, 162625 (2022) (doi:10.1016/j.jallcom.2021.162625) | metadata | unverified |
| C-016 | P. Dubos et al., Josephson critical current in a long mesoscopic S-N-S junction, Phys. Rev. B 63, 064502 (2001) (doi:10.1103/PhysRevB.63.064502) | full_text | confirmed |
| C-017 | Sean Hart et al., Induced superconductivity in the quantum spin Hall edge, Nature Physics 10, 638 (2014) (doi:10.1038/nphys3036) | full_text | confirmed |

## Appendix C: Limits of this review

No supplementary material exists and no raw data were available; all values were read from rendered figures. Ref. 47 was reached only as a record; ref. 29 and most of refs 17-23 and background references were not opened. The junction width is scaled from a schematic inset that the paper labels as the sample design. IcRn, period and XRD intensity figures are this review's order-of-magnitude estimates. Refs read as preprints may differ from published versions.
