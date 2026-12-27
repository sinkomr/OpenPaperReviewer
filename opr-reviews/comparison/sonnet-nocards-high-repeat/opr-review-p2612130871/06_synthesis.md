# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn$_3$Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087, v1 (8 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-15; no correction, withdrawal or retraction notice) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: technique and claim checklist cards removed, core cards only |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: nine outside sources were read in full, eight at abstract level and four only at record level (listed in Appendix B). No verdict of Contradicted was given, and the one Critical severity (D-05) rests on the paper's Fig. 2b, d and on sources read in full ([32], [40]), so none rests on an unverified source. A statement about [38], [29], [42] or [26] stays marked as resting on an unverified source.

## 1. Summary

The paper reports THz emission from a 30-nm epitaxial Mn2.86Ga film (kagome planes normal to the substrate) and concludes that it is a bulk anomalous Nernst current driven by the magnetic octupole. The measurements themselves are clear and well chosen where they are decisive: the emission is polarization independent, odd in field, unchanged when the film is flipped (so not interfacial spin-to-charge conversion), hysteretic in an in-plane field with a zero-field remainder, linear along the hard axis, and persists to 300 K under 7 T (20 of 41 claims are Supported, 15 Partially Supported, 6 Unsupported; none Contradicted; one Critical, D-05). What the data do not establish is the attribution: the flip test leaves magnetic-dipole radiation from the weak moment locked to the octupole, and a field-linear photo-Nernst term, open; the hard-axis response is explained by spin canting without any test (the one Critical finding); the angular dependence cannot separate the octupole from the moment rigidly tied to it; and nothing shows that this film at 10 K is in the coplanar antichiral state, while the cited work on Mn3Ga reports canting, distortion and metamagnetism at low temperature. The single most important reason is that the alternatives with the same symmetries are argued against, not measured.

**In plain language.** Shining a short laser pulse on a thin film of a special magnet makes it emit a burst of terahertz radiation, and the authors show that the burst follows the film's magnetic order: it flips with a magnetic field, depends on the angle of the sample and persists to room temperature. They say the radiation comes from a heat-driven sideways electric current governed by a tiny magnetic pattern ("octupole"). The experiments show clearly that the radiation depends on the magnetic order, but they do not rule out other magnetic causes, such as the very small net magnetism that comes with the pattern, so the specific claim about the octupole is plausible rather than proven.

## 2. What the paper establishes

- **Emission and its basic symmetries (B-01, B-03, B-05, B-06).** A single-cycle THz pulse is emitted by the film; it has no measurable dependence on pump polarization or helicity at normal incidence; it inverts with the field; and it keeps its polarity when the pump is switched between film side and substrate side (Fig. 1e-f). Together with the authors' companion study of non-magnetic Pt films, where the same test reverses the polarity in thin films, this excludes interfacial spin-to-charge conversion at the cap and AHE-type emission in this film.
- **The zero-field signal is not Lorentz-driven (C-01).** A finite pulse at 0 T cannot come from the ordinary Nernst effect; the hysteresis loop with 34-percent remanence (D-01) makes it magnetic-order dependent in the easy-plane configuration.
- **Easy-plane and hard-axis responses (D-01, D-04, D-06).** For the field in the kagome plane the field-odd emission loops with a coercive field of about 0.4 T and remanence of about 34 percent, and its non-hysteretic field-linear rise above 2 T is about a quarter of the 7-T signal; for the field along c it is linear without hysteresis or saturation, with opposite sign and a 0.8-ps delayed waveform. A field-even, crystal-locked part is separated from both, near zero in the easy-plane geometry and about the size of the hard-axis field-odd signal in the other.
- **Angular dependence (E-02, E-04, E-05).** The 7-T emission has 180-degree periodicity with a rectified, V-shaped Ey and a skewed Ex, in contrast to angle-independent emission from ferromagnets saturated by the field.
- **Temperature dependence (F-01, F-02, F-03, F-05).** The easy-plane peak-to-peak amplitude falls to 24 percent of its 10-K value at 300 K (hard axis 16 percent), with a change of slope near 190 K, smaller than the order-of-magnitude fall of photo-Nernst emission in heavy metals reported in the authors' companion study.
- **Background and context (A-01, A-04, A-06, G-01).** Growth, capping and composition are described in ordinary terms; TN, the octupole/Berry-curvature background and the summary of earlier THz work on Mn3Sn are consistent with the sources opened.
- **Methods done well.** The odd/even decomposition pairs opposite-field branches correctly for hysteretic data; the bare-substrate control and the film-flip test are well chosen; the data are densely sampled with little visible scatter, so the main observations are repeatable in the sense of one run. The authors also state the field-even component and a likely source rather than omitting it.

