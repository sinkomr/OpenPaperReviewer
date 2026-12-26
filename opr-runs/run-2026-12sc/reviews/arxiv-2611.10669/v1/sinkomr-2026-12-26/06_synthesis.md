# Review of "Identifying Contributions to the Superconducting Diode Effect through Nonreciprocal Superconducting Properties"

| | |
|---|---|
| Paper | arXiv:2611.10669v1 |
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

The paper reports transport on one [Nb/V/Ta]40 superlattice: a diode effect with a low-field part and a sharp part near the superconducting boundary, a polarity-dependent critical field and transition temperature under bias, and a split of the critical-field asymmetry into parts even and odd in the field tilt angle. The measurements themselves largely stand, including the sharp high-field signal and its tracking in Tc. No finding is rated Critical. The main limit is that the angular split, presented as separating misalignment-induced vortex contributions, was made only on a low-field quantity (0.145 T or less, 1.8 K) and not on the signal near Bc2. The resemblance to orbital-FFLO reports is thin, and no unconventional superconducting state is established. The three nonreciprocal quantities all come from one finite-current resistive boundary, as the paper's own text indicates, so they are not independent confirmations.

**In plain language.** The device passes more supercurrent one way than the other, and this is convincingly measured. A tilt test meant to rule out a mundane cause was done where the effect is small and the field low, not where the most interesting signal is. The three ways of showing the effect are closely linked and are not three separate proofs. Nothing here yet shows an exotic superconducting state, and the paper itself says that remains open.

## 2. What the paper establishes

- A polarity-dependent Jc with a broad low-field lobe that reverses near 0.25–0.3 T between 1.8 and 3.2 K, and sharp peaks near the boundary at 2.2–3.2 K (C-03, C-06). The peaks have partners at negative field and are far larger than a millitesla field offset would produce.
- A bias-induced nonreciprocal shift of Tc whose main sign changes follow the current data, vanishing within 4 mK at low current (D-01, D-03, D-04). The low-current null is a useful control.
- At low field, a tilt-even part of ΔBc2 that peaks at zero angle and a tilt-odd part that vanishes there (B-04), stable in shape under ±0.2° origin shifts (B-08), with a pointwise check of the spline.
- The angle zero is located to a few hundredths of a degree from the Ic maximum (B-01).
- The high-field signal is unlikely to be only a perpendicular-field rectification: it keeps its sign for tilts of both signs and is largest at zero (E-05).
- The coherence length recomputes from the data (A-03).
- Nonreciprocity is measured in Jc, in the critical field under 0.95 Jc and in Tc under 55.6 kA/cm² (E-01). These are three axes of one finite-bias R = RN/2 boundary, which the paper states for Tc. At 1.8 K and 0.15 T, ΔJc/(dJc/dB) from Figs. S7 and S8 is (2.0 ± 0.3 kA/cm²)/(140 ± 15 kA cm⁻² T⁻¹) = 14 ± 3 mT, close to the measured ΔBc2 of −11.7 mT (Fig. S4). A nonreciprocal critical field under current in this platform was reported earlier [C-005] (abstract only).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The vortex-separation method is not applied to the signal near Bc2 (B-03, E-03)

The abstract says the angular dependence of ΔBc2 separates misalignment vortices from the in-plane response and establishes a protocol for the diode effect. ΔBc2 is measured at 0.95 Jc, where the critical fields are at most 0.145 T (Fig. S3), so it probes the low-field diode effect. The sharp signal near Bc2 is at 0.3–1.5 T (Fig. S8) and has no angular decomposition. The same tilt gives a larger perpendicular field there, and Ic changes by 20–28% for 0.1° at 1.4 T (Fig. S2). The tilt test on the current diode (Fig. S9) has 0.5° steps and no stated temperature for the tilted curves. In its favour, the high-field peak is largest at the calibrated zero and keeps its sign at ±0.5° (E-05), and the low-field component is safe against a 0.1° error (about 0.2 kA/cm² out of 2.8). The claims stand for the low-field response. Resolution: ΔJc(θ) in 0.1° steps at a high-field peak.

#### I-2: The orbital-FFLO resemblance is thin (E-02)

The abstract says "These observations" resemble the phenomenology of layered superconductors with a reported orbital-FFLO state. The shared features are a change in Jc(B) and a departure of Bc2(T) above the square-root law. The cited experiment is on NbSe2 flakes near 5 T, identifies the state from upturns of Bc2(T) and Jc(B) and a six-fold in-plane anisotropy, and reports no diode measurement [C-007] (preprint). Theory does give diode sign reversal from orbital coupling in an atomically thin bilayer [C-010] (preprint), not a 120 nm film. Screening currents in multilayers, which can also give non-monotonic nonreciprocity [C-002], are a further alternative. The conclusion concedes that orbital mechanisms cannot be excluded. Resolution: in-plane field-angle dependence, a thickness or period series, and a London or GL calculation for this film.

