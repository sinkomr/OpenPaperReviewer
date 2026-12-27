# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn3 Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087v1 (8 Dec 2026), cond-mat.mtrl-sci |
| Notices on the paper | none found (arXiv landing page opened 2026-12-14; no correction or retraction listed) |
| Review | standard; 2026-12-14 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Eleven outside sources were opened (full text for six, abstract for five). Seven were checked at the bibliographic record only and are marked unverified; none of the verdicts rests on them.

## 1. Summary

The paper reports THz emission from a 30 nm Mn3-xGa film (x = 0.14) on MgO(110) with kagome planes standing on the substrate. The emission is odd in field, independent of pump polarization, keeps its sign when the sample is turned over, persists at zero field (remanence about 34%), has a different waveform for a field along the hard c axis, rotates with the sample, and survives to 300 K in 7 T. The authors attribute it to a bulk anomalous Nernst current driven by an octupole-controlled Berry curvature, "rather than net magnetization". The observations are clear and the control experiments exclude several common explanations (rectification, photon drag, spin-to-charge conversion in the cap, an ordinary Nernst effect at zero field). The interpretation goes further than the evidence. The symmetries shown are shared by magnetic-dipole radiation from ultrafast demagnetization of the weak moment, which the paper dismisses without an estimate; the octupole and the weak moment cannot be separated by this experiment; the film is not characterized magnetically, and related work by the same group shows low-temperature structural and magnetic transitions at nearby compositions. Of 38 claims, 18 are Supported, 15 Partially Supported and 5 Unsupported; none is Contradicted. The most important single reason is that no test separates the claimed mechanism and order parameter from their best-known alternatives.

**In plain language.** The authors made a thin magnetic film that gives off a burst of terahertz radiation when hit by a laser pulse, and the burst changes with the magnetic field in the ways one expects for a heat-driven magnetic effect. They say it comes from a subtle internal magnetic pattern (the "octupole") and not from the small net magnetism. The measurements are real and careful in places, but the same data would also fit the small net magnetism, and the film was not independently shown to have the claimed magnetic pattern at the low temperature where most data were taken.

## 2. What the paper establishes

- THz emission from the film is large compared with a bare substrate and is magnetic: it is odd in field with a hysteresis loop of about 0.4 T coercive field and 34% remanence, and remains at 0 T (B-01, B-02, B-03, B-07, C-01).
- It does not depend on pump polarization or helicity, so polarization-dependent mechanisms, including photon drag at normal incidence, are excluded; it keeps its sign on sample flipping, which excludes an inverse-spin-Hall signal from the cap (B-05, B-06, B-08, B-09).
- For a field along the hard c axis the response is linear in field, hysteresis-free and has a different, delayed waveform (C-04).
- The rotation scans at 7 T have a 180 degree period and a large Ey for the field along the kagome plane, so the emitter is not a magnetization that simply follows the field (D-03, D-06 in part).
- Emission is present at 300 K in 7 T, retaining 24% and 16% of the 10 K value (E-01, E-02, E-03), with a slope change near 190 K (E-05).
- The ANE relation of Eq. (1) is the right symmetry form (B-13).
- Methods done well: a bare-substrate control, three independent symmetry tests, a clean odd/even decomposition in field, and rotation scans in two field conditions.

## 3. Main problems

### 3.1 Critical

None. No headline claim is wholly unsupported; the headline claims B-11, C-05, D-07 and F-02 each stand in a narrower form and are rated Major.

### 3.2 Major

