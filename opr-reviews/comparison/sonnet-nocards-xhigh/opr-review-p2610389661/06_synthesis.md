# Review of "Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966, version v1 (submitted 28 Oct 2026) |
| Notices on the paper | none found (the arXiv landing page was opened on the review date) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified copy: all technique and claim checklist cards removed for a controlled comparison; see `run.json` and `prompt.md` |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines single-crystal x-ray diffraction, powder neutron diffraction, Fe Kbeta x-ray emission spectroscopy and resistivity on the iron spin ladder BaFe2S3 under pressure. It claims that superconductivity and long-range stripe antiferromagnetic order coexist, that the local iron moment falls by nearly 80% while the ordered moment stays constant ("decoupling"), and that this points to orbital-selective delocalization. Of 43 claims, 11 are Supported, 23 Partially Supported, 5 Unsupported, 1 Contradicted and 3 Cannot Evaluate; no claim is Critical, 11 are Major. What holds: a symmetry change from Pb21m to Cmcm between 0.3 and 1.5 GPa; a stripe-type magnetic reflection at nominal 2, 5.5 and 7.7 GPa with a moment of 1.3-1.4 muB and none at 9.9 GPa, which an independent Moessbauer study supports; a loss of Kbeta-prime satellite weight with pressure; and a metallic-like high-temperature resistivity with resistive drops at 7.5 and 8.2 GPa. What does not hold as written is the step from these separate results to the headline claims: coexistence is argued from two experiments in different cells whose pressure scales disagree by about 1.5 GPa and from a 3.5% resistive drop at 7.5 GPa, and the 80% figure is a fall in an uncalibrated 300 K spin signal that reaches that size only above 12 GPa, where order is already gone. The single most important reason is that coexistence and decoupling are inferred across experiments with different pressure scales, temperatures and samples, and no measurement of both properties on one sample is given.

**In plain language.** The authors squeeze a ladder-shaped iron sulphide and measure its structure, magnetism, a spectroscopic fingerprint of iron's magnetic moment, and its electrical resistance. Magnetic order is seen up to about 8 GPa and is gone at 10 GPa; the resistance drops at 7.5-8.2 GPa, which the authors take as superconductivity. They conclude that magnetism and superconductivity exist together and that some iron electrons stay put while others become mobile. The measurements are of good quality, but they were made in separate pressure cells with pressure scales that do not agree, and the drops in resistance are not shown to be superconductivity by tests such as a field dependence. So the claim of coexistence is plausible but not demonstrated.

## 2. What the paper establishes

- **Structure.** At 15 K in helium, reflections violating C-centring are present at 0.3 GPa and absent at 1.5 GPa (B-01), a symmetry increase from Pb21m to Cmcm with a transition between those pressures (B-02), and Cmcm refines acceptably at 1.5, 5.5, 10, 12.5 and 16.5 GPa (B-03, in the narrower form that no change is seen at the pressures sampled).
- **Magnetic order.** A stripe-type magnetic reflection is seen at nominal 2, 5.5 and 7.7 GPa with a moment of 1.3-1.4 muB (C-01, C-02, C-05) and is absent at 9.9 GPa on the same instrument as the 7.7 GPa pattern. An independent Moessbauer study finds order up to about 9 GPa and a sudden loss at 9.9 GPa [C-006].
- **Local moment signal.** The Fe Kbeta-prime satellite weight, read as spin density, decreases with pressure, to 14-24% of its initial value at 12-20 GPa (D-01, D-03 in part, D-05 in the narrower form of a fall in the signal).
- **Transport.** The resistivity evolves from insulating to metallic-like, with a high-temperature metallic slope and a low-temperature upturn at 7.5 and 8.2 GPa (E-01), shows resistive drops at 7.5 and 8.2 GPa and none at 5.5 and 9.8 GPa (E-02, E-03, E-04 in the narrower forms), and a T^2 term at 9.8 and 12 GPa whose coefficient reproduces from Fig. S3 (E-05).
- **Routine methods and background.** Ruby/gold pressure in the helium cell (A-02), the XES basis (D-01), the priority statement H-03 and the theory and spectroscopy cited for orbital selectivity (H-08, H-09).
- **Done well.** Helium as the medium for the diffraction; the 7.7 and 9.9 GPa patterns on the same neutron instrument; clean transport curves from insulating to metallic; error bars on the spectroscopic signal; the open statement that none of the probes is orbital-resolved and that the XES is also sensitive to covalency (Discussion); CIFs deposited for all six pressures.

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands in a narrower form, which the rubric rates as Major.

