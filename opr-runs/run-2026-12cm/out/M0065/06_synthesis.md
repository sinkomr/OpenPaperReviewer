# Review of "Enhancement of anomalous Hall effect in electron-doped kagome antiferromagnet Mn3Sn"

| | |
|---|---|
| Paper | arXiv:2612.36487 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Hall and magnetization measurements on Mn3Sn and Mn2.75Co0.25Sn crystals. It shows that Co doping changes the Hall response and extends it from above about 270 K down to about 170 K, with a larger Hall resistivity near 205 K. The stated factor of 4 and value of 9 uOhm cm are not what the field-swept figures give (about 3 and 7.4). The most important problem is the mechanism: the enhancement is attributed to stronger Dzyaloshinskii-Moriya interaction and octupolar order, but nothing measures either, and if the resistivity anisotropy is unchanged by Co, the paper's own Hall angles and resistivities imply an anomalous Hall conductivity in the Co crystal no larger than in the parent. The larger Hall resistivity would then be what a more resistive crystal would give. Separately, the temperature sweeps and the field sweeps disagree by up to about a factor of two.

**In plain language.** Adding a little cobalt to this magnetic metal changes a voltage that appears sideways to the current, and lets the effect survive to colder temperatures. The paper says cobalt strengthens the underlying magnetic mechanism. Its own numbers suggest the signal grows mainly because the doped crystal resists current more. Some of the measurements also disagree with each other.

## 2. What the paper establishes

- Co doping changes the anomalous Hall response and widens its temperature window (E-07, C-12).
- The parent shows a large Hall resistivity near room temperature, about 2.3 to 2.4 uOhm cm in isotherms (C-01), with the literature attribution to Berry curvature (E-03).
- The parent loops have a real hump above saturation; the stated subtraction gives about 1.95 uOhm cm at 290 K (C-02).
- The Co crystal shows new magnetic anomalies near 210 K, seen clearly in the susceptibility (B-03).
- The Co field loops lack the sharp overshoot of the parent loops (C-11), and the ordinary Hall term is small (C-06).
- Oriented single crystals were grown and their compositions checked by EDX (A-01).

The susceptibility data along two directions and the parent comparison are clear and informative.

## 3. Main problems

### 3.1 Critical

#### I-1: The mechanism of the enhancement is not shown (E-01)

The abstract attributes the enhancement to Dzyaloshinskii-Moriya interaction and octupolar order, through strain-induced distortion. No measurement here probes any of these. Using the plotted theta_AHA and rho_A (Fig. 4g,h), sigma_A is about theta^2/rho_A (taking the resistivity anisotropy as unchanged): 12 and 10 S/cm at the two maxima, 8.6 and 9.1 S/cm at 300 K (I-2). A topological-Hall explanation with Jahn-Teller-enhanced DMI in [40] (C-002) concerns another geometry and higher doping and does not show this. The statement is a hypothesis. Resolution: first show a rise in intrinsic anomalous Hall conductivity; then test the structure and Berry curvature.

### 3.2 Major

#### I-2: Conductivity and Hall angle (D-02, D-01)

The text says the Hall angle indicates a much stronger intrinsic conductivity. An angle is not a conductivity, rho_xx is not reported, and with equal resistivity anisotropy the plotted data give no increase (calculation in I-1). The companion preprint on the same compositions plots rho_zz of about 233 uOhm cm (parent) and 30 mOhm cm (Co) at 300 K (C-001), which does not reproduce the plotted angles under either unit reading. Its Co value looks like a unit problem, and rho_zz for the measured bars is in missing supplementary figures. Resolution: publish rho_xx, rho_zz and sigma_xy.

#### I-3: Temperature sweeps and isotherms disagree (C-03)

At 0.2 T the loops of Fig. 4 are saturated and should match Fig. 3. They give 2.3 against about 2.85 (parent, 300 K), 2.05 against 3.6 (parent, 285 K) and 2.75 against 5.3 (Co, 300 K). For the parent, Fig. 4 shows no signal at 278 K, where Fig. 3 shows 3.5 to 4 uOhm cm (C-04, Minor, since Fig. 2(a) also puts the transition at 278 K). Fig. 3 was extracted by subtracting the longitudinal signal and Fig. 4 by antisymmetrizing, which may explain part of the gap; the paper does not reconcile them, and the 1.8-fold claim rests on Fig. 3. Resolution: thermal history, geometry factors and reconciled raw data.

