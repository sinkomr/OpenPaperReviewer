# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn$_3$Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087, v1 (8 Dec 2026); 5 pages, 4 figures, no supplement |
| Notices on the paper | none found on the arXiv landing page (checked in Phase 0) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: technique and claim checklist cards removed for an ablation test; only the 7 core cards were used) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run by a single agent in one context, with no sub-agents, as part of a controlled comparison test.

## 1. Summary

The paper reports terahertz (THz) emission from a single 30 nm film of Mn2.86Ga on MgO(110), with the kagome planes standing normal to the substrate. It reads the field-odd emission (E perpendicular to B, polarity reversing with field, independent of pump polarization, unchanged on flipping the sample) as a bulk anomalous Nernst effect (ANE) driven by the magnetic octupole. It also reads three further features that way: a hysteresis loop with remanence for the easy-plane field, a linear response for the hard-axis field, and a zero-field emission that rotates with the crystal. What holds is the observation itself: a robust, clean emission with the stated symmetries, persisting to 300 K. What does not hold is the identification. The same symmetry fingerprints are produced by the ordinary photo-Nernst effect, which the authors' own ref. [32] shows in non-magnetic metals in the same setup, and by dipole emission from the weak net moment that is locked to the octupole. None of the tests that would separate these (pump-direction reversal, fluence or thickness series, a non-magnetic or above-T_N reference, or a comparison with dc transport and magnetometry of the same film) is reported. The film's magnetic state at 10 K is also not measured. The most important single reason is that the octupole origin is inferred from symmetry alone, and symmetry cannot tell the octupole from the net moment or from the ordinary Nernst response.

**In plain language.** The authors shine a laser on a thin antiferromagnetic metal film and detect a THz pulse whose direction follows an applied magnetic field and the orientation of the crystal. They say the pulse comes from a heat-driven sideways current set by a hidden magnetic pattern (the octupole). The pulse is real and well measured, but the evidence given would look much the same if the pulse came from the ordinary heat-driven sideways current of any metal in a magnetic field, or from the tiny net magnetization that the pattern carries. The paper does not carry out the experiments that tell these apart.

## 2. What the paper establishes

- A reproducible THz pulse from a single Mn3Ga film, above the substrate, with polarity reversing with the field and no dependence on the pump polarization (C-01, C-02, C-03, C-04). The pulse persists to 300 K in an applied field (F-02, headline; F-01).
- A zero-field signal and a hysteresis loop with finite remanence for the easy-plane field (D-01, headline; D-02, C-06). Because the ordinary Nernst effect needs a field, the zero-field part cannot come from it (C-06).
- A linear field-odd response with no hysteresis or saturation for the hard-axis field (D-05), a distinct waveform shape for the two geometries (D-06), and a flat field-even component (D-09).
- The azimuth patterns at 0 and 7 T are as stated: 360-degree periodic at 0 T and 180-degree periodic at 7 T (E-01, E-02), and a field-aligned free magnetization is excluded as the sole source (E-06).
- Methods done well: an in situ capped film with a substrate reference at several conditions; a recomputable XRD indexing (B-02, positions recomputed to 38.8 and 83.4 degrees, matching Fig. 1b); and Fig. 4b ratios that recompute (F-01). The standard ANE form (C-08) and the background statements (A-01, A-02, A-04) are sound.

## 3. Main problems

### 3.1 Critical

None. Every headline claim that does not fully stand has a narrower form that does, so each is Major rather than Critical.

### 3.2 Major

**M1. The bulk-ANE assignment is not isolated from the ordinary photo-Nernst effect (C-09, headline; D-04, D-07).** Field-odd, E perpendicular to B, pump-polarization independent, polarity flipping with the sample, linear-then-sublinear in B and a large drop from 10 to 300 K are all reported for non-magnetic Pt, W and Ta in the authors' own ref. [32] (C-002). Ref. [35] (C-001) states that sample flipping alone cannot separate a bulk ANE from demagnetization or Hall-type emission and calls for pump-direction reversal and a thickness series. The paper has no fluence series (0.25 mJ/cm2 only), no thickness series, no pump-direction reversal and one film. Resolve with these tests and with a non-magnetic or paramagnetic reference film of the same stack.