#### I-3: No unconventional state is shown for the probes to detect (E-04)

The abstract says the work demonstrates that nonreciprocal responses are complementary probes of unconventional superconducting states. The conclusion says the nature of the high-field state remains to be established. The paper shows complementary views of one resistive response; the narrower statement, probes of the high-field response (Sec. I), stands. Resolution: show that the response distinguishes a finite-momentum state from a conventional one, or limit the wording.

## 4. Minor and cosmetic points

- C-04: "physically distinct" from the vortex contribution is firmer than the high-field data show; the conclusion's own wording ("solely", "cannot be excluded") is the supported one.
- C-09: the few-oersted scale of [C-001] is for perpendicular field. For a 120 nm film in parallel field, Φ0/d² = 0.14 T and Φ0/(dξ) ≈ 1 T (ξ ≈ 18 nm at 1.8 K), order-of-magnitude scales that bracket the features. The sign-reversal argument holds against single-barrier rectification but not necessarily against multilayer screening currents [C-002], which are not discussed.
- B-05: the odd part peaks at 2–3°, not "near θ ≈ 1°" as on p. 4 (Contradicted by Fig. 1d, Fig. S5 and SM text).
- B-07: at θ = −1° ΔBc2 is positive for both current signs (Fig. S4).
- B-01: Ic falls 21% and 28% on the two sides of ±0.1°; calibration was shown for one condition.
- B-02: even-in-Bz effects remain in the tilt-even part.
- B-06, B-08: magnitudes differ between current signs and with origin shift (even part −8.6 to −13.9 mT); no offsets or error bars are given.
- B-09, A-05: the link between θc, the even-part width and "enhanced two-dimensional confinement" is not shown; θc is undefined and the two widths are at very different fields.
- A-04: the cusp exceeds a Tinkham curve fixed to the measured end fields by only 0.04–0.10 T.
- C-02, E-06: a change of slope at 0.3 T does not show two regimes or a change of state.
- C-05: the reversal cannot be seen at 3.4 K, and Fig. S8 omits that temperature.
- C-07: at ±0.5° a peak of about half the height remains at lower field, against "does not appear" in the SM.
- C-08: a nominally periodic stack does not exclude a top-to-bottom asymmetry.
- D-02: "closely follows" is a sign comparison only.
- E-07: the formula quoted depends on film thickness, but the explanation offered uses the period.
- Axis unit in Fig. 2b should not be GA cm⁻² T⁻¹ (GA m⁻² T⁻¹ fits the values).
- Fig. S5 caption and text disagree on whether the points come from the spline.
- No device count, sweep protocol, step sizes, uncertainties or open data.

## 6. References

Deep-dives in `04_references/`. [4] and [34] support their use (abstract and preprint). [46] supports the mechanism it is cited for. [9], [41], [45], [47] and [6] support a narrower statement than the use made of them: notably [9] gives a perpendicular-field scale, and [47] is a different system with no diode data. [4], [6] and [41] were read as abstracts only.

## 7. Methods

Good: the low-current Tc null, the pointwise check of the spline decomposition, the origin-shift test, the data for both current signs, and precise location of the Ic maximum. Gaps: the alignment diagnostic is not carried to high field; the dependence among the three observables is not analysed; acquisition protocol, offsets and uncertainties are missing; one device and no structural data.

## 8. What would settle the open questions

1. ΔJc(θ) in 0.1° steps across zero at a high-field peak (for example 3.0 K, 0.5 T), both current signs (I-1).
2. London or GL modelling of a 120 nm film in parallel field, and a thickness or period series (I-2).
3. A zero-bias probe such as kinetic inductance at ± in-plane field (I-3).
4. Overlay ΔBc2 and ΔTc with values predicted from the Jc(T, B) map.
5. Sweep protocol, remanent field, repeats, error bars and deposited data.