## 3. Main problems

### 3.1 Critical

**C1. The hard-axis response is assigned to spin canting without any test (D-05; D-03).** The claim rests on linearity and the absence of hysteresis, which an ordinary photo-Nernst current or a field-induced moment also gives, on a Mn3Sn dc study [40], and on the remark that the 0.8-ps delay "suggests slower transient dynamics" although the canting is static. If the same Berry-curvature ANE acted in both configurations the waveform would follow the same transient gradient in both; the different, delayed waveform points to a different mechanism or time dependence. What would resolve it: the non-magnetic reference film in the same geometry, a dc anomalous Nernst measurement with the field along c, and an explanation of the waveform difference. The observation itself (linear, non-hysteretic, opposite in sign; D-04) is supported; what does not stand is the stated mechanism, which the abstract presents as a result.

### 3.2 Major

**M1. The anomalous-Nernst attribution is not separated from other mechanisms with the same symmetries (C-05, C-02, C-03, B-07; blocks G-03).** The tests shown (pump polarization, field reversal, sample flip) are those that exclude interfacial ISHE and AHE-type emission, but the cited reference [35] states that demagnetization (magnetic-dipole) emission is also unchanged by the flip and is separated from bulk ANE by reversing the pump direction and by a thickness series; neither is done. The assertion that dipole radiation is "negligible" (C-02) has no estimate behind it, and the cited moment for Mn2.4Ga (0.05 muB per formula unit, [28]) is about ten times that of Mn3Sn per Mn atom, per the source the paper itself cites for Zeeman switching ([9]). The 30-nm film is only 1.4 times the penetration depth reported for Mn3Sn, in a range [35] did not test, although the observed polarity preservation suggests a bulk gradient (B-07). The authors' own companion study [32] shows field-odd, polarization-independent, E-perpendicular-to-B emission from non-magnetic metal films at 10 K and 7 T, so the field-linear part of the signal (a quarter of the easy-plane signal at 7 T and all of the hard-axis signal) is not bounded. The anomalous Nernst reading is therefore plausible and consistent with the data, but not established. What would resolve it: a pump-direction reversal and a thickness (and fluence) series, a non-magnetic reference film of similar thickness measured in both orientations, and an amplitude estimate from the film's dc anomalous Nernst coefficient and net moment.

**M2. The angular dependence does not separate the octupole from the net moment locked to it (E-06, E-07; blocks G-03).** In Mn3X the weak in-plane moment exists because of the chiral order and is locked to it by the strong easy-plane anisotropy ([9]); it too rotates with the crystal at 0 T and flips at 7 T near 90 and 270 degrees, so a moment-driven emission would show the same dependence. What the data establish is an in-plane, crystal-fixed order parameter, not which part of it radiates. The 0-T scan, the basis for "readout even at zero field", has no odd/even separation although a field-even crystal-locked component of about the size of the whole 0-T signal exists in one orientation (Fig. 2d), the preparation of the remanent state is not stated, and no write-read cycle is shown (E-01). The 7-T explanation of the two minima does not match Fig. 2d numerically (E-03). What would resolve it: the emission compared with the dc anomalous Nernst and the film's net moment, a stated poling protocol with both field signs, and a write-read demonstration.