**Mechanism: bulk ANE is not separated from demagnetization emission (B-11, B-12).** The three symmetries shown are shared by magnetic-dipole radiation from ultrafast demagnetization of the weak moment: odd in field, polarization-independent and sign-preserving on flipping. A study cited by the paper states that sample flipping alone cannot separate the two [C-001], and an earlier Mn3Sn study assigned its emission to the magnetic-dipole term [C-006]. The paper dismisses the term by saying the moment is "tiny"; the moment of Mn3Ga in the cited work is up to 0.05 muB per formula unit [C-004], about eight times the Mn3Sn value on the same footing [C-010]. Needed: pump-direction reversal, a fluence series (the authors' own preprint [C-007] shows saturation near 52 microjoules per cm2 against 250 used here), and an amplitude estimate against the dc Nernst coefficient.

**Octupole versus net magnetization (D-07, D-02, D-06, F-02).** The rotation scans show an emitter locked to the kagome plane that flips to follow the field projection (a lattice-locked in-plane order parameter). The octupole and the weak moment share that symmetry, so the experiment cannot tell them apart, and the "rather than net magnetization" conclusion rests on dc literature for Mn3Sn [C-010]. The 0 T pattern (Fig. 3a) also contains a crystal-locked nonmagnetic term that the authors say is comparable to the magnetic one in one orientation (C-06, C-07, D-02).

**Magnetic state of the film (D-07, F-02; A-03, C-02, E-06 at Minor).** No magnetization, Hall or Nernst data on the film are shown. The authors' own related preprint finds, for nearby bulk compositions, that "below Td the antiferromagnetic spin configuration is completely suppressed, resulting in ferromagnetic-like behavior", with a structural transition near 160 K [C-002]; another cited study reports distortion below 170 K and a changed spin texture below 100 K [C-003]. The film (x = 0.14) lies beyond the hexagonal composition range of those studies. All Group C and D data are taken at 10 K. The paper itself invokes "spin reorientation" below 190 K.

**Hard-axis response (C-05).** A field-linear, hysteresis-free, odd response is what an ordinary (Lorentz) photo-Nernst effect would give in a metal; the authors' own [C-007] shows it to be strong in this geometry at 10 K and 7 T. The paper excludes it only at zero field. The spin-canting explanation is taken from a dc study of Mn3Sn [C-009].

**The 7 T azimuthal model (D-04).** The reference curves are not fits and the Ex data do not show the abrupt flip the model predicts; the canting term and the multidomain state could produce the observed 180 degree pattern in part.

## 4. Minor and cosmetic points

- The 800 nm penetration depth behind the bulk-gradient argument is the 22 nm of Mn3Sn [C-005]; the 30 nm film is only 1.4 times that, and [C-001] finds bulk dominance only at 2.6 depths or more; the preserved sign on flipping is the real evidence (B-10).
- The film is described as "single-layer" and "standalone" but is capped by MgO(2 nm)/W(1 nm) (A-01, F-02).
- Epitaxy rests on one symmetric X-ray scan; there is no phi scan or rocking curve; a weak (02-23) peak shows tilted grains (A-02).
- The bare-substrate control is at 7 T only (B-04).
- "Peak amplitude" is not defined; the explanation of the unequal minima in Fig. 3b gives numbers that do not match the figure (D-05).
- The phase difference "about 90 degrees" reads as about 105 degrees from Fig. 3a (D-01).
- The origin of the field-even term, the slope above 2 T and the temperature trend are asserted without tests (C-03, C-07, E-04).
- No uncertainties on any value or figure; one film; data available on request only.
- Fig. 4b is not decomposed into odd and even parts; the hard-axis curve mixes both (E-01).

## 5. Concerns raised at intake

None (standard review).

## 6. References

Opened in full text: [35] (flipping cannot separate ANE from demagnetization; bulk-ANE thickness window), [43] (low-temperature instability), [27] (distortion and spin-texture change; no TN stated in the text read), [28] (hysteretic Hall response at 10 K; net moment up to 0.05 muB), [37] (22 nm penetration depth, Mn3Sn), [32] (ordinary photo-Nernst emission; saturation fluence), [24] (photon drag; normal incidence). At abstract level: [22] (magnetic-dipole emission in Mn3Sn), [40] and [9] (dc canting and ANE in Mn3Sn), [29] (film orientation). Used as stated and supporting: [24], [32] for the window and temperature comparisons. Supporting in part: [35] (gradient supported, flipping test not), [43], [27], [28], [40], [9], [37] (right number, wrong material). Not opened (record only, unverified): [38], [39], [34], [41], [42], [33], [26].

## 7. Methods

Sound: the set-up and symmetry controls, the odd/even field decomposition, the bare-substrate control and the exclusion of rectification, photon drag and cap-based spin-to-charge conversion. Gaps: no independent magnetic characterization, no growth-run replicate or in-plane epitaxy data, no fluence dependence, spot size, channel calibration or residual-field statement, no definition of peak amplitude and no uncertainties. The 0 T rotation data cannot be split into magnetic and crystal-locked parts.

## 8. What would settle the open questions

Smallest set for the Major findings, most decisive first:

1. Pump-direction reversal and a fluence series, with an amplitude estimate for the demagnetization term (B-11, B-12).
2. M(H) and Hall (or dc Nernst) loops on the same film at 10 and 300 K and a low-temperature diffraction check through 190 K (A-03, C-02, E-06).
3. A zero-field rotation scan after saturating in opposite directions, separating the odd and even parts, and a fit of the 7 T model (D-02, D-04, D-05).
4. The response of a nonmagnetic film of similar conductivity in the same geometry (C-05).
5. THz amplitude against measured net moment across compositions (D-07).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: THz emission from single-layer epitaxial Mn3Ga films | established |
| B-11: symmetries identify a bulk anomalous Nernst current | established in part |
| C-01: hysteretic switching, 0.4 T, 34% remanence | established |
| C-05: hard-axis linear response via spin canting | established in part |
| D-07: octupole rather than net magnetization | established in part |
| E-02: persists to 300 K under field | established |
| F-01: octupole-driven THz emission not shown before | established (low confidence) |
| F-02: thermomagnetic THz generation and readout of octupolar states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample: 30 nm Mn3-xGa, x = 0.14, on MgO(110) | 1 | Partially Supported | Minor | High |
| A-02 | XRD confirms D019 phase and out-of-plane kagome orientation | 2 | Partially Supported | Minor | Medium |
| A-03 | TN about 470 K; octupolar order retained to cryogenic temperatures | 2 | Partially Supported | Minor | Medium |
| B-01 | THz emission from the film | 2 | Supported | none | Medium |
| B-02 | Pulse at 7 T and finite signal at 0 T | 1 | Supported | none | High |
| B-03 | Zero-field emission excludes ordinary Nernst effect | 2 | Supported | none | Medium |
| B-04 | Bare MgO gives weak field-independent background | 1 | Partially Supported | Minor | High |
| B-05 | Waveform independent of pump polarization | 1 | Supported | none | High |
| B-06 | Excludes optical rectification, photogalvanic, photon drag | 1 | Supported | none | Medium |
| B-07 | Field reversal inverts the waveform | 1 | Supported | none | High |
| B-08 | Film-side and substrate-side pumping preserve polarity | 1 | Supported | none | Medium |
| B-09 | Flip test excludes cap spin-to-charge conversion | 1 | Supported | none | Medium |
| B-10 | 30 nm exceeds penetration depth, so bulk gradient | 2 | Partially Supported | Minor | Medium |
| B-11 | Symmetries identify a bulk anomalous Nernst current | 3 | Partially Supported | Major | Medium |
| B-12 | Magnetic-dipole radiation is negligible | 2 | Unsupported | Major | Medium |
| B-13 | Eq. (1): current proportional to gradient times (z cross K) | 2 | Supported | none | Medium |
| C-01 | Coercive field 0.4 T, remanence 34% | 2 | Supported | none | Medium |
| C-02 | Field drives 180 degree octupole switching | 2 | Partially Supported | Minor | Medium |
| C-03 | Slope above 2 T from pinned domains and linear background | 1 | Unsupported | Minor | Medium |
| C-04 | Hard-axis waveform delayed 0.8 ps; linear, no hysteresis | 2 | Supported | none | High |
| C-05 | Hard-axis response from spin canting and Berry curvature | 2 | Partially Supported | Major | Medium |
| C-06 | Eeven field independent, orientation dependent | 1 | Supported | none | Medium |
| C-07 | Eeven from off-diagonal Seebeck current or distortion | 1 | Unsupported | Minor | Medium |
| D-01 | 0 T: 360 degree sinusoids, about 90 degree phase difference | 2 | Partially Supported | Minor | Medium |
| D-02 | Octupole reorients and drives Ex and Ey | 2 | Partially Supported | Major | Medium |
| D-03 | 7 T: period 180 degrees | 2 | Supported | none | High |
| D-04 | Flipping gives |cos phi|-like Ey with sharp minima | 2 | Partially Supported | Major | Medium |
| D-05 | Unequal minima from Eeven sign change | 1 | Unsupported | Minor | Medium |
| D-06 | Modulation and Ex distinguish from magnetization-driven emitters | 2 | Partially Supported | Major | Medium |
| D-07 | Octupole rather than net magnetization | 3 | Partially Supported | Major | Medium |
| E-01 | 24% and 16% retained at 300 K | 1 | Supported | none | Medium |
| E-02 | Emission persists to 300 K in field | 1 | Supported | none | High |
| E-03 | Smaller drop than in heavy metals | 1 | Supported | none | Medium |
| E-04 | Heat capacity and scattering explain the decline | 2 | Unsupported | Minor | Medium |
| E-05 | Kink near 190 K | 1 | Supported | none | Medium |
| E-06 | Kink from magnetoelastic distortion and spin reorientation | 2 | Partially Supported | Minor | Medium |
| F-01 | Octupole-driven THz emission not demonstrated before | 2 | Supported | none | Low |
| F-02 | Thermomagnetic THz generation and readout of octupolar states | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Feng et al., Anomalous Nernst Effect Induced Terahertz Emission in a Single Ferromagnetic Film, Nano Lett. 23, 8171 (2023) | full_text | confirmed |
| C-002 | L. Song et al., Composition-controlled magnetoelastic instability and transport evolution in kagome antiferromagnet Mn3-xGa, arXiv:2604.00482 (2026) | full_text | confirmed |
| C-003 | Z. H. Liu et al., Transition from Anomalous Hall Effect to Topological Hall Effect in Hexagonal Non-Collinear Magnet Mn3Ga, Sci. Rep. 7, 515 (2017) | full_text | confirmed |
| C-004 | L. Song et al., Large Anomalous Hall Effect at Room Temperature in a Fermi-Level-Tuned Kagome Antiferromagnet, Adv. Funct. Mater. 34, 2316588 (2024) | full_text | confirmed |
| C-005 | T. Matsuda et al., Ultrafast Dynamics of Intrinsic Anomalous Hall Effect in the Topological Antiferromagnet Mn3Sn, Phys. Rev. Lett. 130, 126302 (2023) | full_text | confirmed |
| C-006 | X. Zhou et al., Orientation-dependent THz emission in non-collinear antiferromagnetic Mn3Sn and Mn3Sn-based heterostructures, Appl. Phys. Lett. 115, 182402 (2019) | abstract | confirmed |
| C-007 | L. Wang et al., Efficient photo-Nernst terahertz emission in single heavy-metal films, arXiv:2603.21924 (2026) | full_text | confirmed |
| C-008 | D. Hamara et al., Ultrafast helicity-dependent photocurrents in Weyl Magnet Mn3Sn, Commun. Phys. 6, 320 (2023) | full_text | confirmed |
| C-009 | X. Li et al., Field-linear anomalous Hall effect and Berry curvature induced by spin chirality in the kagome antiferromagnet Mn3Sn, Nat. Commun. 14, 1642 (2023) | abstract | confirmed |
| C-010 | M. Ikhlas et al., Large anomalous Nernst effect at room temperature in a chiral antiferromagnet, Nat. Phys. 13, 1085 (2017) | abstract | confirmed |
| C-011 | M. Raju et al., Anisotropic anomalous transport in the kagome-based topological antiferromagnetic Mn3Ga epitaxial thin films, Phys. Rev. Mater. 8, 014204 (2024) | abstract | confirmed |
| C-012 | E. Beaurepaire et al., Coherent terahertz emission from ferromagnetic films excited by femtosecond laser pulses, Appl. Phys. Lett. 84, 3465 (2004) | metadata | unverified |
| C-013 | Z. Lan et al., Unveiling of Terahertz Emission from Ultrafast Demagnetization and the Anomalous Hall Effect in a Single Ferromagnetic Film, Chin. Phys. Lett. 41, 044203 (2024) | metadata | unverified |
| C-014 | T. Seifert et al., Efficient metallic spintronic emitters of ultrabroadband terahertz radiation, Nat. Photonics 10, 483 (2016) | metadata | unverified |
| C-015 | P. Yordanov et al., Generation of Terahertz Radiation via the Transverse Thermoelectric Effect, Adv. Mater. 35, 2305622 (2023) | metadata | unverified |
| C-016 | H. Niida, T. Hori, Y. Nakagawa, Magnetic Properties and Crystal Distortion of Hexagonal Mn3Ga, J. Phys. Soc. Jpn. 52, 1512 (1983) | metadata | unverified |
| C-017 | J. Pettine et al., Ultrafast terahertz emission from emerging symmetry-broken materials, Light Sci. Appl. 12, 133 (2023) | metadata | unverified |
| C-018 | E. Kren, G. Kadar, Neutron diffraction study of Mn3Ga, Solid State Commun. 8, 1653 (1970) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists for the paper; none was referred to.
- Reference [29] (osti.gov copy) could not be reached and was read at abstract level; [22] is closed access, abstract only. References [26], [33], [34], [38], [39], [41] and [42] were not opened beyond their records.
- [40], [9] and [29] were read at abstract (and introduction) level; the full texts were not read through.
- The Mn3Ga penetration depth, the film's magnetic state and the magnet's remanent field are not available to the review.
- Values read from figures (about 34%, 24%, 16%, minima of Fig. 3b, phase of Fig. 3a) carry reading errors of a few percent of full scale.
- The novelty search (F-01) was four OpenAlex title queries and cannot show absence of earlier work.
- The reviewing model is the same model family that wrote this review; no human checked it. It is an AI-assisted draft for a qualified person to check.