### 3.2 Major

**3.2.1 Coexistence is not demonstrated (F-02, F-01, A-03, F-03).** The two ingredients come from different cells, media, gauges and sample forms (resistivity on crystals in Daphne 7373; neutron diffraction on powder in ethanol-methanol). Pressure scales do not match: the neutron cell volumes at the nominal 5.5 and 7.7 GPa correspond to about 3.9 and 6.2 GPa on the XRD compression curve (Tables S1 and S2, recomputed). On that scale the highest pressure with order (about 6.2 GPa) is below the lowest with a resistive drop (7.5 GPa); the nominal-scale overlap is 7.5-7.7 GPa. The quoted "6.5 +/- 1" and "9.0 +/- 0.8 GPa" are the spacings of the transport pressures, not uncertainties. Independent work places the end of order at 9.9 GPa and the start of superconductivity at 9.6 GPa or above [C-006, C-008, C-001, C-005]. The statement that orbital selectivity removes the need for phase separation or criticality (F-03) is not tested. Would resolve it: order and superconducting volume fraction (muon or Moessbauer, susceptibility) on one sample, or both measurements in a common cell.

**3.2.2 The resistive evidence for superconductivity is thin and unusual in its pressure (E-02, E-03, E-04).** At 7.5 GPa the resistivity falls only 3.5% below a maximum near 10 K; at 8.2 GPa it falls 58% from a maximum near 22 K; neither reaches zero and no field, current or susceptibility test is shown. Zero resistance is hard to reach in a solid-medium DAC, which is why field and current dependences are the usual tests [C-001]. The drops at 7.5 and 8.2 GPa (none at 9.8 and 12 GPa) lie 1.4-3.5 GPa below the pressures at which other studies find superconductivity, 9.6 GPa and above [C-001, C-005, C-008], and the offset is not discussed. Would resolve it: field and current dependence of the 8.2 and 7.5 GPa curves, ac susceptibility, and a check of the low-temperature pressure.

**3.2.3 The "80% suppression" and the "decoupling" depend on an uncalibrated quantity (D-02, D-05, G-01).** The 80% is the fall of an IAD-derived spin signal S/S0 at 300 K at 12-20 GPa (0.14-0.24). Where order persists (up to 7.7 GPa) the signal is 0.30-0.53, a 47-70% fall; the 80% occurs where order is already absent. The signal is not calibrated to a moment (for S0 = 2 an 80% fall in S is a 69% fall in the moment), the IAD window, normalisation and S0 are not stated (the SI has no XES note), and covalency and spin-state changes, known to affect the Kbeta satellite [C-011, C-013, C-025], are not excluded. On the paper's own axis alignment (S/S0 = 1 at 4 muB) the local moment at 7.1 GPa is about 1.2 muB, the same as the ordered moment of 1.3(2) muB. Would resolve it: an absolute calibration of the IAD on Fe-S references, with processing disclosed, and the same-temperature comparison.

**3.2.4 Orbital selectivity is an interpretation, not a result (G-02).** The paper says so itself (nothing is orbital-resolved). A pressure-induced spin-state change, covalency, 300 K fluctuations or ordinary band broadening would also lower the satellite weight. The same group's BaFe2Se3 paper reads the stripe phase as one in which most of the moment orders [C-004]. Would resolve it: an orbital-resolved measurement under pressure.

**3.2.5 Pressure scales (A-03).** The neutron pressures rest on the Pb equation of state outside its stated range (80-298 K, to 8.9 GPa; the paper has 10 K and 9.9 GPa) [C-014], and the c axis of the neutron cell is 1.6% larger than the XRD c at 10 GPa. Would resolve it: a second gauge in the neutron cell at low temperature.

## 4. Minor and cosmetic points

