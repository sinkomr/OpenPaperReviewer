# Review of "Room-temperature Magnetoelastic Coupling in UIr4Al15"

| | |
|---|---|
| Paper | arXiv:2610.01551, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a hysteretic step near 300–314 K in the magnetization of a UIr4Al15 crystal mounted with the field about 45° from c, small step-like lattice and bond-length changes near 320–327 K in zero-field diffraction, and concludes that the compound has giant, bond-driven magnetoelastic coupling. The diffraction shows a small structural anomaly, with caveats, and the space group does not change. The coupling is not established. The most important reason: in a tetragonal crystal the susceptibility at 45° is the mean of the values along c and along a, so it cannot step when neither of them does. The data at 45° also lie outside their range below and above the step. The structure was also never measured in a field or against field direction.

**In plain language.** The authors say that this uranium compound changes its shape and its magnetism together near room temperature. The magnetic jump they see behaves in a way the crystal's symmetry does not allow for the compound itself, so it may come from something else in the measurement or sample. The small change in the crystal is seen without any magnet applied, so it does not show that magnetism and shape are linked.

## 2. What the paper establishes

- The crystal structure (P42/nmc) and bond geometry at 300 and 350 K, with good refinements, and no symmetry change (A-01, A-02, A-06). EDS is correctly described as semiquantitative (A-05).
- Antiferromagnetic order near 20 K with negative Weiss temperature (B-01, B-12).
- A hysteretic step in the tilted-mount magnetization that recurs after remounting the same crystal, suppressed in relative size by field (B-06, B-08).
- A featureless resistivity through the step (C-04).
- Refined lattice and distance changes of order 0.05–0.1% near 325 K, in both thermal directions for the cell and Ir1–Ir2 (D-02, D-03), and a window of low refined displacement parameters mainly in U11 and U22 (D-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The 45° step is not the susceptibility of the lattice (B-03, B-10, B-14)

Linear response in tetragonal symmetry gives χ(45°) = (χa + χc)/2, so a step at 45° requires a step along a or c. Neither shows one (Fig. 2a inset; Fig. S2a at 1 kOe), whatever constant offsets the mounts carry. Any angle error also leaves χ between χa and χc. Read from Fig. 2a (±0.0002 emu Oe⁻¹ mol⁻¹): at 200 K, 45° is 0.0088 against a range of 0.0051–0.0071; at 350 K it is 0.0020 against 0.0033–0.0037. This assumes Fig. 2a is at 1 kOe (the field is not stated; the 45° curve matches the 1 kOe curve of Fig. 2b). If the 0° and 90° data are correct, the excess below the step, about 3 emu mol⁻¹ (5×10⁻⁴ µB per formula unit), depends weakly on temperature and field, as a ferromagnetic inclusion would; the deficit above the step would then need a mount or normalization error too. The error could instead sit in the principal-axis data: the 2011 value at 350 K (about 0.0021) is nearer the 45° curve [C-001]. These are alternatives, not demonstrated causes. The field suppression (B-10) and the change in fitted moment (B-14) follow from the same extra signal. Resolve with weighed crystals, measured holder background, angular rotation at two fields, and several growths.

#### I-2: No magnetoelastic coupling is measured (D-05, E-03, E-04, E-05, E-06)

All diffraction is at zero field (p. 15). No strain against field, no structure against field direction, and no pressure or strain tuning of susceptibility is reported, yet the paper claims coupling to magnetic alignment, sensitivity to magnetic orientation, control by bond tuning and a bond-driven mechanism. The volume step, about 0.1–0.15%, is about ten times smaller than the roughly 1% of FeRh [C-002], and "giant" has no number. In-field dilatometry through the step, at 45° and along a and c, would decide this.

### 3.2 Major

#### I-3: Reproduction and control data disagree with the main figures (B-02, B-07)

The step recurs, but only on one crystal. In Fig. S2a the 0° and 90° reference curves are near zero while Fig. 2a shows 0.003–0.006 for the same directions (the statement that no offsets were applied cannot be checked), and the VSM 45° curve is near zero above the step where the MPMS3 one is 0.002. The mass is not given; if the measured crystal is the diffraction crystal, the moments at 350 K would be only a few 10⁻⁹ emu (recalled instrument sensitivity [C-008] unverified).

#### I-4: Hysteresis does not identify the transition (B-04)

The 10 K hysteresis comes from swept runs with no stabilized ZFCW branch, and would accompany any first-order change, including one in a second phase.

#### I-5: Structural anomaly: size against systematics and timing against magnetism (D-01, D-06, D-07)

Cell changes are visible, but c at 300 K differs by 0.01 Å between Table S1 and Fig. 4a, warm and cool runs differ by about the step, and ADPs disagree between runs by several error bars. Structural midpoints (≈320, ≈327 K) are 13–16 K above magnetic ones (≈304, ≈314 K); thermometer calibrations are not given.

#### I-6: No thermodynamic signature at T′ (C-01, E-07)

Fig. 3a shows at most a faint change of slope at 310 K, so a bulk transition, magnetoelastic or otherwise, is not shown. What stands is an unchanged space group across a small structural anomaly.

#### I-7: Significance statements rest on the unshown coupling (E-08, E-09)

No relation between distances and magnetic properties is given, and no sensing figure of merit.

## 4. Minor and cosmetic points

- A-03: one 0kl plane cannot exclude all twinning or modulation.
- A-04: powder XRD gives no detection limit; the 2011 study saw Ir2Al9 attached to UIr4Al15 [C-001].
- B-09: T′ = 314.5±4.5, 317±4.7, 321.5±5.5 K is consistent with a constant.
- B-05: ΔM is 3.6, 6.4, 6.4 emu mol⁻¹, only roughly constant.
- B-11: the plotted Curie–Weiss curve corresponds to χ0 = −5.4×10⁻⁴, not the printed positive value; µeff and θ differ from 2.65 µB and −54 K reported earlier [C-001].
- C-02: the 343–350 K structure needs a repeat; two greases were used.
- C-03: Cp units should be J mol⁻¹ K⁻¹, not mJ (Dulong–Petit 499 J mol⁻¹ K⁻¹).
- C-05: ρ ≈ 8500 µΩ·cm against about 350 µΩ·cm reported [C-001].
- D-04: most U–Al changes are within error bars; Al6 is 5.01 Å from U (Table S2) and is not a neighbour.
- D-09: phonon hardening or orbital ordering is not tested.
- E-02: refs 8 and 12 report no magnetostriction in their abstracts; full texts were not read.
- SI text quotes R1(all) as the value for observed data; Table S1 density unit reads g/m³.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Tobash et al. 2011 (full text) supports the space group. Its susceptibility shows no step (orientation unstated) and its resistivity is far smaller; the paper does not compare them. Marques et al. (abstract) reports coupling shown by changing magnetic alignment. Refs 8 and 12 could not be judged from abstracts. Records of 27 of 28 main-text references matched by lookup; ref 17's lookup failed by rate limit.

## 7. Methods

Refinements at the two tabulated temperatures are of good quality, and the resistivity null is clear. The gaps are sample mass and holder background, angular consistency, one crystal and one thermal cycle, unreported fit parameters, and no field-dependent strain.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) weighed crystals from two growths, measured holder background, angular rotation at 1 and 10 kOe from 250 to 360 K; (2) dilatometry along a and c versus temperature and field, with the field also at 45°.