No finding is Critical, so no set of experiments is marked for Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: nonreciprocity in Jc, Bc2 and Tc | established |
| B-03: vortex contribution separated by angle dependence | established in part |
| C-03: sharp diode signal near Bc2 | established |
| D-01: nonreciprocity also appears in Tc | established |
| E-02: phenomenology like orbital-FFLO systems | established in part |
| E-03: protocol for assessing vortex contributions | established in part |
| E-04: probes of unconventional states | established in part |
| E-05: high-field response not solely vortex rectification | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | the sample | 1 | Supported | none | Medium |
| A-02 | Bc2 temperature dependence | 1 | Supported | none | Medium |
| A-03 | coherence length | 1 | Supported | none | High |
| A-04 | cusp sharper than Tinkham | 1 | Partially Supported | Minor | Medium |
| A-05 | two-dimensional confinement | 2 | Unsupported | Minor | Medium |
| B-01 | angle calibration | 2 | Partially Supported | Minor | Medium |
| B-02 | parity assignment | 2 | Partially Supported | Minor | Medium |
| B-03 | separating vortices from in-plane response | 2 | Partially Supported | Major | Medium |
| B-04 | even part peaks at zero tilt | 2 | Supported | none | Medium |
| B-05 | angle of the odd-part maximum | 1 | Contradicted | Minor | High |
| B-06 | current reversal, overall shape | 1 | Supported | none | Medium |
| B-07 | sign reversal at every angle | 1 | Partially Supported | Minor | Medium |
| B-08 | tolerance to origin error | 1 | Supported | none | High |
| B-09 | matching angular widths | 2 | Unsupported | Minor | Medium |
| C-01 | inflection near 0.3 T | 1 | Supported | none | Medium |
| C-02 | two regimes | 2 | Partially Supported | Minor | Medium |
| C-03 | sharp diode signal near Bc2 | 2 | Supported | none | Medium |
| C-04 | distinct from vortex contribution | 2 | Partially Supported | Minor | Medium |
| C-05 | low-field component and reversal | 1 | Partially Supported | Minor | Medium |
| C-06 | reversal coincides with inflection | 2 | Supported | none | Medium |
| C-07 | suppression by 0.5 degree tilt | 2 | Partially Supported | Minor | Medium |
| C-08 | no superfluid density gradient | 2 | Unsupported | Minor | Medium |
| C-09 | screening mechanism and field scales | 2 | Partially Supported | Minor | Medium |
| D-01 | nonreciprocity in Tc | 2 | Supported | none | Medium |
| D-02 | Tc tracks Jc nonreciprocity | 2 | Partially Supported | Minor | Medium |
| D-03 | vanishing at low current | 1 | Supported | none | High |
| D-04 | resistive shift, not equilibrium Tc | 1 | Supported | none | High |
| E-01 | three fundamental properties | 2 | Supported | none | Medium |
| E-02 | similarity to orbital-FFLO systems | 2 | Partially Supported | Major | Medium |
| E-03 | protocol for vortex assessment | 2 | Partially Supported | Major | Medium |
| E-04 | probes of unconventional states | 2 | Partially Supported | Major | Medium |
| E-05 | not solely out-of-plane rectification | 2 | Supported | none | Medium |
| E-06 | compatible with a change of state | 2 | Partially Supported | Minor | Medium |
| E-07 | period explains the field scale | 2 | Unsupported | Minor | Medium |
| E-08 | calibration is essential | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al. (doi:10.1103/PhysRevLett.131.027001) | full_text | confirmed |
| C-002 | A. Sundaresh (arXiv:2207.03633) | full_text | confirmed |
| C-004 | R. Kawarazaki et al. (doi:10.35848/1882-0786/ac99b9) | abstract | confirmed |
| C-005 | Y. Miyasaka et al. (doi:10.35848/1882-0786/ac03c0) | abstract | confirmed |
| C-007 | P. Wan et al. (doi:10.1038/s41586-023-05967-z) | full_text | confirmed |
| C-008 | N. F. Q. Yuan and L. Fu (doi:10.1073/pnas.2119548119) | full_text | confirmed |
| C-009 | H. Matsuoka et al. (doi:10.1103/PhysRevResearch.2.012064) | abstract | confirmed |
| C-010 | K. Nakamura (doi:10.1103/PhysRevB.109.094501) | full_text | confirmed |
| C-011 | M. Yu. Levichev et al. (doi:10.1103/PhysRevB.108.094517) | full_text | confirmed |

## Appendix C: Limits of this review

- [4] and [6] (Appl. Phys. Express) and [41] were read as abstracts only. Whether [4] already showed the high-field peak is not known.
- [9], [34], [45], [46], [47] were read as arXiv versions; published versions were not opened.
- Most of the reference list was not checked.
- Phase 7 reopened the local preprint copies and the figures behind the Major findings; abstract-only sources rest on abstracts.
- Raw data are not available; plot values were read from the figures, with the uncertainties given where used.
- The field-scale estimates under C-09 are dimensional arguments, not a calculation of this film.