#### I-4: The size of the enhancement (C-09, C-10)

Fig. 4(d,h) give 7.2 uOhm cm at 210 K and 7.4 at most, not 9. Maximum to maximum is 7.4/2.43 = 3.0, not 4; at 300 K it is 1.2. The parent has no signal at 210 K, so "near TS1" cannot be a same-temperature ratio. The narrower statement, about three times between the two maxima, stands.

#### I-5: The cause of the additional Hall resistivity (E-02)

The hump in the parent loop is real (C-02), though its 1.95 uOhm cm carries no uncertainty and branch pairing is unstated. Its attribution to non-coplanar spins from 1% excess Mn is untested, and the excess is within EDX resolution. Kimbell et al. caution that inhomogeneous AHE can mimic such signals (C-008, abstract).

#### I-6: Canting and the three magnetic regimes (B-07, E-04)

A net c-axis moment below 210 K is shown; canting of the triangular moments is not. The parent has the same high-field OP > IP ordering that is used as evidence (B-06). The phase below 170 K is labelled a spin spiral, yet its susceptibility, about 0.65 emu/mol-Oe, is about forty times the parent's value between 40 and 270 K. Resolution: neutron diffraction on x = 0.25.

## 4. Minor and cosmetic points

- Rs is quoted roughly 75 to 100 times too small: the Co data give about 40 to 55 cm^3/C, not 0.55 (C-05).
- TN of 412 and 407 K lie above the 400 K data limit; the companion preprint says they are extrapolated (B-01, B-02).
- Zhang et al. do not report that compressive strain lowers TN (E-05).
- a-axis contraction: 0.17% quoted; the companion's lattice constants give 0.26% (A-02).
- Hysteresis widths of 15 K and 75 K are undefined; midpoints differ by about 9 and 10 K (C-08, C-07).
- "about 70% compared to its room-temperature value" should read reduced by about 70% (B-05).
- OP remanences are not resolved in the insets (B-04).
- Table I: c = 5.53 A for the Fe0.25 entry, composition Mn2.42Co0.42Sn, mixed temperatures (E-06).
- Supplement-only statements: spin-glass absence (A-03), xy-plane data (C-13), second crystal (C-14).

## 6. References

[41] (preprint) supports the materials and transitions, with TN as an extrapolation. [40] does not support the compressive-strain statement. [25] (abstract) supports the Berry-curvature attribution. [31], [34], [50] support narrower statements. [30] (preprint) lacks the Jahn-Teller and octupole statements, so that use could not be judged. [38] was read only as an abstract.

## 7. Methods

Delta-mode transport with field antisymmetrization, Laue orientation and two-direction magnetometry are appropriate. Missing: branch pairing and geometry, thermal history, rho_zz in the paper, uncertainties, deposited data and the supplement.

## 8. What would settle the open questions

1. rho_xx, rho_zz, rho_zx on the same bars for both crystals, converted to sigma_xy (resolves the Critical issue, with item 2).
2. Reconciliation of Fig. 3 and Fig. 4 with stated thermal history.
3. Neutron diffraction on Mn2.75Co0.25Sn above and below 210 and 170 K.
4. Branch-resolved analysis of the parent loop with M(H) on the same sample.
5. A second crystal of each composition, with the supplement posted.