Then: diffraction with a calibrated thermometer and repeated cycles; CIFs and raw data; heat capacity with addenda; corrected units.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-03: giant coupling above room temperature | not established |
| E-04: distortions coupled to magnetic alignment | not established |
| E-05: structure sensitive to magnetic orientation | not established |
| D-01: step-like lattice expansion near 320 K | established in part |
| D-06: structure coincides with magnetic anomaly | established in part |
| B-02: reproducible anomaly at tilted orientation | established in part |
| B-03: anisotropic response, anomaly only near 45° | contradicted |
| D-05: bond-driven coupling | not established |
| E-06: bond tuning changes susceptibility | not established |
| E-07: iso-symmetric magnetoelastic transition | established in part |
| D-07: nonmonotonic displacement parameters | established in part |

E-09 (sensing platform) is treated as outlook, not a headline claim.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group and structure type | 1 | Supported | none | High |
| A-02 | U–Ir distances and linkage angle | 1 | Supported | none | High |
| A-03 | No twinning or modulation | 1 | Partially Supported | Minor | Medium |
| A-04 | Phase purity from powder XRD | 1 | Partially Supported | Minor | Medium |
| A-05 | EDS composition is semiquantitative | 1 | Supported | none | High |
| A-06 | No symmetry change from 250 to 370 K | 2 | Supported | none | Medium |
| B-01 | Antiferromagnetic order near 20 K | 1 | Supported | none | High |
| B-02 | Reproducible anomaly at a tilted orientation | 2 | Partially Supported | Major | Medium |
| B-03 | Anomaly only near 45° as intrinsic anisotropy | 3 | Contradicted | Critical | High |
| B-04 | Thermal hysteresis as evidence for the transition type | 2 | Unsupported | Major | Medium |
| B-05 | Magnetization step roughly field independent | 2 | Partially Supported | Minor | Medium |
| B-06 | Remounted repeat on two platforms | 2 | Supported | none | Medium |
| B-07 | Reference curves without offsets or subtraction | 2 | Cannot Evaluate | Major | Medium |
| B-08 | Step suppressed with field | 1 | Supported | none | High |
| B-09 | T′ rises linearly with field | 2 | Unsupported | Minor | High |
| B-10 | Field sensitivity implies lattice coupling | 3 | Unsupported | Major | High |
| B-11 | Curie–Weiss parameters | 2 | Partially Supported | Minor | Medium |
| B-12 | Antiferromagnetic exchange scale | 1 | Supported | none | Medium |
| B-13 | Moment falls when fits include T′ | 2 | Supported | none | Medium |
| B-14 | Moment change as hybridization change | 3 | Unsupported | Major | High |
| C-01 | Heat-capacity feature near 310 K | 2 | Unsupported | Major | Medium |
| C-02 | Transition near 340 K | 2 | Partially Supported | Minor | Medium |
| C-03 | Heat capacity values and units | 1 | Partially Supported | Cosmetic | High |
| C-04 | Smooth resistivity through the anomaly | 1 | Supported | none | Medium |
| C-05 | Resistivity magnitude | 1 | Contradicted | Minor | Medium |
| D-01 | Step-like lattice expansion near 320 K | 2 | Partially Supported | Major | Medium |
| D-02 | Ir1–Ir2 distance step | 2 | Supported | none | Medium |
| D-03 | U–Ir distances change differently | 2 | Supported | none | Medium |
| D-04 | U–Al distances evolve gradually | 2 | Partially Supported | Minor | Medium |
| D-05 | Bond-driven coupling supported | 3 | Unsupported | Critical | High |
| D-06 | Structure coincides with magnetic anomaly | 3 | Partially Supported | Major | Medium |
| D-07 | Displacement-parameter low window | 3 | Partially Supported | Major | Medium |
| D-08 | Anomaly mainly in U11 and U22 | 2 | Supported | none | Medium |
| D-09 | Phonon hardening or orbital ordering | 3 | Unsupported | Minor | High |
| E-01 | Metals rarely show strong coupling at room temperature | 1 | Supported | none | Medium |
| E-02 | Exchange magnetostriction references | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | Giant coupling above room temperature | 3 | Unsupported | Critical | High |
| E-04 | Distortions coupled to magnetic alignment | 3 | Unsupported | Critical | High |
| E-05 | Structure sensitive to magnetic orientation | 3 | Unsupported | Critical | High |
| E-06 | Bond tuning changes susceptibility | 3 | Unsupported | Critical | High |
| E-07 | Iso-symmetric magnetoelastic transition | 3 | Partially Supported | Major | Medium |
| E-08 | Coupling enables probing of bonding | 3 | Unsupported | Major | High |
| E-09 | Rare platform and sensing applications | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tobash et al. 2011 | full_text | confirmed |
| C-002 | de Vries et al., FeRh, arXiv:1205.5193 | abstract | confirmed |
| C-003 | Herbstein 2000 | abstract | confirmed |
| C-004 | García et al. 2009 | abstract | confirmed |
| C-005 | Marques et al. 2025 | abstract | confirmed |
| C-006 | Gallagher et al. 1999 | abstract | confirmed |
| C-007 | Chen et al. 2019 | abstract | confirmed |
| C-008 | SQUID magnetometer sensitivity specification | none | unverified |

## Appendix C: Limits of this review

- No raw data, CIFs or sample masses are available.
- Values read from plots carry the stated reading uncertainties; the paper's figures are low-resolution rasters.
- Only abstracts were read for C-002 to C-007 (C-002 also its introduction).
- The instrument sensitivity figure is unverified and supports no verdict by itself.
- Which crystal was used for magnetometry, heat capacity and transport is unclear.