**M2. Dipole emission is dismissed without support (C-07).** The claim that dipole radiation is negligible rests on a small net moment [27, 28] and on [38, 39]. A small moment is not zero, it has the same symmetry as the octupole-driven signal, and ref. [22] (C-008) found a magnetic-dipole contribution in Mn3Sn films. Ref. [35] says pump-direction reversal is the discriminating test.

**M3. The octupole is not separated from the weak moment locked to it (E-05, D-03, D-07).** The weak moment is slaved to the octupole and the field couples to it (D-03), so field-odd, easy-plane and crystal-locked behaviour is predicted equally by a net-magnetization source. The data exclude only a free magnetization aligned to the field (E-06). The six easy axes, and the fact that the kagome plane contains the film normal so that only one in-plane component of K can radiate, are not used in the analysis. A joint Ex and Ey fit with six axes would test it.

**M4. The film's magnetic state is unmeasured (A-03, A-06, B-01).** x = 0.14 (about 74.1 at% Mn) lies outside the Mn3-xGa range of the cited bulk study [43] (C-004, x = 0.2 to 0.65), which reports a low-temperature structural transition and metamagnetic behaviour for Mn-rich samples. Niida [42] (C-005) reports a distortion below 170 K. No T_N, magnetometry, dc Hall or neutron data are shown for the film, and only theta-2theta XRD was taken. The 10 K state, and the assumption that the octupole survives to cryogenic temperature, rest on other compositions.

**M5. The "zero-field readout" is confounded with field-even emission (E-08, E-07, headline).** In Fig. 2d the field-even, crystal-locked part at 0 T (about 1.8) is comparable to the 0 T angular amplitude (about 1.1 to 1.7). A rotating signal at 0 T may therefore be crystal-locked emission that does not depend on the remanent state. E-07 is blocked by E-08. Resolve by preparing opposite remanent states and taking the half-difference of the angular scans, then showing that this difference follows the octupole.

**M6. The significance claim goes beyond the data (F-08, headline; A-06, headline).** One film at one fluence cannot establish a general contact-free octupole readout. Earlier single-layer Mn3Sn emission was already tied to spin structure ([22], C-008), so the novelty statement holds only in a narrower form (octupole-driven ANE in Mn3Ga).

## 4. Minor and cosmetic points