**M3. The magnetic state of the film at 10 K is not characterized and the cited literature contains caveats (A-05; D-02; F-06).** All main data are at 10 K on a film with x = 0.14 (Mn2.86Ga). The same group's composition study [43] reports for Mn-rich Mn3-xGa a low-temperature instability with metamagnetic, "ferromagnetic-like" behaviour and a structural transition (x = 0.2); [27] reports canting out of the plane and a distortion below 100-170 K; the paper's own explanation of the 190-K kink involves a spin reorientation that suppresses the anomalous Nernst transport below 190 K. The coercive field of the loop (about 0.4 T) is more than eight times that of Mn2.4Ga crystals ([28]). Without a magnetization loop, Hall data or a diffraction measurement of the film, the equation of the hysteresis with 180-degree octupole switching (D-02) is inferred. What would resolve it: M(H), M(T), dc anomalous Hall and low-temperature XRD of the same film.

## 4. Minor and cosmetic points

- A-02: the XRD scan shows out-of-plane texture; no in-plane phi scan, rocking curve or test for the tetragonal ferrimagnetic phase; radiation and lattice parameters not stated (Minor).
- A-03: "strong in-plane uniaxial anisotropy" is inferred from Fig. 2 only (Minor).
- B-02: the bare-MgO control is shown at 7 T only, with a late-time structure comparable to the 0-T film signal (Minor).
- B-04: polarization insensitivity excludes polarization-dependent terms; "rules out optical rectification" is stronger than the test; field reversal does the work for the field-odd signal (Minor).
- D-07, F-04, F-06: explanations offered without tests: the origin of the crystal-locked signal, the reduction of the gradient with temperature (the authors' companion study [32] simulates only about a 6-percent change in the gradient over 10-300 K), and the identification of the 190-K kink with a magnetoelastic transition not measured in the film (Minor).
- E-03: the minima of the 7-T Ey scan do not differ as much as the paper's explanation with Fig. 2d requires; the time point defining "peak amplitude" is not stated (Minor).
- G-02: kagome-orientation-controlled emission from a single-layer Mn3X film had been reported before ([22], abstract level), so the novelty lies in the attribution (Minor).
- Fig. 4b hard-axis points are single-field raw data containing the field-even component (F-01 caveat); no uncertainties, number of films or repeat measurements are given anywhere; data on request only (Cosmetic and reproducibility).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Opened in full: [32] (supports the uses made of it, and records that the gradient hardly changes with temperature and that non-magnetic films emit field-odd THz at 10 K and 7 T), [35] (supports the thick-film picture only in part, and shows the flip test does not separate demagnetization emission), [43] (supports distortion in Mn3-xGa in part, with a different composition range and no 190-K feature), [27] (small moment and distortion, but reports canting below 100 K and gives no TN), [28] (weak moment and large Berry-curvature transport at 10 K, coercivity below 0.05 T), [40] (a Mn3Sn dc result applied by analogy), [9] (octupole ANE and switching in Mn3Sn), [37] (22 nm for Mn3Sn), [24] (photon-drag emission in Mn3Sn, no spin-orientation rotation). Abstract level only: [22], [23], [11], [3], [25], [39], [41], [6]. Not read beyond the record: [38], [29], [42], [26]. The records of all 44 references with an identifier match; an erratum exists for [11] and was not read.

## 7. Methods

Sound: transmission geometry, field and temperature control, bare-substrate control, correct odd/even decomposition for hysteretic data, the film-flip test and polarization scans, a clear separation of a field-even component, densely sampled smooth data. Gaps: no pump-direction reversal, thickness or fluence series; no non-magnetic reference film; no magnetization, transport or in-plane diffraction data on the film; peak definitions and fit parameters not stated; THz amplitudes only in arbitrary units and with no detection-response calibration for Ex versus Ey; one film and no uncertainties; data on request only.

## 8. What would settle the open questions

1. Pump-direction reversal, a thickness series (about 15-60 nm) and a fluence series, to separate bulk ANE from dipole radiation and to test the thick-film picture (M1).
2. A non-magnetic reference film (Pt or W on MgO(110)) measured in both orientations at 10 K and 7 T, to bound the ordinary photo-Nernst term (M1, C1).
3. dc anomalous Hall and Nernst of the same film, and the net moment from M(H), with an amplitude estimate (M1, C1, M2, M3).
4. M(H), M(T) and low-temperature XRD of the film to characterize the magnetic state at 10 K and at 190 K (M3).
5. A write-read demonstration at fixed sample angle after poling in several directions and both signs, with temperature dependence of the zero-field signal, and odd/even separation at every angle (M2).
6. Stating the time point defining "peak amplitude", and the fit parameters and uncertainties.

The smallest set that would remove the main reservation about the headline attribution is items 1 and 2 together with a dc anomalous Nernst measurement (item 3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: THz pulse at 7 T and a finite signal at 0 T from the film | established |
| C-05: symmetries identify a bulk anomalous Nernst current from a longitudinal gradient | established in part |
| D-01: easy-plane hysteresis, coercive field about 0.4 T, remanence about 34% | established |
| D-05: hard-axis linear response via spin canting | not established |
| E-06: angular dependence shows the octupole rather than net magnetization | established in part |
| E-07: THz field tracks the octupole orientation; contact-free readout at zero field | established in part |
| F-02: emission persists to 300 K under field | established |
| G-03: thermomagnetic THz generation and contact-free optical readout of octupolar states in standalone antiferromagnets | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth and composition of the film | 1 | Supported | none | Medium |
| A-02 | XRD shows out-of-plane kagome orientation | 1 | Partially Supported | Minor | Medium |
| A-03 | Strong in-plane uniaxial anisotropy | 2 | Partially Supported | Minor | Medium |
| A-04 | TN about 470 K | 1 | Supported | none | Medium |
| A-05 | Octupolar order retained to cryogenic temperatures | 2 | Partially Supported | Major | Medium |
| A-06 | Octupole, Berry curvature, negligible net magnetization | 1 | Supported | none | Medium |
| B-01 | Pulse at 7 T, signal at 0 T | 1 | Supported | none | High |
| B-02 | Bare MgO background weak and field independent | 1 | Partially Supported | Minor | Medium |
| B-03 | Polarization invariance | 1 | Supported | none | High |
| B-04 | Polarization insensitivity rules out OR, PGE, photon drag | 1 | Partially Supported | Minor | Medium |
| B-05 | Field reversal inverts the waveform | 1 | Supported | none | High |
| B-06 | Polarity preserved on flipping; excludes interfacial conversion | 2 | Supported | none | High |
| B-07 | 30 nm exceeds penetration depth, bulk gradient | 2 | Partially Supported | Major | Medium |
| C-01 | Zero-field emission excludes ordinary Nernst there | 1 | Supported | none | High |
| C-02 | Demagnetization dipole radiation negligible | 2 | Unsupported | Major | Medium |
| C-03 | Octupole-driven bulk ANE, Eq. (1) | 2 | Partially Supported | Major | Medium |
| C-04 | Polarization orthogonal to gradient and octupole | 1 | Supported | none | High |
| C-05 | Symmetries identify a bulk ANE | 2 | Partially Supported | Major | Medium |
| D-01 | Hysteresis, 0.4 T, 34 percent | 1 | Supported | none | Medium |
| D-02 | 180-degree octupole switching by Zeeman coupling | 2 | Partially Supported | Major | Medium |
| D-03 | Rise above 2 T: pinned domains plus small field-linear term | 1 | Unsupported | Minor | Medium |
| D-04 | Hard-axis: opposite sign, 0.8-ps delay, linear | 1 | Supported | none | High |
| D-05 | Hard-axis linear response via spin canting | 2 | Unsupported | Critical | Medium |
| D-06 | Field-even component and its orientation dependence | 1 | Supported | none | Medium |
| D-07 | Origin of the crystal-locked signal | 1 | Unsupported | Minor | Medium |
| E-01 | 0-T sinusoidal 360-degree variation, 90-degree phase | 1 | Partially Supported | Major | Medium |
| E-02 | 180-degree periodicity at 7 T | 1 | Supported | none | High |
| E-03 | Octupole flip gives |cos phi| with unequal minima | 2 | Partially Supported | Minor | Medium |
| E-04 | Skewed Ex | 1 | Supported | none | Medium |
| E-05 | Ferromagnetic emitters angle independent | 1 | Supported | none | Medium |
| E-06 | Angular dependence shows octupole, not net moment | 2 | Partially Supported | Major | Medium |
| E-07 | Contact-free readout at zero field | 2 | Partially Supported | Major | Medium |
| F-01 | Monotonic decline, 24 and 16 percent | 1 | Supported | none | Medium |
| F-02 | Emission persists to 300 K | 1 | Supported | none | Medium |
| F-03 | Smaller drop than heavy-metal photo-Nernst | 1 | Supported | none | High |
| F-04 | Gradient and scattering explanation of temperature dependence | 2 | Unsupported | Minor | Medium |
| F-05 | Kink near 190 K | 1 | Supported | none | Medium |
| F-06 | Kink is magnetoelastic distortion and spin reorientation | 2 | Unsupported | Minor | Medium |
| G-01 | Earlier THz work on Mn3X characterized | 1 | Supported | none | Medium |
| G-02 | Octupole-driven THz emission not previously demonstrated | 2 | Partially Supported | Minor | Medium |
| G-03 | Demonstrates thermomagnetic THz generation and octupolar readout | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., arXiv:2603.21924 [32] | full text | confirmed |
| C-002 | Song et al., arXiv:2604.00482 [43] | full text | confirmed |
| C-003 | Feng et al., Nano Lett. 23, 8171 (2023) [35] (arXiv:2302.11134 read) | full text | confirmed |
| C-004 | Matsuda et al., PRL 130, 126302 (2023) [37] (arXiv:2206.06627 read) | full text | confirmed |
| C-005 | Li et al., Nat. Commun. 14, 1642 (2023) [40] (arXiv:2207.08161 read) | full text | confirmed |
| C-006 | Song et al., Adv. Funct. Mater. 34, 2316588 (2024) [28] (arXiv:2402.16521 read) | full text | confirmed |
| C-007 | Ikhlas et al., Nat. Phys. 13, 1085 (2017) [9] (arXiv:1710.00062 read) | full text | confirmed |
| C-008 | Zhou et al., APL 115, 182402 (2019) [22] | abstract | confirmed |
| C-009 | Hamara et al., Commun. Phys. 6, 320 (2023) [24] | full text | confirmed |
| C-010 | Liu et al., Sci. Rep. 7, 515 (2017) [27] | full text | confirmed |
| C-011 | Song et al., Adv. Opt. Mater. 13, 2500210 (2025) [23] | abstract | confirmed |
| C-012 | Guo and Wang, PRB 96, 224415 (2017) [11] | abstract | confirmed |
| C-013 | Suzuki et al., PRB 95, 094406 (2017) [3] | abstract | confirmed |
| C-014 | Sung et al., APL 112, 132406 (2018) [25] | abstract | confirmed |
| C-015 | Yordanov et al., Adv. Mater. 35, 2305622 (2023) [41] | abstract | confirmed |
| C-016 | Lan et al., Chin. Phys. Lett. 41, 044203 (2024) [39] | abstract | confirmed |
| C-017 | Beaurepaire et al., APL 84, 3465 (2004) [38] | metadata | unverified |
| C-018 | Raju et al., PRMaterials 8, 014204 (2024) [29] | metadata | unverified |
| C-019 | Niida et al., JPSJ 52, 1512 (1983) [42] | metadata | unverified |
| C-020 | Krén and Kádár, Solid State Commun. 8, 1653 (1970) [26] | metadata | unverified |
| C-021 | Liu and Balents, PRL 119, 087202 (2017) [6] | abstract | confirmed |

## Appendix C: Limits of this review

- No supplementary material is referred to by the paper, so none was missed; the companion preprint [32] refers to supplementary figures that were not available, including the two-temperature simulation (only its stated result was used).
- Paywalled sources were read at abstract level only ([22], [23], [11], [3], [25], [39], [41], [6]); [38], [29], [42] and [26] could not be opened beyond their records. [35], [37], [40], [28] and [9] were read as arXiv versions, which may differ in detail from the published papers.
- The film's raw data are not available (on request only), so recomputed numbers are readings from the printed figures, with the reading uncertainty that implies.
- The review was run in a single agent without a fresh-context checker; see 07_verification.md.
- No technique cards were available (ablation); the ad hoc checklist items P-22 to P-26 are the reviewer's judgement of standard checks for single-film thermoelectric THz emitters, backed by the sources opened.