The smallest set for the Critical issue is item 1 plus, if sigma_xy does rise, a structural and magnetic probe of the proposed mechanism.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: parent rho_A about 2.35 uOhm cm | established |
| C-02: parent rho_Add about 1.95 uOhm cm | established |
| B-07: WFM phase from canting | established in part |
| C-10: enhanced 4 times near TS1 | established in part |
| C-09: 9 uOhm cm at 210 K | established in part |
| C-11: rho_Add suppressed with Co | established |
| E-03: parent AHE from k-space Berry curvature | established |
| E-01: enhancement from DMI and octupolar order | not established |
| E-07: Co doping tailors the AHE | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX stoichiometry | 1 | Supported | none | Medium |
| A-02 | Lattice contraction | 1 | Partially Supported | Minor | Medium |
| A-03 | Absence of spin glass | 2 | Cannot Evaluate | Minor | Low |
| B-01 | Parent transition temperatures | 1 | Partially Supported | Minor | High |
| B-02 | TN lowered by 5 K | 2 | Unsupported | Minor | High |
| B-03 | Transition near 210 K | 2 | Supported | none | High |
| B-04 | Out-of-plane remanence | 2 | Partially Supported | Minor | Medium |
| B-05 | Parent remanence at 281 K | 1 | Partially Supported | Cosmetic | High |
| B-06 | OP greater than IP as canting | 2 | Unsupported | Minor | High |
| B-07 | WFM phase from canting | 2 | Partially Supported | Major | Medium |
| C-01 | Parent anomalous Hall resistivity | 1 | Supported | none | Medium |
| C-02 | Parent additional Hall resistivity | 2 | Supported | none | Medium |
| C-03 | Co versus parent Hall resistivity at 0.2 T | 2 | Partially Supported | Major | Medium |
| C-04 | Parent Hall signal vanishes below 280 K | 1 | Contradicted | Minor | Medium |
| C-05 | Co values at 300 K and Rs | 1 | Contradicted | Minor | High |
| C-06 | Ordinary Hall coefficient | 1 | Supported | none | Medium |
| C-07 | 75 K hysteresis in Co crystal | 1 | Partially Supported | Minor | Medium |
| C-08 | 15 K hysteresis in parent | 1 | Partially Supported | Minor | Medium |
| C-09 | 9 uOhm cm at 210 K | 2 | Partially Supported | Major | Medium |
| C-10 | Fourfold enhancement | 2 | Partially Supported | Major | High |
| C-11 | Additional Hall term suppressed | 2 | Supported | none | Medium |
| C-12 | Temperature window of the Co AHE | 2 | Supported | none | High |
| C-13 | xy-plane Hall data | 2 | Cannot Evaluate | Minor | Low |
| C-14 | Second crystal | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Hall angle of 0.8% | 2 | Cannot Evaluate | Major | Low |
| D-02 | Stronger intrinsic Hall conductivity | 2 | Unsupported | Major | Medium |
| E-01 | Mechanism of the enhancement | 2 | Unsupported | Critical | High |
| E-02 | Origin of parent additional term | 2 | Unsupported | Major | High |
| E-03 | Berry-curvature origin of parent AHE | 1 | Supported | none | Medium |
| E-04 | Three magnetic regimes | 2 | Unsupported | Major | Medium |
| E-05 | Zhang on compressive strain and TN | 1 | Unsupported | Minor | High |
| E-06 | Highest value among dopants | 2 | Partially Supported | Minor | Medium |
| E-07 | Co doping tailors the AHE | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Paul and Sow, Field-driven phase transition crossover in kagome antiferromagnet Mn3-xCoxSn, Phys. Rev. B (2026) | full_text | confirmed |
| C-002 | Zhang et al., Giant Topological Hall Effect Across a Broad Temperature Window in Co-Doped Mn3Sn Noncoplanar Antiferromagnets, Advanced Science (2026) | full_text | confirmed |
| C-003 | Fan et al., Room-temperature topological spin textures via cobalt substitution in a kagome antiferromagnet, npj Quantum Materials (2026) | abstract | confirmed |
| C-004 | Low et al., Tuning of topological properties in the strongly correlated antiferromagnet Mn3Sn via Fe doping, Phys. Rev. B 106, 144429 (2022) | full_text | confirmed |
| C-005 | Singh et al., Higher order exchange driven noncoplanar magnetic state and large anomalous Hall effects in electron doped kagome magnet Mn3Sn, npj Quantum Materials 9, 43 (2024) | full_text | confirmed |
| C-006 | Yan et al., Room-temperature angular-dependent topological Hall effect in chiral antiferromagnetic Weyl semimetal Mn3Sn, Appl. Phys. Lett. 115, 102404 (2019) | abstract | confirmed |
| C-007 | Low et al., Topological Hall effect instigated in kagome Mn3-xSn due to Mn-deficit induced noncoplanar spin structure, J. Phys.: Condens. Matter 37, 065701 (2024) | abstract | confirmed |
| C-008 | Kimbell et al., Challenges in identifying chiral spin textures via the topological Hall effect, Communications Materials 3, 19 (2022) | abstract | confirmed |
| C-009 | Nagaosa et al., Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1 and S2 were not available.
- Values were read from figures; reading uncertainties are given in 00_extraction.md.
- [38], [25], [34], [50] were read as abstracts; publisher pages for [38] and [50] returned HTTP 503.
- [41], [30], [31] and Nagaosa et al. were read as preprints. D-01 cannot be judged without rho_zz; the comparison uses the preprint of [41].
- Sources used only as background were checked by record, not read.
- The review did not look up the authors or earlier reviews.