- Thickness: 30 nm exceeds the 22 nm penetration depth reported for Mn3Sn at 1.55 eV [37] (C-003) by a factor 1.4, so the intensity left at the back is exp(-30/22) = 0.26 (C-05).
- The high-field rise (D-04), the slower dynamics for the hard axis (D-08) and the field-even part (D-10) are offered as explanations that are not tested.
- The flat-in-temperature scattering argument (F-04) and the attribution of the temperature drop to a shrinking gradient (F-05, where the authors' own Pt simulation gives only a 6% change over the range) are asserted. The related Mn3Sn Hall and thermoelectric conductivities are strongly temperature dependent ([10], C-017). The kink near 190 K is attributed to transitions seen in other compositions at 160 to 170 K (F-07).
- At 90 and 270 degrees both channels fall to near zero, which a constant-magnitude 180-degree flip does not predict (E-03, E-04).
- No error bars anywhere, and a single film. Fig. 1e inset: the amplitude near 5 does not match the peak (about 3.8) or the peak-to-peak (about 8.6) of the waveform above it (recorded as an unresolved reading question).
- The omission of [22]'s superdiffusive-spin-current finding (A-05), the substrate trace at one field only (B-04), and the capping statement attributed to [31] not opened (B-03, Cosmetic, Cannot Evaluate).
- Two uncited related works: Awari et al. (C-022, Mn3-xGa terahertz emission) and Mandal et al. (C-023, Co2MnGa).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

44 of 44 reference records match their identifiers (no notices; one erratum record turned up for ref. 11, not opened, C-024). Full text was read for the refs that decide the review: [32], [35], [37], [43], [28] and [40] (C-001 to C-004, C-006, C-007), which support their use except as follows. [32] undermines the identification rather than supporting it (M1). [43] bears on bulk compositions outside the film's (M4). [28] gives a weak moment of 0.002 to 0.05 mu_B per f.u. in Mn2.4Ga crystals, not the film. Abstracts only: [22], [23], [24], [27], [29], [36], [38], [39], [10], [11], [3], [6], [41], [44], [42] (see Appendix B). Metadata only, status unverified: [9] (C-025), [26] (C-026), [31] (C-027), [17] (C-028), [34] (C-029). [33] (C-030) was opened at the abstract and does not settle the statement that it is cited for, so it is unverified for that use.

## 7. Methods

Seven topics were examined in `05_methods.md`. The sound practice includes the stated Mn composition method, the substrate reference traces, the field-reversal and sample-flip checks, and the recomputable XRD positions. The gaps are the absent supplement, absent error bars, a single fluence, no pump-direction reversal, no thickness series and no characterization of the film's magnetism. No verdict changed during the methods pass.

## 8. What would settle the open questions

In order of decisiveness; the first four together would resolve M1, M2 and M3.

1. Pump-direction reversal (film side versus substrate side excitation) at fixed field. Sample flipping alone cannot separate ANE from other sources [35].
2. A fluence series and a thickness series (for example 10 to 60 nm), with the sign and the scaling of the amplitude.
3. A non-magnetic or above-T_N reference with the same stack and cryostat, and the same field and temperature series, to bound the ordinary photo-Nernst response.
4. Magnetometry, dc Hall and dc Nernst of the same film from 10 to 300 K, including T_N and any low-temperature transition, with temperature-dependent diffraction.
5. Half-differenced angular scans after opposite remanent preparations (resolves M5).
6. A joint Ex and Ey fit with the six easy axes and the film geometry, with confidence intervals, replacing the cos 2 phi reference curves.
7. Repeats on several films with error bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: first demonstration of octupole-driven ANE terahertz emission from a kagome antiferromagnet | established in part |
| C-09: sample flipping and symmetry identify a bulk anomalous Nernst effect | established in part |
| D-01: easy-plane field gives a hysteresis loop with remanence | established |
| D-07: hard-axis field gives a linear response from spin canting | established in part |
| E-05: the emission follows the octupole, not a net magnetization | established in part |
| E-07: zero-field emission follows the octupole orientation (contact-free readout) | established in part |
| F-02: emission persists to 300 K in field | established |
| F-08: significance, contact-free octupole readout in a single film | established in part |

No recommendation in a journal's terms was asked for and none is given.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Standard background; cluster-multipole theory gives AHE without net magnetization. Mn3Ga moment is small but not zero. | 1 | Supported | - | Medium |
| A-02 | Literature range 430 to 480 K for Mn-Ga; about 470 K fits Mn-rich compositions. Film TN not measured. | 1 | Supported | - | Medium |
| A-03 | Order at 10 K shown for Mn2.4Ga crystals; film composition lies outside cited bulk work, which reports low-temperature reconstruction for Mn-rich samples. | 2 | Partially Supported | Major | Medium |
| A-04 | Cited abstract reports epitaxial Mn3Ga films with controlled kagome-plane orientation; consistent with Fig. 1b. | 1 | Supported | - | Medium |
| A-05 | Cited work [22] also reports superdiffusive spin-current emission and spin-structure control in single-layer Mn3Sn, omitted from the description. | 1 | Partially Supported | Minor | Medium |
| A-06 (headline) | No earlier octupole-driven ANE report found, but earlier single-layer Mn3Sn emission was tied to spin structure; present demonstration only partly established. | 2 | Partially Supported | Major | Medium |
| B-01 | Method statement consistent with Fig. 1b; composition uncertainty missing; x = 0.14 lies outside the bulk hexagonal range cited. | 1 | Supported | - | Medium |
| B-02 | Peak positions recomputed (38.8 and 83.4 degrees) agree; out-of-plane orientation supported; in-plane epitaxy not shown. | 1 | Supported | - | Medium |
| B-03 | Cited source not opened and no capping test shown; the claim affects no conclusion. | 1 | Cannot Evaluate | Cosmetic | Low |
| B-04 | Substrate trace smaller than film at 7 T; field independence shown only for one field. | 1 | Partially Supported | Minor | Medium |
| C-01 | Clear 7 T pulse and a 0 T signal above the substrate trace, with a hysteresis loop. | 1 | Supported | - | High |
| C-02 | LP, LCP and RCP waveforms coincide and the angle scan is flat at 10 K and 7 T; one condition, no error bars. | 2 | Supported | - | Medium |
| C-03 | Waveform inverts with field. | 1 | Supported | - | High |
| C-04 | Same polarity on flipping; an interface-following contribution is not dominant. | 2 | Supported | - | Medium |
| C-05 | Flip invariance supports a pump-fixed gradient; 30 nm exceeds a Mn3Sn penetration depth of 22 nm by only a factor 1.4. | 2 | Partially Supported | Minor | Medium |
| C-06 | Ordinary Nernst needs a field; zero-field signal and remanent loop exclude it for that part. | 1 | Supported | - | High |
| C-07 | Negligible dipole emission asserted; net moment is small but nonzero, same symmetry as the signal, and pump-direction reversal was not done. | 2 | Unsupported | Major | Medium |
| C-08 | Standard anomalous Nernst form; symmetry statement sound. | 1 | Supported | - | Medium |
| C-09 (headline) | Fingerprints also arise from the ordinary photo-Nernst effect and from dipole emission; the anomalous Nernst assignment is consistent but not isolated. | 2 | Partially Supported | Major | Medium |
| D-01 (headline) | Open hysteresis loop and nonzero remanence in the field-odd emission. | 2 | Supported | - | High |
| D-02 | Recomputed 1.5/4.5 = 33%; coercive field about 0.4 T; no uncertainty and an unsaturated reference. | 1 | Supported | - | Medium |
| D-03 | Emission reverses hysteretically; 180 degree octupole switching via Zeeman coupling is assumed, with six easy axes and the film geometry ignored. | 2 | Partially Supported | Major | Medium |
| D-04 | Cause of the high-field rise not shown; the same slope order as the hard-axis response; ordinary photo-Nernst not excluded. | 2 | Unsupported | Minor | Medium |
| D-05 | Linear through zero, no hysteresis or saturation to 6.5 T. | 1 | Supported | - | High |
| D-06 | Waveform shapes visibly differ; no overlay, time zero undefined, amplitude read at different delays. | 1 | Supported | - | Medium |
| D-07 (headline) | Linear response shown; canting-induced ANE has a Mn3Sn dc precedent but ordinary photo-Nernst and field-induced-moment emission are not excluded. | 2 | Partially Supported | Major | Medium |
| D-08 | Slower dynamics is one untested possibility among several for a different waveform. | 1 | Unsupported | Minor | Medium |
| D-09 | Flat field-even component, about 0.3 and 1.8 in the two orientations. | 1 | Supported | - | High |
| D-10 | Two possible origins named, neither tested; the signal is comparable to the field-odd part. | 1 | Unsupported | Minor | Medium |
| E-01 | Sinusoidal 360 degree patterns, phase difference about 100 degrees; no fit parameters; extrema about 30 degrees from 7 T axis positions. | 2 | Supported | - | Medium |
| E-02 | Ey follows /cos phi/ and Ex is 180 degree periodic at 7 T. | 1 | Supported | - | High |
| E-03 | Ey keeps a positive x component; both channels vanish near 90 degrees, which a constant-magnitude 180 degree flip does not predict. | 2 | Partially Supported | Minor | Medium |
| E-04 | Steeper zero crossings are visible; the explanation predicts large Ex near the switching angles, but the data go to zero. | 2 | Partially Supported | Minor | Medium |
| E-05 (headline) | Excludes a field-aligned free magnetization; does not separate the octupole from the weak moment locked to it. | 3 | Partially Supported | Major | Medium |
| E-06 | Ferromagnetic emitters radiate perpendicular to M; angle-independent for M along B. Standard symmetry. | 1 | Supported | - | Medium |
| E-07 (headline) | Zero-field emission rotates with the crystal at 10 K in one film; readout of octupole orientation not calibrated or separated from other sources. | 3 | Partially Supported | Major | Medium |
| E-08 | At 0 T the field-even crystal-locked emission (about 1.8) is comparable to the 0 T amplitude and cannot be separated. | 2 | Partially Supported | Major | Medium |
| F-01 | Recomputed 2.1/8.9 = 23.6% and 0.95/5.8 = 16.4%. | 1 | Supported | - | High |
| F-02 (headline) | Emission visible at 300 K in both orientations, in field. | 1 | Supported | - | High |
| F-03 | Drops of 4.2 and 6.1 against about 10 in heavy metals; different materials; does not discriminate mechanisms. | 1 | Supported | - | Medium |
| F-04 | Asserted; related bulk Hall conductivity varies about 3.5-fold over this range, matching the signal drop. | 2 | Unsupported | Minor | Medium |
| F-05 | Asserted for Mn3Ga; the authors' simulation for Pt gives only 6% gradient change over this range. | 1 | Unsupported | Minor | Medium |
| F-06 | Easy-plane curve steepens near 190 to 220 K; hard-axis nearly linear; read by eye. | 1 | Supported | - | Medium |
| F-07 | Cited transitions are in other bulk compositions at 160 to 170 K; not shown for the film. | 2 | Unsupported | Minor | Medium |
| F-08 (headline) | One film emits THz in field to 300 K and at remanence at 10 K; octupole-state readout and generality not established. | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Feng et al., Anomalous Nernst effect induced terahertz emission in a single ferromagnetic film, Nano Lett. 23, 8171 (2023) (doi:10.1021/acs.nanolett.3c02320) | full_text | confirmed |
| C-002 | L. Wang et al., Efficient photo-Nernst terahertz emission in single heavy-metal films, arXiv:2603.21924 (2026) (arXiv:2603.21924) | full_text | confirmed |
| C-003 | T. Matsuda et al., Ultrafast dynamics of intrinsic anomalous Hall effect in the topological antiferromagnet Mn3Sn, Phys. Rev. Lett. 130, 126302 (2023) (doi:10.1103/physrevlett.130.126302) | full_text | confirmed |
| C-004 | L. Song et al., Composition-controlled magnetoelastic instability and transport evolution in kagome antiferromagnet Mn3-xGa, arXiv:2604.00482 (2026) (arXiv:2604.00482) | full_text | confirmed |
| C-005 | H. Niida, T. Hori, Y. Nakagawa, Magnetic properties and crystal distortion of hexagonal Mn3Ga, J. Phys. Soc. Jpn. 52, 1512 (1983) (doi:10.1143/jpsj.52.1512) | abstract | confirmed |
| C-006 | L. Song et al., Large anomalous Hall effect at room temperature in a Fermi-level-tuned kagome antiferromagnet, Adv. Funct. Mater. 34, 2316588 (2024) (doi:10.1002/adfm.202316588) | full_text | confirmed |
| C-007 | X. Li et al., Field-linear anomalous Hall effect and Berry curvature induced by spin chirality in the kagome antiferromagnet Mn3Sn, Nat. Commun. 14, 1642 (2023) (doi:10.1038/s41467-023-37076-w) | full_text | confirmed |
| C-008 | X. Zhou et al., Orientation-dependent THz emission in non-collinear antiferromagnetic Mn3Sn and Mn3Sn-based heterostructures, Appl. Phys. Lett. 115, 182402 (2019) (doi:10.1063/1.5121384) | abstract | confirmed |
| C-009 | D. Hamara et al., Ultrafast helicity-dependent photocurrents in Weyl magnet Mn3Sn, Commun. Phys. 6, 320 (2023) (doi:10.1038/s42005-023-01440-5) | abstract | confirmed |
| C-010 | Y. Song et al., Ultrafast spin current excitation and controlled terahertz radiation from noncollinear antiferromagnet, Adv. Opt. Mater. 13, 2500210 (2025) (doi:10.1002/adom.202500210) | abstract | confirmed |
| C-011 | Z. H. Liu et al., Transition from anomalous Hall effect to topological Hall effect in hexagonal non-collinear magnet Mn3Ga, Sci. Rep. 7, 515 (2017) (doi:10.1038/s41598-017-00621-x) | abstract | confirmed |
| C-012 | M. Raju et al., Anisotropic anomalous transport in the kagome-based topological antiferromagnetic Mn3Ga epitaxial thin films, Phys. Rev. Mater. 8, 014204 (2024) (doi:10.1103/physrevmaterials.8.014204) | abstract | confirmed |
| C-013 | H. Zhang et al., Tuning terahertz emission generated by anomalous Nernst effect in ferromagnetic metal, Appl. Phys. Rev. 10, 021417 (2023) (doi:10.1063/5.0139197) | abstract | confirmed |
| C-014 | Z. Lan et al., Unveiling of terahertz emission from ultrafast demagnetization and the anomalous Hall effect, Chin. Phys. Lett. 41, 044203 (2024) (doi:10.1088/0256-307x/41/4/044203) | abstract | confirmed |
| C-015 | E. Beaurepaire et al., Coherent terahertz emission from ferromagnetic films excited by femtosecond laser pulses, Appl. Phys. Lett. 84, 3465 (2004) (doi:10.1063/1.1737467) | abstract | confirmed |
| C-016 | M.-T. Suzuki et al., Cluster multipole theory for anomalous Hall effect in antiferromagnets, Phys. Rev. B 95, 094406 (2017) (doi:10.1103/physrevb.95.094406) | abstract | confirmed |
| C-017 | X. Li et al., Anomalous Nernst and Righi-Leduc effects in Mn3Sn: Berry curvature and entropy flow, Phys. Rev. Lett. 119, 056601 (2017) (doi:10.1103/physrevlett.119.056601) | abstract | confirmed |
| C-018 | G.-Y. Guo, T.-C. Wang, Large anomalous Nernst and spin Nernst effects in the noncollinear antiferromagnets Mn3X (X=Sn, Ge, Ga), Phys. Rev. B 96, 224415 (2017) (doi:10.1103/physrevb.96.224415) | abstract | confirmed |
| C-019 | J. Liu, L. Balents, Anomalous Hall effect and topological defects in antiferromagnetic Weyl semimetals: Mn3Sn/Ge, Phys. Rev. Lett. 119, 087202 (2017) (doi:10.1103/physrevlett.119.087202) | abstract | confirmed |
| C-020 | P. Yordanov et al., Generation of terahertz radiation via the transverse thermoelectric effect, Adv. Mater. 35, 2305622 (2023) (doi:10.1002/adma.202305622) | abstract | confirmed |
| C-021 | R. Rouzegar et al., Laser-induced terahertz spin transport in magnetic nanostructures arises from the same force as ultrafast demagnetization, Phys. Rev. B 106, 144427 (2022) (doi:10.1103/physrevb.106.144427) | abstract | confirmed |
| C-022 | N. Awari et al., Narrow-band tunable terahertz emission from ferrimagnetic Mn3-xGa thin films, Appl. Phys. Lett. 109, 032403 (2016) (doi:10.1063/1.4958855) | abstract | confirmed |
| C-023 | R. Mandal et al., Topologically influenced terahertz emission in Co2MnGa with a large anomalous Hall effect, NPG Asia Mater. 16, 30 (2024) (doi:10.1038/s41427-024-00545-9) | abstract | confirmed |
| C-024 | G.-Y. Guo, T.-C. Wang, Erratum: Large anomalous Nernst and spin Nernst effects in the noncollinear antiferromagnets Mn3X, Phys. Rev. B 100, 169907 (2019) (doi:10.1103/physrevb.100.169907) | metadata | unverified |
| C-025 | M. Ikhlas et al., Large anomalous Nernst effect at room temperature in a chiral antiferromagnet, Nat. Phys. 13, 1085 (2017) (doi:10.1038/nphys4181) | metadata | unverified |
| C-026 | E. Krén, G. Kádár, Neutron diffraction study of Mn3Ga, Solid State Commun. 8, 1653 (1970) (doi:10.1016/0038-1098(70)90484-9) | metadata | unverified |
| C-027 | J. T. Newberg et al., Formation of hydroxyl and water layers on MgO films studied with ambient pressure XPS, Surf. Sci. 605, 89 (2011) (doi:10.1016/j.susc.2010.10.004) | metadata | unverified |
| C-028 | T. Kampfrath et al., Terahertz spin current pulses controlled by magnetic heterostructures, Nat. Nanotechnol. 8, 256 (2013) (doi:10.1038/nnano.2013.43) | metadata | unverified |
| C-029 | T. Seifert et al., Efficient metallic spintronic emitters of ultrabroadband terahertz radiation, Nat. Photonics 10, 483 (2016) (doi:10.1038/nphoton.2016.91) | metadata | unverified |
| C-030 | J. Pettine et al., Ultrafast terahertz emission from emerging symmetry-broken materials, Light Sci. Appl. 12, 133 (2023) (doi:10.1038/s41377-023-01163-w) | abstract | unverified |

## Appendix C: Limits of this review

- One agent ran all phases in one context; there were no sub-agents and no fresh-context verification pass.
- The paper has no supplement and the data are available only on request, so the raw waveforms, fits and scans could not be inspected. Figure values were read by eye from rendered pages.
- The supplements of refs. [32], [35] and [43] were not opened. Many references were read at abstract level only, and several (C-024 to C-029) were checked only as records; C-030 is unverified for the statement it supports. Statements resting on these are marked as such in the claim blocks.
- Technique and claim checklist cards were removed for the ablation, so the technique-specific checks were done ad hoc (P-23 to P-30 in `01_checklist_and_references.md`) against sources listed there, not against the method's own cards.
- Web access was available. No search for other reviews of this paper was made.
