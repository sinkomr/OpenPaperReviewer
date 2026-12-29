# Review of "Josephson effect in symmetry-mismatched van der Waals hybrid junctions of NbSe2-Bi2Sr2CaCu2O8+x and NbSe2-Bi2Sr2-xLaxCuO6+y"

| | |
|---|---|
| Paper | arXiv:2610.29021v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper stacks NbSe2 flakes on the cuprates Bi2212 and La-doped Bi2201 and reports Josephson coupling below about 7 K. That central result stands: there is a zero-voltage current, integer Shapiro steps and, in one device, a field interference pattern. The characteristic voltage IcRn is far above earlier Pb junctions, but its quoted value of about 0.3 mV depends on a normal-state resistance that is never defined (B-01). The most important quantitative problem is that the interference period is read as a 1.4 nm barrier thickness while field penetration into the electrodes is left out; with the paper's own NbSe2 thickness the period should be at least 15 times smaller than observed (D-02). The pairing-symmetry interpretation is not established by the few devices and large scatter.

**In plain language.** The authors glued two different superconductors together and showed that current can pass between them without resistance. That part is convincing. How strong the coupling is, how much of the contact area takes part, and what it says about the nature of superconductivity in the copper oxides are less certain than the paper suggests.

## 2. What the paper establishes