- A-01, A-05: sample characterization, the ambient-pressure TN of these crystals and the XES and transport data are not shown or deposited; the CCDC and ILL deposits could not be opened here.
- A-04: Daphne 7373 is solid above 2.2 GPa [C-016] with measurable shear [C-017]; "quasi-hydrostatic well into the GPa range" is asserted, and the cited review [C-015] was not opened.
- A-06: the temperature of the 5.5 GPa neutron pattern is 10 K in the text and 20 K in two captions.
- B-03: Cmcm stability is shown at four pressures; the b axis softens between 10 and 12.5 GPa, and two uncertainties in Table S1 are inconsistent.
- B-04, B-05: the 1 GPa anomaly rests on [C-002] and was not reproduced by [C-003], which the main text does not mention; no Fe-S-Fe angle is shown.
- C-03, C-04: no widths or normalised intensities; "shielding" of localized electrons is not tested and order persisting up to the insulator-metal transition is the simpler reading.
- D-03, D-04: the satellite weight falls non-monotonically (0.30 at 7.1 GPa, 0.44 at 9.4 GPa), no spectrum was taken at 8 GPa, and the high-pressure values continue to fall rather than plateau.
- E-05, E-06: A has no uncertainty and the T^2 term is 3.5-5.6% of rho0; the location of the Tc maximum is not constrained.
- G-03, G-04: "most natural interpretation" and "model system" go beyond the evidence.
- H-01, H-02, H-05, H-06, H-07: ref. [16] is a different paper from the one cited; the 24 K figure belongs to [11], not [9]; ref. [22] used non-resonant XES, not RIXS, and its pressure moment is 1.9-2.1, not 2.8 muB (H-06 is Contradicted); a Moessbauer study to 9.9 GPa is not cited. H-04 (DMRG statement) could not be checked.

## 5. Concerns raised at intake

None: this was a standard review.

## 6. References

Citation verification: partial. Fourteen reference files were written in `04_references/` (twelve cited references and two uncited works).

- **Support their use:** [24] Chi et al. (the 1 GPa anomaly is reported there, but not reproduced by [C-003]) and [29] Lafuerza et al. (the covalency caveat); [11] Yamauchi et al. is the actual source of the 24 K figure.
- **Support in part:** [9] Takahashi et al. (supports the priority statement and metallization remark; Tc is 14 K, not 24 K); [22] Zheng et al. (contradicts the 2.8 muB statement; technique mislabelled); [23] Oubaid et al. (Pb21m supported; sample characterization not visible in the abstract); [28] Vanko et al. (spin-crossover molecules, not a metallic ladder); [40] Strassle et al. (Pb equation of state outside the range used).
- **Could not access or not found:** [16] (record mismatch: the volume and page give a paper on Ba1-xKxFe2Se3; abstract read only), [18] (no record found), [20] (abstract only; silent on the DMRG statement), [44] (full text blocked).
- **Relevant work not cited:** Moessbauer to 9.9 GPa [C-006]; neutron and muon to 2.6 GPa that did not reproduce the 1 GPa anomaly [C-003]; sample-dependence studies [C-007, C-024]; a 2026 preprint on BaFe2S3 transport to 13.3 GPa [C-008].

Most outside sources were read at abstract level only. Statements resting on abstracts are marked in the claim blocks and sources table.

## 7. Methods

Nine topics were examined (`05_methods.md`). Sound: the structural analysis for the symmetry change, the helium medium, the choice of the same neutron instrument for the 7.7 and 9.9 GPa patterns, the clarity of the transport curves, and the authors' open statements of the limits of their probes. Gaps that touch several claims: the pressure scales of four cells (three gauges, three media) are not shown to agree; the XES processing, calibration and S0 are undisclosed; the number of independent samples per result is not given; the superconducting evidence lacks field, current or susceptibility tests; the XES and transport data are not deposited. The checklist close-out answers all 29 items (three comply, 25 depart, one has insufficient detail).

## 8. What would settle the open questions

1. Order parameter and superconducting volume fraction on one sample at one pressure (muon spin rotation or Moessbauer plus ac susceptibility), or resistivity and neutron diffraction on the same crystal in a common cell. This alone would decide F-02 and F-03.
2. A common pressure standard: a second gauge in the neutron cell at the measurement temperature, ruby linewidths at low temperature in the transport cell, and the gold and ruby values of the XRD cell (A-03, A-04, F-01).
3. Field and current dependence of the 7.5 and 8.2 GPa resistive drops, resistance below 2 K, and ac susceptibility (E-02, E-03).
4. An absolute calibration of the IAD with disclosed window, normalisation and S0, an Fe-S reference under pressure, and the temperature dependence of the satellite (D-02, D-05, G-01).
5. An orbital-resolved measurement under pressure (polarised XAS, resonant inelastic scattering or ARPES) (G-02).
6. A finer neutron pressure mesh between 7.7 and 10 GPa, with a stated detection limit at 9.9 GPa (C-02, E-06).
7. Ambient-pressure resistivity, TN and composition of the crystals used; deposit of XES and transport data (A-01, A-05).

