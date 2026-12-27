# Review of "Observation of room-temperature intrinsic antiferroelectricity in van der Waals NbOCl2"

| | |
|---|---|
| Paper | arXiv:2611.24092, v1 (18 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that exfoliated NbOCl2 flakes, regarded as room-temperature in-plane ferroelectrics, show stripes of strong and near-zero SHG; that the dark stripes carry a lower-frequency P1 Raman band (~156 cm-1) earlier associated with a high-temperature antiferroelectric (AFE) phase; and concludes that AFE order is intrinsically stable at room temperature and can be switched to FE by strain (a Ag nanowire) or a ~20 kV/cm field. The observations hold: the SHG stripes (B-01), their close spatial match to the Raman P1 components (D-04, D-08), the nanowire-localised SHG (E-05) and a reversible, thresholded SHG response under bias (F-03, F-05). What does not hold is the identification of the dark regions as an intrinsic AFE phase (D-12, G-05, G-07): the paper makes no structural, compositional or polarization–field measurement, borrows the Raman criterion from heated flakes, and itself notes that the same band has been seen in air-aged flakes. The single most important reason is that the tier-3 claim of a new room-temperature ground state rests on two optical signatures that a centrosymmetric non-AFE or extrinsic phase would also give.

**In plain language.** NbOCl2 is a layered crystal known to be ferroelectric at room temperature. The authors see that some stripes of their flakes do not produce frequency-doubled light and have a slightly different vibration frequency, and they interpret those stripes as a different ("antiferroelectric") arrangement of the atoms that is stable on its own. The measurements are real and interesting, but no measurement looks directly at the atomic arrangement, and other causes such as ageing in air have not been ruled out. The switching experiments show that light emission can be turned on by bending or by voltage, but not yet why.

## 2. What the paper establishes

- **Stripe-like SHG in uniform flakes** (B-01, B-04): three flakes show bright and SHG-dark stripes elongated along b while topography is flat; a single-domain FE model is excluded.
- **A structural, not merely domain, contrast** (D-04, D-08, D-06): spatially resolved Raman shows the P1 band at ~161 cm-1 in bright regions and ~155.5 cm-1 in dark regions, and the ratio map mirrors the SHG map. Because SHG (1064 nm) and Raman (532 nm) are recorded with different lasers, the coincidence argues that the stripes are a property of the sample. This two-technique correlation is the paper's strongest result and makes a purely domain-orientation explanation (Model 2, or sub-resolution antiparallel domains) unlikely.
- **Spatially selective SHG at a Ag nanowire** (E-02, E-03, E-05, E-07): a flake that is SHG-dark away from the wire emits SHG along the wire, with bare-wire and substrate controls shown; the paper states that near-field enhancement cannot be excluded.
- **Reversible, thresholded SHG under bias** (F-01, F-03, F-05): in a b-axis graphene-contacted device, SHG appears above |V| ≈ 10 V on the negative side, with hysteresis, and vanishes on return to 0 V. The nominal field, 10 V / 5 µm = 20 kV/cm, is computed correctly.
- **Literature placement** (G-01, G-02, D-01): the cited thermal P1 assignment is accurately reported, and no earlier report of stable room-temperature AFE in NbOX2 was found.
- **Good practice shown:** substrate and bare-wire SHG controls; crystal axes set by polarized Raman before each experiment; a laser-power Raman test described for heating; the paper itself flags instrumental angular effects, the limits of the strain estimate, and the unexplained polarity dependence.

## 3. Main problems

### 3.1 Critical

**The AFE phase is not identified, and "intrinsic" and "stable" are not tested** (D-12, G-05, G-07; blocked through D-03).
- What is wrong: the claim of a room-temperature AFE ground state rests on SHG silence (any centrosymmetric state) and on the P1L Raman band, whose AFE assignment comes from flakes heated above room temperature (C-001). The paper itself reports that a 156 cm-1 P1 band appears in NbOCl2 after weeks in air without AFE order (p. 7–8), but does not test its own samples for this; that sentence is also cited to a MoS2/TiO2 paper (ref. 45, C-003), so it has no working citation (D-02). No XRD, electron diffraction, STEM, EDS/XPS or polarization–field data are shown (Experimental Section p. 13). Sample age and air exposure are not stated.
- Evidence from verified sources: single-crystal XRD finds bulk NbOCl2 FE at ambient conditions, with its AFE phase (5.7 GPa or 500 K) reverting to FE on release (C-004, full text); theory cited by the paper finds the unstrained material prefers FE and AFE "cannot be stabilized at room temperature" without shear strain (C-006, full text). Neither contradicts the observation in flakes, but both mean that ordinary explanations (air-induced product, residual strain from exfoliation and transfer, a non-AFE centrosymmetric distortion, heating by the 10 mW picosecond SHG beam) must be excluded by measurement, which the paper does not do.
- What would resolve it: micro-diffraction or STEM on SHG-silent, P1L-rich regions of freshly cleaved (ideally inert-cleaved) flakes, establishing the space group, repeated after controlled air exposure; Raman of a deliberately aged flake for comparison.

### 3.2 Major

- **The Raman criterion is transferred to a different regime and is not specific** (D-03, D-10, D-11, G-03): P1L marks a structurally distinct state, but at room temperature its AFE identity is unestablished. The narrower result that stands: the SHG contrast comes from coexistence of FE with a structurally distinct, SHG-inactive state of NbOCl2.
- **Nanowire experiment: mechanism not identified** (E-08, E-09, G-06): the two-fold SHG pattern with maxima along b is what residual FE NbOCl2 gives, and is also the polarization favoured by a metal wire's transverse near-field when b is perpendicular to the wire, so it does not discriminate. Strain is estimated (≤0.26%; ~0.16% if the lift equals the 56 nm wire diameter rather than the 92 nm bump, E-04), not measured, and is below the 0.65% threshold reported for a strain-driven transition along b in the opposite (FE→AFE) direction (C-002, abstract). No Raman P1 evidence of conversion at the wire is shown. One hybrid.
- **Electric-field experiment: unipolar response, untested alternatives** (F-04, F-07, F-08, G-06): the response appears for negative bias only, unlike the symmetric double loop predicted for an AFE (C-006); no current–voltage, contact or sweep-rate data; one device. EFISH from a built-in contact field, charge injection and contact effects are not excluded; ion migration is made less likely by C-007 (no hysteresis along b). Joule heating would lower, not raise, SHG (C-004). The induced SHG (~45 a.u.) is far below the FE regions of the same flake (~10^4 a.u. in Fig. 5c, if units are comparable). The ~20 kV/cm is a nominal average; the paper itself suggests the field concentrates near one electrode.
- **Thickness universality cannot be checked** (B-03): "few-layer to bulk-like" rests on Fig. S3, not supplied; the main text shows only multilayer flakes.
- **Conclusion wording on the origin of the SHG contrast** (G-04): "not attributed to in-plane or out-of-plane ferroelectric polarization" contradicts the paper's own reading of bright regions as in-plane FE; what stands is the narrower statement that the contrast is not an in-plane/out-of-plane domain mixture, supported mainly by Raman (C-03, D-08).
- **Significance outruns results** (G-08): "expands the family of room-temperature 2D antiferroelectrics" depends on the Critical finding; the "versatile platform" rests on one device and one hybrid.

## 4. Minor and cosmetic points

- F-06 (Cosmetic, Contradicted): "a robust positive correlation between Imax and Vmax when Vmax < 10 V" disagrees with Fig. 5f and the preceding sentence; "> 10 V, negative bias" fits the data.
- D-02 (Minor): air-ageing statement cited to ref. 45, a MoS2/TiO2 paper (C-003).
- A-05: uniform P2 intensity does not show compositional homogeneity, especially as P1 is heterogeneous elsewhere.
- B-02: the "~1.5 µm period" has no uncertainty and is near the optical resolution; the oscillation is irregular.
- C-02, C-03: angle-resolved SHG is dominated by an uncorrected instrumental response (Region 2 falls ~100× over 24°), so it neither confirms in-plane polarization nor excludes out-of-plane domains strongly.
- D-05, D-07, E-01: evidence only in Figs S4–S6 (not supplied); intensity fractions (87%, 93%) are not phase fractions unless cross sections are equal.
- D-09: Fig. 3g plots ~25 selected points from a map; the selection rule is not stated.
- D-13: SHG and Raman as monitors of the "AFE-to-FE transition" depend on D-03.
- E-04: AFM bump height (92 nm) exceeds the wire diameter (56 nm).
- E-06: an SHG spectrum at 532 nm cannot identify the FE phase.
- F-02: the device flake shows strong SHG regions next to the dark channel (Fig. 5c).
- F-09: "write-by-voltage, read-by-SHG" logic has no device figures of merit; the response is volatile.
- Wording: "polarization arraignment" (p. 8) should be "arrangement". Ref. 28 lacks year and volume; ref. 33 (birefringent oxyhalides) is cited for electromechanical actuation.
- Pump parameters (pulse width, repetition rate, spot size, integration times) are not stated.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- **Supports:** ref. 41 (C-001, abstract), for the 161→156 cm-1 jump on heating and the P1H/P1L assignment; note the regime (above room temperature). Ref. 40 (C-006, full text), for the predictions cited, though it predicts FE as the unstrained ground state and a symmetric double loop. Ref. 28 (C-007, abstract), for ion-migration switching in NbOCl2, which it finds only along c.
- **Supports in part:** ref. 43 (C-004, full text): AFE NbOCl2 exists only under pressure or heating, reverting to FE at ambient conditions, which the paper does not mention. Ref. 39 (C-002, abstract): strain along the polar axis tunes the transition, but FE→AFE and above 0.65%. Ref. 17 (C-005, abstract): predicts FE and AFE phases; symmetry details not checked.
- **Does not support:** ref. 45 (C-003, abstract) for the air-ageing statement (it is a MoS2/TiO2 paper). Its use for Eq. (1) could not be checked.
- Not read in full: refs 39, 41, 45, 17, 28 (publisher pages refused automated access; abstracts read). All 45 bibliographic records were checked; none carries a retraction; ref. 37 carries a correction.

## 7. Methods

- SHG microscopy (Topic 1): sound for mapping contrast, with substrate controls; pump parameters and acquisition conditions missing, which prevents comparing induced and FE intensities.
- Raman (Topic 2): the spatial Raman–SHG correlation is sound and the central strength; calibration, fits and the basis of the AFE assignment are gaps.
- Structure and composition (Topic 3): absent; the decisive gap for every AFE claim.
- Sample history (Topic 4): not stated; leaves "intrinsic" and "stable" untested.
- Strain (Topic 5): estimated only; geometry inconsistent; near-field not controlled.
- Device (Topic 6): SHG response well shown; electrical characterisation absent.
- Replication and uncertainty (Topic 7): one specimen for each switching experiment; no uncertainties.
- Availability (Topic 8): Figs S1–S6 not supplied; no data statement.

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** Micro-diffraction or STEM on SHG-silent, P1L-rich regions of freshly cleaved flakes, identifying the space group (C2/c or the AFE structure of C-004, versus another centrosymmetric phase).
2. **(Resolves the Critical finding)** SHG and Raman maps of inert-cleaved, encapsulated flakes tracked over time in air, plus EDS/XPS across stripes, to test "intrinsic" and "stable".
3. In-situ Raman P1 under bias and across the nanowire, showing P1L→P1H conversion where SHG appears.
4. For the device: simultaneous I–V, symmetric contacts, several channel lengths, sweep-rate dependence; a dielectric-nanowire control for the strain experiment.
5. Supplying Figs S1–S6; stating pump and acquisition parameters; counts of flakes, hybrids and devices.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-05: observation of room-temperature-stable AFE in NbOCl2 | not established |
| D-12: AFE intrinsically stable at RT without stimuli | not established |
| G-07: NbOCl2 established as a stable RT 2D antiferroelectric | not established |
| B-01: stripe-like SHG in uniform flakes | established |
| B-03: stripes from few-layer to bulk-like | not established (evidence in missing Fig. S3) |
| D-08: SHG map mirrors the P1 component maps | established |
| G-03: SHG signature from AFE and AFE/FE coexistence | established in part |
| G-04: not due to in-plane/out-of-plane FE polarization | established in part |
| E-09: strain-mediated AFE-to-FE with AgNW | established in part |
| F-08: ~20 kV/cm reversible SHG, consistent with AFE→FE | established in part |
| G-06: reversible stimuli-driven AFE-to-FE transition | established in part |
| G-08: expands RT 2D AFE family; platform for nonlinear light | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | CVT growth of NbOCl2 crystals | 1 | Supported | none | Medium |
| A-02 | Raman modes P1–P5 match previous reports | 1 | Supported | none | Medium |
| A-03 | Axis determination by polarized Raman | 1 | Supported | none | Medium |
| A-04 | Uniform 131 nm thickness | 1 | Supported | none | High |
| A-05 | Uniform P2 map implies crystallinity and compositional homogeneity | 2 | Partially Supported | Minor | High |
| B-01 | Stripe-like SHG in a uniform flake | 2 | Supported | none | High |
| B-02 | Periodic oscillation along c with ~1.5 µm period | 2 | Partially Supported | Minor | Medium |
| B-03 | Stripes persist from few-layer to bulk-like flakes | 2 | Cannot Evaluate | Major | Medium |
| B-04 | Model 1 excluded | 1 | Supported | none | High |
| B-05 | Models 2 and 3 both reproduce the contrast qualitatively | 1 | Supported | none | High |
| C-01 | Region 1 flat and negligible; Region 2 decreasing with angle | 1 | Supported | none | High |
| C-02 | Region 2 dominated by in-plane polarization | 1 | Partially Supported | Minor | High |
| C-03 | Absence of angular enhancement in Region 1 excludes out-of-plane polarization | 2 | Partially Supported | Minor | Medium |
| D-01 | Huang et al. reported the 161→156 cm-1 P1 jump attributed to FE→AFE | 2 | Supported | none | Medium |
| D-02 | A 156 cm-1 P1 mode reported in air-aged NbOCl2 (ref. 45) | 1 | Unsupported | Minor | Medium |
| D-03 | P1 frequency as criterion between FE and AFE phases | 2 | Partially Supported | Major | Medium |
| D-04 | P1 shifts from 155.5 to 161.2 cm-1 as SHG increases from S7 to S1 | 2 | Supported | none | Medium |
| D-05 | Laser power independence of the ratio rules out heating | 1 | Cannot Evaluate | Minor | Medium |
| D-06 | Coincidence of SHG-silent and P1L-rich regions argues against heating | 1 | Supported | none | Medium |
| D-07 | Phase fractions 87% and 93% from peak fitting | 2 | Cannot Evaluate | Minor | Medium |
| D-08 | SHG map mirrors the P1 component maps | 2 | Supported | none | Medium |
| D-09 | Closely linear SHG vs I(P1H)/I(P1L) | 2 | Partially Supported | Minor | Medium |
| D-10 | Simultaneous P1L and P1H at S2–S6 shows phase coexistence | 2 | Partially Supported | Major | Medium |
| D-11 | Model 3 robustly supported as the origin of SHG contrast | 2 | Partially Supported | Major | Medium |
| D-12 | Antiferroelectric order intrinsically stable at room temperature | 3 | Unsupported | Critical | Medium |
| D-13 | SHG and Raman established as probes of the AFE-to-FE transition | 2 | Partially Supported | Minor | Medium |
| E-01 | Flake predominantly AFE before transfer | 2 | Cannot Evaluate | Minor | Medium |
| E-02 | b axis perpendicular to the nanowire | 1 | Supported | none | High |
| E-03 | Flake ~89 nm, AgNW ~56 nm | 1 | Supported | none | High |
| E-04 | Maximum bending strain ≈ 0.26% | 2 | Partially Supported | Minor | Medium |
| E-05 | SHG only where NbOCl2 overlies the AgNW | 2 | Supported | none | High |
| E-06 | SHG spectrum at S3 matches the ferroelectric phase | 1 | Partially Supported | Minor | High |
| E-07 | Consistent with strain-induced AFE-to-FE, near-field enhancement not excluded | 2 | Supported | none | Medium |
| E-08 | Two-fold pattern along b is direct evidence of a strain-induced polar axis | 2 | Unsupported | Major | Medium |
| E-09 | Spatially selective, strain-mediated AFE-to-FE transition achieved | 2 | Partially Supported | Major | Medium |
| F-01 | 5 µm channel with b along the current path | 1 | Supported | none | High |
| F-02 | Near-zero SHG at 0 V confirms an AFE-dominated initial state | 2 | Partially Supported | Minor | High |
| F-03 | SHG rises on sweeping to −21 V and decays on return | 2 | Supported | none | High |
| F-04 | Hysteresis consistent with a reversible field-driven AFE-to-FE transition | 2 | Partially Supported | Major | Medium |
| F-05 | No SHG below |Vmax| = 10 V; above it, hysteresis only for negative bias | 2 | Supported | none | High |
| F-06 | Positive correlation between Imax and Vmax when Vmax < 10 V | 1 | Contradicted | Cosmetic | High |
| F-07 | Threshold ~10 V, critical AFE-to-FE field ~20 kV/cm | 2 | Partially Supported | Major | High |
| F-08 | Ultralow field (~20 kV/cm) induces reversible SHG, consistent with AFE→FE switching | 2 | Partially Supported | Major | Medium |
| F-09 | Platform for "write-by-voltage, read-by-SHG" logic | 2 | Unsupported | Minor | Medium |
| G-01 | Intrinsic 2D antiferroelectricity is rare | 1 | Supported | none | Medium |
| G-02 | Stable RT intrinsic AFE in NbOX2 not yet discovered experimentally | 2 | Supported | none | Medium |
| G-03 | The SHG signature originates from AFE and AFE/FE coexistence, evidenced by angle-resolved SHG and Raman | 3 | Partially Supported | Major | Medium |
| G-04 | The SHG behaviour is not due to in-plane or out-of-plane FE polarization | 2 | Partially Supported | Major | Medium |
| G-05 | Observation of room-temperature-stable antiferroelectricity in NbOCl2 | 3 | Unsupported | Critical | Medium |
| G-06 | Reversible, stimuli-driven AFE-to-FE transition demonstrated | 2 | Partially Supported | Major | Medium |
| G-07 | NbOCl2 established as a stable RT 2D antiferroelectric | 3 | Unsupported | Critical | Medium |
| G-08 | Expands the family of RT 2D antiferroelectrics; platform for nonlinear light | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huang et al., APL 124, 111901 (2024) [paper's ref. 41] | abstract | confirmed |
| C-002 | Chen et al., APL 126, 212102 (2025) [ref. 39] | abstract | confirmed |
| C-003 | Li et al., Nano Lett. 19, 4195 (2019) [ref. 45] | abstract | confirmed |
| C-004 | Ye et al., Nat. Commun. 14, 5911 (2023) [ref. 43], read as arXiv:2302.12984 | full_text | confirmed |
| C-005 | Jia et al., Nanoscale Horiz. 4, 1113 (2019) [ref. 17] | abstract | confirmed |
| C-006 | Mao et al., Chin. Phys. Lett. 43, 010703 (2026) [ref. 40], read as arXiv:2508.15200 | full_text | confirmed |
| C-007 | Wang et al., Adv. Sci. e76461 (2026) [ref. 28] | abstract | confirmed |
| C-008 | Terhune, Maker, Savage, PRL 8, 404 (1962) | metadata | unverified |
| C-009 | Seyler et al., Nat. Nanotechnol. 10, 407 (2015), read as arXiv:1504.05247 | abstract | confirmed |
| C-010 | Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017) | abstract | removed |

Unverified: C-008 (only its record was checked); it is cited for the existence of electric-field-induced SHG as an alternative in F-04, and no verdict rests on it.

## Appendix C: Limits of this review

- Supplementary Figs S1–S6 were not supplied and arXiv lists no ancillary files; B-03, D-05, D-07 and E-01 are Cannot Evaluate for that reason.
- Refs 39, 41, 45, 17 and 28 were read at abstract level only (publisher pages refused automated access and no preprints were found); in particular the bending formula of ref. 45 and the sign of strain in ref. 39 could not be checked.
- No raw data were available; intensities were read from the plotted figures (rendered at 100–250 dpi).
- The search for uncited relevant work was limited to the paper's reference list and an arXiv query.
- The run had no tool for sub-agents, so all phases, including Phase 7, were done in one context.