- Both kinds of junction superconduct across the interface below the NbSe2 transition (A-01, A-04, F-01).
- Integer Shapiro steps follow nhf/2e in three devices, over a wide frequency range in one (C-01). This is carefully shown.
- An in-plane field modulates the critical current of one junction with side lobes (D-01); a small supercurrent survives 1.5 T out of plane (D-04).
- The IcRn products exceed those reported for Pb/Bi2212 junctions by well over an order of magnitude on any reading of Rn (B-02).
- The calculated twist dependence has the symmetry the text describes, including a zero at 15 degrees for pure gaps (E-01, E-02).
- A1 has a diode efficiency of 0.15 at 6 K (C-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The coupling strength rests on an undefined Rn (B-01)

No definition of Rn is given. For A1 the implied 1.25-1.4 ohm is near the finite-voltage slope, while V/I at 0.2 mA and the resistance just above the transition (3.3-3.5 ohm) would give about 0.6 mV. For B1 the implied 4.8 ohm matches neither the high-bias slope (about 2.5 ohm) nor the resistance above the transition (7.7 ohm). These are readings of Fig. 1, giving a range of roughly 0.15-0.6 mV. Stating Rn and measuring well above both gaps would settle it.

#### I-2: The interference period is not that of a 1.4 nm thick, 14 um wide junction (D-02, D-03)

The relation between period and area is Phi0 = B (W d_m), where the magnetic thickness d_m includes screening in both electrodes, d_m = d + lambda1 tanh(t1/2 lambda1) + lambda2 tanh(t2/2 lambda2). Stacked junctions are analysed this way in [C-002] and [C-003]. With NbSe2 50-200 nm thick and lambda about 120 nm [C-004], the NbSe2 term alone is 25-82 nm, so a 14 um junction would have a period of at most 1.8-6 mT. About 100 mT is observed. Either the interfering region is far narrower than the flake (below about 1 um), or the pattern arises from something like a stack of atomically spaced junctions; the paper's data do not decide. The statement that current is suppressed at the junction centre, drawn from a hand-shaped profile over the 14 um width, then has no established basis. Measuring both flake thicknesses and comparing junctions of two widths would settle it.

#### I-3: The data do not yet address pairing symmetry (F-02)

The calculation gives normalized curves with no absolute value and is not plotted against data. Jc at the three Bi2201 angles (110, 197, 200 A/cm2) sits beside a fourth device at 34 A/cm2 of unknown angle, angles come from flake edges without uncertainty, and the text's angles for B3 and B4 disagree with Table I. The finite current in B1, near a predicted node, is interesting but can also come from disorder, angle error or symmetry breaking at the interface, so it does not establish an s-wave component (E-05; the paper words this cautiously). The junctions are a candidate platform; several devices per angle with independently measured orientation are needed.

## 4. Minor and cosmetic points

- A-02 (cosmetic): transitions are near 90 K and 28 K, not 80 and 20 K.
- A-07: the NbSe2 critical-current assignment relies on an unavailable figure.
- B-03: the abstract of ref. 20 gives 0.5-8 uV, not 1.2-7.7 uV; "orders or magnitude" typo.
- B-04: the Pb-YBCO comparison could not be checked.
- B-05: a high IcRn in two devices does not show interface quality across a set whose Jc varies 89-fold.
- B-06: the fitted gaps (7.3 and 4.8 meV) are far above the NbSe2 gap, and the B1 curve misses the 5-6 K points.
- C-02: steps were studied only near Tc.
- C-03: A2's asymmetry is shown only under microwaves.
- C-04: the diode asymmetry implies a skewed effective current-phase relation, not an intrinsic second harmonic at the interface; self-fields and trapped vortices can produce it [C-005]. Field reversal, thermal cycling and size dependence would separate these.
- C-06: a "typical 10%" is not shown; clean NbSe2 junctions are near zero at low field [C-006].
- C-07: one device cannot show greater susceptibility to vortices; the asymmetry is about 6% at 1.6 K.
- E-04: a 0 against 15 degree test needs device reproducibility that is not yet shown.
- E-05: B1's finite current does not by itself show an s-wave component (I-3).
- E-06: B3 and B4 are 69 and 65 degrees in Table I, 25 and 29 in the text.
- E-07: no twist-angle uncertainty.
- E-08: oxygen out-diffusion is not tested.
- F-03: novelty could not be verified.
- F-04: the barrier is not identified.
- Other: the Fig. 1 caption names samples S1 and S5; B1's Tc appears as 6.8, 6.9 and 6.6 K; the band energy after Eq. (1) lacks a square; A3 shows more supercurrent at 5 K in Fig. 3c than at 1.6 K in Fig. 3a.

## 6. References

Ref. 20 supports the small IcRn of earlier Pb junctions, with a different range [C-001]. Refs. 29 and 30 support the diode comparison only in part [C-007][C-006]. Refs. 31 and 32 support the stated requirement in part, for a given or intrinsic short-junction current-phase relation [C-012][C-009]; neither treats self-fields or vortices in these junctions. Ref. 13 and ref. 8 support their uses at least in part [C-005][C-003]. Ref. 21 could not be read [C-011]; refs. 18 and 28 were read as abstracts, which do not give the compared values [C-010][C-008].

## 7. Methods

Microwave measurements are thorough for integer steps. The field maps are well resolved, but their analysis omits penetration depth. Rn, the Ic criterion, flake thicknesses, uncertainties and data availability are missing. Twist angles are rough, and device scatter is large relative to the effects discussed.

## 8. What would settle the open questions

1. Define Rn and show I-V curves to several mV for A1 and B1 (I-1).
2. Give flake thicknesses and measure interference on junctions of different width (I-2).
3. Field-reversal and thermal-cycle tests of the diode asymmetry (C-03, C-04).
4. Several junctions near 0 and 15 degrees with diffraction-verified angles (I-3).
5. Shapiro maps at 1.6 K; post the supplement and raw data.

There are no Critical findings; items 1 and 2 resolve the main quantitative ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Josephson currents below 7 K | established |
| B-01: IcRn can reach about 0.3 mV | established in part |
| B-02: much above earlier Pb and Nb junctions | established for Pb; the Nb values are unverified [C-011] |
| C-01: integer Shapiro steps | established |
| D-01: Fraunhofer pattern observed | established |
| E-03: comparison with coherent-tunnelling theory | established, as a qualitative comparison |
| F-02: platform for pairing symmetry | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Zero-resistance state below 7 K | 1 | Supported |  | High |
| A-02 | Cuprate transition temperatures | 1 | Partially Supported | Cosmetic | High |
| A-03 | CDW bump | 1 | Supported |  | Medium |
| A-04 | Junction Tc set by NbSe2 | 1 | Supported |  | High |
| A-05 | SIS-like hysteresis in A1 | 1 | Supported |  | Medium |
| A-06 | High damping in B1 | 1 | Supported |  | Medium |
| A-07 | Second jump assigned to NbSe2 | 1 | Cannot Evaluate | Minor | High |
| B-01 | IcRn of about 0.3 mV | 2 | Partially Supported | Major | Medium |
| B-02 | IcRn far above earlier junctions | 2 | Supported |  | Medium |
| B-03 | Orders of magnitude and quoted ranges | 1 | Partially Supported | Minor | Medium |
| B-04 | Comparable to Pb-YBCO | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Interface quality | 2 | Partially Supported | Minor | Medium |
| B-06 | Modified AB fits | 2 | Unsupported | Minor | High |
| C-01 | Integer Shapiro steps | 1 | Supported |  | High |
| C-02 | Second harmonic subdominant | 2 | Partially Supported | Minor | Medium |
| C-03 | Diode effect in A1 and A2 | 2 | Partially Supported | Minor | High |
| C-04 | Diode requires second harmonic and TRSB | 2 | Partially Supported | Minor | Medium |
| C-05 | Diode efficiency 15% at 6 K | 1 | Supported |  | High |
| C-06 | Larger than NbSe2 homojunctions | 2 | Partially Supported | Minor | Medium |
| C-07 | Susceptibility to extrinsic effects | 2 | Unsupported | Minor | Medium |
| D-01 | Fraunhofer pattern observed | 2 | Supported |  | High |
| D-02 | Tunnelling distance 1.4 nm | 2 | Contradicted | Major | High |
| D-03 | Central suppression of current | 2 | Unsupported | Major | Medium |
| D-04 | Persistence in perpendicular field | 1 | Supported |  | Medium |
| E-01 | Calculated angular dependence | 1 | Supported |  | Medium |
| E-02 | Suppression at 15 degrees | 1 | Supported |  | High |
| E-03 | Comparison with theory | 2 | Supported |  | Medium |
| E-04 | Phase-sensitive scheme | 2 | Partially Supported | Minor | Medium |
| E-05 | Angle insensitivity favours s-wave | 2 | Unsupported | Minor | Medium |
| E-06 | Twist angles B3 and B4 | 1 | Contradicted | Minor | High |
| E-07 | Twist angles from edges | 2 | Partially Supported | Minor | Medium |
| E-08 | Cause of Jc variation | 2 | Unsupported | Minor | Medium |
| F-01 | Josephson currents across both junction types | 2 | Supported |  | High |
| F-02 | Platform for pairing symmetry | 2 | Partially Supported | Major | Medium |
| F-03 | First conventional-cuprate vdW junctions | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Built-in barrier | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Mößle and R. Kleiner, c-axis Josephson tunneling between Bi2Sr2CaCu2O8+x and Pb, Phys. Rev. B 59, 4486 (1999) | abstract | confirmed |
| C-002 | N. Yabuki et al., Supercurrent in van der Waals Josephson junction, Nat. Commun. 7, 10616 (2016) | full_text | confirmed |
| C-003 | H. Wang et al., Prominent Josephson tunneling between twisted single copper oxide planes of Bi2Sr2-xLaxCuO6+y, Nat. Commun. 14, 5201 (2023) | full_text | confirmed |
| C-004 | K. Kang et al., Van der Waals π Josephson junctions, arXiv:2201.09185 | full_text | confirmed |
| C-005 | S. Ghosh et al., High-temperature Josephson diode, Nat. Mater. 23, 612 (2024) | full_text | confirmed |
| C-006 | S.-G. Lee et al., Decoupling Josephson coupling and supercurrent nonreciprocity in twisted NbSe2/NbSe2 van der Waals junctions, arXiv:2607.06304 | full_text | confirmed |
| C-007 | Z.-H. Ren et al., Modulation of Josephson coupling and superconducting diode effect in twisted NbSe2/NbSe2 van der Waals junctions, Phys. Rev. Applied 25, L011003 (2026) | abstract | confirmed |
| C-008 | J. Ma et al., Field-free Josephson diode effect in NbSe2 van der Waals junction, Commun. Phys. 8, 125 (2025) | abstract | confirmed |
| C-009 | P. A. Volkov et al., Josephson diode effects in twisted nodal superconductors, Phys. Rev. B 109, 094518 (2024) | full_text | confirmed |
| C-010 | R. Kleiner et al., Pair tunneling from c-axis YBa2Cu3O7-x to Pb, Phys. Rev. Lett. 76, 2161 (1996) | abstract | confirmed |
| C-011 | I. Kawayama et al., Properties of c-axis Josephson tunneling between Bi2Sr2CaCu2O8 and Nb, Physica C 325, 49 (1999) | metadata | unverified |
| C-012 | R. Seoane Souto et al., Tuning the Josephson diode response with an ac current, Phys. Rev. Research 6, L022002 (2024) | full_text | corrected |

## Appendix C: Limits of this review

- The supplement (Figs. S2, S3 at least) is not posted on arXiv.
- Ref. 20, 18, 28, 29 were read as abstracts only; ref. 21 was not read, so the Nb comparison values are unverified. Many background references were not opened.
- Refs. 8, 13, 30, 31, 32 were read as arXiv versions.
- The diode values quoted for ref. 29 beyond its abstract (below 1%, 10.4%) were seen only in search summaries and are unverified.
- Values from figures are readings of the embedded images, about ±3-10%.
- The magnetic-thickness estimate uses a literature penetration depth for bulk NbSe2 at low temperature; a larger value near Tc does not change the conclusion.
- No raw data were available, and no person has checked this review.