No claim is Critical, so no set is needed to resolve Critical findings; items 1-3 together with 4 would resolve the Major findings on the headline claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: stripe-type AFM order robust up to 7.7 GPa | established |
| D-05: local iron moment suppressed by nearly 80% | established in part (a fall in an uncalibrated IAD signal, 76-86% at 12-20 GPa) |
| F-02: superconductivity emerges while long-range order is present; the two coexist | established in part (nominal pressure windows overlap across separate experiments; not shown on one sample or a common pressure scale) |
| G-01: pressure-induced decoupling of ordered and local moments | established in part |
| G-02: the dichotomy points to an orbital-selective mechanism | established in part (compatible, not distinguished from spin-state or covalency effects) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample characterization and same-batch statement | 1 | Cannot Evaluate | Minor | Low |
| A-02 | Pressure by ruby with gold cross-check (XRD cell) | 1 | Supported | none | Medium |
| A-03 | Pressure uncertainty below 0.3 GPa (neutron cell) | 2 | Partially Supported | Major | Medium |
| A-04 | Daphne 7373 quasi-hydrostatic into the GPa range | 2 | Unsupported | Minor | Medium |
| A-05 | Data deposits | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Base temperatures of the neutron patterns | 1 | Partially Supported | Cosmetic | High |
| B-01 | Odd-H reflections vanish between 0.3 and 1.5 GPa | 2 | Supported | none | Medium |
| B-02 | A structural transition near 1 GPa | 2 | Supported | none | Medium |
| B-03 | Cmcm stable to 16.5 GPa with no further transition | 2 | Partially Supported | Minor | Medium |
| B-04 | Coincidence with the reported magnetic anomaly | 2 | Partially Supported | Minor | High |
| B-05 | Structural basis for reinforced magnetic correlations | 2 | Unsupported | Minor | Medium |
| C-01 | Stripe order persists to 7.7 GPa | 2 | Supported | none | Medium |
| C-02 | Moment 1.4 +/- 0.2 muB, then abrupt suppression | 2 | Supported | none | Medium |
| C-03 | No broadening or gradual decrease of magnetic reflections | 2 | Partially Supported | Minor | Medium |
| C-04 | Localized electrons shielded from metallization | 2 | Unsupported | Minor | Medium |
| C-05 | Moment indistinguishable from the ambient value | 1 | Supported | none | Medium |
| D-01 | Kbeta XES measures local spin through 3p-3d exchange | 1 | Supported | none | Medium |
| D-02 | XES tracks the total moment, localized and itinerant, in BaFe2S3 | 2 | Partially Supported | Major | Medium |
| D-03 | Kbeta-prime intensity decreases steadily from ambient pressure | 2 | Partially Supported | Minor | Medium |
| D-04 | Half at 5 GPa, 30% at 8 GPa, plateau near 20% | 2 | Partially Supported | Minor | High |
| D-05 | Local moment suppressed by nearly 80% | 2 | Partially Supported | Major | Medium |
| E-01 | Loss of the Mott state with incomplete metallization near 7 GPa | 1 | Supported | none | High |
| E-02 | Onset of superconductivity near 10 K at 7.5 GPa | 2 | Partially Supported | Major | Medium |
| E-03 | Onset near 22 K at 8.2 GPa | 2 | Partially Supported | Major | Medium |
| E-04 | Superconductivity at 7.5 and 8.2 GPa, absent at 5.5 and 9.8 GPa | 2 | Partially Supported | Major | Medium |
| E-05 | Fermi-liquid T^2 resistivity at 9.8 and 12 GPa | 1 | Partially Supported | Minor | Medium |
| E-06 | Maximum Tc between 7.7 and 10 GPa | 2 | Partially Supported | Minor | Medium |
| F-01 | The superconducting and magnetic pressure ranges overlap | 2 | Partially Supported | Major | Medium |
| F-02 | Superconductivity and long-range order coexist in BaFe2S3 | 3 | Partially Supported | Major | Medium |
| F-03 | Orbital selectivity removes the need for phase separation or criticality | 3 | Unsupported | Major | Medium |
| G-01 | Pressure-induced decoupling of ordered and local moments | 2 | Partially Supported | Major | Medium |
| G-02 | The dichotomy points to orbital-selective delocalization | 3 | Partially Supported | Major | Medium |
| G-03 | Orbital selectivity as the most natural interpretation | 2 | Partially Supported | Minor | Medium |
| G-04 | Model system and rare example of coexistence | 2 | Unsupported | Minor | Medium |
| H-01 | Ambient TN of about 120 K and ordered moment of 1.3-1.5 muB, citing [16] | 1 | Partially Supported | Minor | High |
| H-02 | Tc of about 24 K, citing [9] | 1 | Partially Supported | Cosmetic | High |
| H-03 | First iron-based superconductors lacking a two-dimensional square lattice | 1 | Supported | none | High |
| H-04 | Hubbard and DMRG calculations for stripe magnetism with itinerant carriers, citing [20] | 2 | Cannot Evaluate | Minor | Low |
| H-05 | BaFe2Se3, "resonant inelastic x-ray scattering and neutron experiments", citing [22] | 1 | Partially Supported | Minor | Medium |
| H-06 | Ordered moment in the selenide stabilizes at about 2.8 muB under pressure, citing [22] | 2 | Contradicted | Minor | High |
| H-07 | Previous studies were limited to low pressure | 1 | Partially Supported | Minor | Medium |
| H-08 | Itinerant electrons in agreement with BaFe2Se3 calculations, citing [32] | 1 | Supported | none | Medium |
| H-09 | Orbital-selective Mott phase predicted for BaFe2X3, with spectroscopic support | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takahashi, H. et al., Pressure-induced superconductivity in the iron-based ladder material BaFe2S3, Nature Materials 14, 1008 (2015); read as arXiv:1507.05864v1 | full_text | confirmed |
| C-002 | Chi, S. et al., Magnetic precursor of the pressure-induced superconductivity in Fe-ladder compounds, Phys. Rev. Lett. 117, 047003 (2016); read as arXiv:1606.09223 | full_text | confirmed |
| C-003 | Zheng, L. et al., Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 under pressure, Phys. Rev. B 98, 180402 (2018); read as arXiv:1807.10703 | full_text | confirmed |
| C-004 | Zheng, W. G. et al., Universal stripe order as a precursor of the superconducting phase in pressurized BaFe2Se3 spin ladder, Communications Physics 5, 183 (2022) | full_text | confirmed |
| C-005 | Yamauchi, T., Hirata, Y., Ueda, Y. & Ohgushi, K., Pressure-induced Mott transition followed by a 24-K superconducting phase in BaFe2S3, Phys. Rev. Lett. 115, 246402 (2015) | abstract | confirmed |
| C-006 | Materne, P. et al., Bandwidth controlled insulator-metal transition in BaFe2S3: A Moessbauer study under pressure, Phys. Rev. B 99, 020505 (2019) | abstract | confirmed |
| C-007 | Sun, H. et al., Nonsuperconducting electronic ground state in pressurized BaFe2S3 and BaFe2S2.5Se0.5, Phys. Rev. B 101, 205129 (2020) | abstract | confirmed |
| C-008 | Aoyama, T. & Ohgushi, K., Magnetotransport properties of iron-based ladder compounds BaFe2S3 and BaFe2Se3 under high pressure, arXiv:2607.07326 (2026), preprint | full_text | confirmed |
| C-009 | Caron, J. M. et al., Orbital-selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3, Phys. Rev. B 85, 180405(R) (2012) | abstract | confirmed |
| C-010 | Ootsuki, D. et al., Coexistence of localized and itinerant electrons in BaFe2X3 (X=S and Se) revealed by photoemission spectroscopy, Phys. Rev. B 91, 014505 (2015) | abstract | confirmed |
| C-011 | Lafuerza, S., Carlantuono, A., Retegan, M. & Glatzel, P., Chemical sensitivity of Kbeta and Kalpha x-ray emission from a systematic investigation of iron compounds, Inorg. Chem. 59, 12518 (2020) | abstract | confirmed |
| C-012 | Vanko, G. et al., Probing the 3d spin momentum with x-ray emission spectroscopy: the case of molecular-spin transitions, J. Phys. Chem. B 110, 11647 (2006) | abstract | confirmed |
| C-013 | Rueff, J.-P. et al., Pressure-induced high-spin to low-spin transition in FeS evidenced by x-ray emission spectroscopy, Phys. Rev. Lett. 82, 3284 (1999) | abstract | confirmed |
| C-014 | Strassle, T., Klotz, S., Kunc, K., Pomjakushin, V. & White, J. S., Equation of state of lead from high-pressure neutron diffraction up to 8.9 GPa and its implication for the NaCl pressure scale, Phys. Rev. B 90, 014101 (2014) | abstract | confirmed |
| C-015 | Klotz, S., Chervin, J. C., Munsch, P. & Le Marchand, G., Hydrostatic limits of 11 pressure transmitting media, J. Phys. D: Appl. Phys. 42, 075413 (2009) | abstract | unverified |
| C-016 | Yokogawa, K., Murata, K., Yoshino, H. & Aoyama, S., Solidification of high-pressure medium Daphne 7373, Jpn. J. Appl. Phys. 46, 3636 (2007) | abstract | confirmed |
| C-017 | Nakamura, Y., Takimoto, A. & Matsui, M., Rheology and nonhydrostatic pressure evaluation of solidified oils including Daphne oils by observing microsphere deformation, J. Phys.: Conf. Ser. 215, 012176 (2010) | abstract | confirmed |
| C-018 | Craco, L. & Leoni, S., Microscopic description of localization-delocalization transitions in BaFe2S3, Phys. Rev. B 98, 195107 (2018) | abstract | confirmed |
| C-019 | Herbrych, J. et al., Spin dynamics of the block orbital-selective Mott phase, Nature Communications 9, 3736 (2018) | abstract | confirmed |
| C-020 | Ying, J., Lei, H., Petrovic, C., Xiao, Y. & Struzhkin, V. V., Interplay of magnetism and superconductivity in the compressed Fe-ladder compound BaFe2Se3, Phys. Rev. B 95, 241109 (2017) | abstract | confirmed |
| C-021 | Oubaid, Y. et al., New insight on the properties of the superconducting iron spin ladder BaFe2S3, Frontiers of Physics 21, 055201 (2026) | abstract | confirmed |
| C-022 | Nambu, Y. et al., Orbital-selective Mott transition in the iron-based ladder compound BaFe2S3, Phys. Rev. B 92, 054520 (2015), as cited by the paper (reference [18]) | none | unverified |
| C-023 | Amigo, M. L. et al., Revisiting the influence of Fe excess in the synthesis of BaFe2S3, Phys. Rev. Materials 5, 094801 (2021) | metadata | unverified |
| C-024 | Amigo, M. L. et al., Laser-assisted floating zone growth of BaFe2S3 large-sized ferromagnetic-impurity-free single crystals, Crystals 11, 758 (2021) | abstract | confirmed |
| C-025 | Rueff, J.-P. et al., Magnetism of Invar alloys under pressure examined by inelastic x-ray scattering, Phys. Rev. B 63, 132409 (2001) | abstract | confirmed |
| C-026 | Craco, L. & Leoni, S., Pressure-induced orbital-selective metal from the Mott insulator BaFe2Se3, Phys. Rev. B 101, 245133 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Not reachable from the review environment: the CCDC deposits (2543119-2543124), the ILL data DOIs, the publisher page of Klotz et al. (Cloudflare block), IOP and APS full texts. Deposits and those texts are unverified.
- Of the 26 sources in Appendix B, five were read in full text (C-001, C-002, C-003 and C-008 as arXiv versions, C-004 as published), 19 at abstract level, one at record level (C-023) and one could not be found (C-022). Statements resting on abstracts carry Medium or Low confidence.
- Not found or not opened: ref. [18] (no record), ref. [16] (abstract of the paper at the cited location only), ref. [20] (abstract only), ref. [44] (full text), ref. [23] (abstract only), refs. [17], [19], [21], [33]-[36] (no full text).
- Numbers read from figures (S/S0, resistivity, magnetic peak heights) carry reading errors of about 0.03 on the S/S0 axis and 3% on resistivity.
- The supplementary information has no note on the XES; the main text points to one. Nothing else was missing from the supplied material.
- The method copy used here has no technique or claim checklist cards, so the checks for single-crystal diffraction, neutron diffraction, XES and transport were built from general knowledge and the cited literature (items P-23 to P-29), not from cards.
- Whole review done by a single agent (no sub-agents; Phase 7 was not run in a fresh context). The review was interrupted by a usage limit during Phase 0 and resumed.
