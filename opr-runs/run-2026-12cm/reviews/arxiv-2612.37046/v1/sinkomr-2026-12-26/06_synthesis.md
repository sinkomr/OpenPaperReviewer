# Review of "Magnetic Field-Dependent Ultrafast Control of an Antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.37046v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps GdRh2Si2 at 20 K with 800 nm pulses and tracks the (001) magnetic reflection with femtosecond X-ray diffraction in static in-plane fields up to 0.4 T. The central observations hold: the field changes the response, the coherent frequency rises from about 7.4 to 12 GHz, and the early-time rotation reverses sign at high field (given the two-domain assignment). The interpretation is weaker than written. By the paper's own numbers the field is about 27° from the zero-field spin axis and the angle from the field saturates near 72°, not 90°; and the free-energy model, with a two-fold anisotropy and a Zeeman term linear in B, gives the trends but not the magnitudes. The most important reason is that the transition geometry on which the spin-flop reading and the model rest is not established.

**In plain language.** A magnet whose neighbouring layers point in opposite directions was hit with a short laser pulse, and X-rays filmed how its spins swung. A modest external magnetic field made them swing faster and, at higher field, start in the other direction. That part is convincing. The explanation of exactly how the field had rearranged the spins beforehand still needs to be pinned down.

## 2. What the paper establishes

- A static in-plane field of up to 0.4 T clearly changes the light-driven magnetic response (A-01), seen in raw pumped/unpumped ratios, with a long-lived intensity loss at all fields (B-01, B-02).
- The coherent frequency is flat to 0.1 T and then rises (B-09, B-10). The rise is visible without fitting and recurs at 1 mJ/cm2.
- The early-time response reverses between low and high field (B-11, B-07, B-12).
- Within the chosen model, the curvature of the potential rises with field and the reversal follows from a displaced easy axis once the spin is more than 45° from it (C-04, C-05). This was reproduced independently.
- A static field is a working handle on the sign and frequency of the optical response in this antiferromagnet (C-08).

Methods done well: interleaved unpumped shots, a perpendicular-field reference geometry, and a second fluence.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The field geometry and the spin-flop are not established (A-02, A-06, A-08)

The caption of Fig. 2 says the field is parallel to the field-free easy axes. The paper defines φ+Ψ as the angle between spins and field, and at zero field that angle is 27° (Fig. 3A; model inputs φ0 = 27°, Ψ = 0); the schematics in Fig. 1B and Fig. S2B also draw the spins tilted from the field. The same angle then reaches only 62.5° at 0.1 T and about 72° at 0.4 T, a total rotation of 45° rather than the 90° of a spin-flop from parallel to perpendicular (**calculation**: arctan√(I_II/I_I) from Fig. 1C gives 27° and 73°). In the authors' favour, ref. 24 reports that a field along [110] turns moments perpendicular by a domain flip on a 0.08 T scale (C-001), so a transition near 0.1 T is plausible; it is its identification as a completed spin-flop that is open.

**Speculation.** The intensity exchange near 0.1 T could be partly a redistribution of the two 90° domains under the probe. This assumes the spots hold some mixture at some fields; it would change the angle values and the model comparison, but not the observed frequency rise. Spatial maps in field showing single-domain spots at all fields would rule it out. About 20% mixture at zero field would also reconcile the 27° with a parallel field, at the cost of the single-domain assumption.

What would resolve it: azimuthal scans (four or more angles) at each field on mapped spots, and the field direction in crystal coordinates.

#### I-2: The model is not the established energy for this compound and agrees only qualitatively (A-07, C-01, C-03, C-06)

The Zeeman term is linear in B (Eq. 2c) without derivation; the orientation-dependent field energy of a collinear antiferromagnet in ref. 24 is quadratic (C-001). The anisotropy is taken as two-fold and said to be indicated by the single-domain data, but no such analysis is shown, and refs. 24 and 26 report four-fold in-plane symmetry (C-001, C-004). **Calculation** with the paper's parameters: equilibrium angle 47.5° at 0.1 T against 62.5° measured, 79° against 72° at 0.4 T; oscillation amplitude about 2.6° and 0.16° against fitted 6.0 and 1.3 at 0 and 0.4 T. The anisotropy constant K, which sets the model frequency, is not given. Replacing B by B² alone does not fix the fit (it overshoots at 0.2 T), so the other ingredients matter too. The model does reproduce the frequency ratio (about 1.6) and the sign change, so it remains a plausible qualitative picture.

What would resolve it: a fit of static angle and frequency against field with four-fold anisotropy, a B² Zeeman term and the measured field angle, overlaid on data.

#### I-3: The angle extraction rests on an untested mirror assumption (B-05)

Separating rotation from demagnetization assumes the two spots have the same |L|(t), no mixture, and exactly opposite rotations. **Calculation:** at zero field the plotted φ implies the Ψ_I intensity should sit about 13% (≈0.06 in I/I0) above the pinned-field reference curves; in Fig. S2 it lies on them to about 0.02–0.03. If φ_I in fact barely moved, the zero-field rotation at 200 ps would be about 6° instead of 9° (from reading uncertainties of roughly ±0.02 in I/I0, treat these as indicative). Sign and frequency are less exposed than amplitude and absolute angle. Three or more azimuths on one domain would settle it.

## 4. Minor and cosmetic points

- A-04: the "SF field of 0.1 T" cited to refs. 23–25 is not their spin-flop field (about 0.9–1 T for [100]; C-001, C-002, C-003); the 0.08 T scale for [110] is a domain flip (C-001).
- A-05: rotation and domain redistribution are not separated.
- A-09: domain purity of the two spots is not shown.
- A-10: flux normalization is built from the diffraction data; give the scale factors and their uncertainty.
- B-03: "ΨI is higher than ΨII at low fields" holds for Fig. 1C counts, not for the Fig. 2 transients it discusses.
- B-04: "independent of field" should carry a bound.
- B-06: Eq. (S4) as printed returns φ_I; the correct form is tan φ_II = (I_r cos(2φ(0)+Ψ) − sin Ψ)/(cos Ψ − I_r sin(2φ(0)+Ψ)). The plotted curves follow the correct direction.
- B-08: no fit without Φf is shown.
- B-13: several 1 mJ/cm2 angles reuse traces from other fields (disclosed).
- B-14: absorbed fluence is needed to compare with ref. 14.
- B-15: Eq. (4) should be sin(2πft); Ω0 lacks a unit.
- B-16: √I applies to counts, not to rates unless counting time is 1 s.
- C-02: K is missing. C-07: the energy landscape is modelled, not characterized.
- A-03: "(l=0)" should be L = 0. Also "(U_A)" for U_Z on p. 5.
- No data or code statement.

## 6. References

Refs. 24, 25, 23 and 26 support the material's domains and weak in-plane anisotropy, but not a 0.1 T spin-flop field, and give no support for a two-fold basal term. Ref. 14 (read as preprint) supports the zero-field phenomena it is cited for. Ref. 13 was read as an abstract only. Other references had their records checked only; none carried a notice.

## 7. Methods

Diffraction and pump–probe acquisition are sound. The weak points are the two-spot angle extraction, the field geometry, the flux-scale and fit details, and the model's energy terms (I-1 to I-3). No data or code are offered.

## 8. What would settle the open questions

1. Azimuthal scans at each field on domain-mapped spots, with the field vector in crystal axes (smallest set for I-1 and I-3).
2. Magnetization of the same crystal along that direction at 20 K.
3. Refit with four-fold anisotropy and B² Zeeman energy, reporting K and uncertainties, with data overlaid (I-2).
4. Corrected Eq. S4, the full fit-parameter table, scale factors and counting times; deposited data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: field alters the ultrafast spin dynamics | established |
| A-02: while undergoing a metamagnetic transition | established in part |
| B-10: coherent frequency increases with field | established |
| B-11: oscillation amplitude reverses | established |
| C-01: anisotropy–Zeeman interplay explains the findings | established in part |
| C-08: a novel route to optical control | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | field alters dynamics | 2 | Supported |  | High |
| A-02 | metamagnetic transition | 2 | Partially Supported | Major | Medium |
| A-03 | material description | 1 | Partially Supported | Cosmetic | High |
| A-04 | SF field 0.1 T | 1 | Contradicted | Minor | Medium |
| A-05 | rotation away from field | 2 | Partially Supported | Minor | Medium |
| A-06 | spins approach perpendicular | 2 | Partially Supported | Major | Medium |
| A-07 | uniaxial basal anisotropy | 2 | Unsupported | Major | High |
| A-08 | field parallel to easy axes | 1 | Contradicted | Major | Medium |
| A-09 | two uniform domains | 1 | Cannot Evaluate | Minor | High |
| A-10 | flux normalization | 2 | Partially Supported | Minor | Medium |
| B-01 | long-lived reduction | 1 | Supported |  | High |
| B-02 | oscillations per spot | 1 | Supported |  | Medium |
| B-03 | intensity ordering | 1 | Partially Supported | Minor | High |
| B-04 | |L|(t) field-independent | 2 | Partially Supported | Minor | Medium |
| B-05 | ratio isolates angle | 2 | Partially Supported | Major | Medium |
| B-06 | Eq. S4 | 1 | Contradicted | Minor | High |
| B-07 | drift direction | 2 | Supported |  | Medium |
| B-08 | negative drift term required | 2 | Unsupported | Minor | High |
| B-09 | frequency flat at low field | 2 | Supported |  | High |
| B-10 | frequency increases | 2 | Supported |  | High |
| B-11 | amplitude reverses | 2 | Supported |  | Medium |
| B-12 | reversal and drift coincide | 2 | Supported |  | Medium |
| B-13 | lower fluence | 2 | Partially Supported | Minor | High |
| B-14 | consistent with ref. 14 | 1 | Partially Supported | Minor | Medium |
| B-15 | damped-sine fit | 1 | Partially Supported | Cosmetic | High |
| B-16 | counting errors | 1 | Partially Supported | Minor | Medium |
| C-01 | model explains findings | 2 | Partially Supported | Major | High |
| C-02 | K·B0 setting | 2 | Partially Supported | Minor | High |
| C-03 | good model agreement | 2 | Partially Supported | Major | High |
| C-04 | model curvature | 2 | Supported |  | High |
| C-05 | model reversal origin | 2 | Supported |  | High |
| C-06 | linear Zeeman term | 2 | Unsupported | Major | High |
| C-07 | landscape characterized | 1 | Unsupported | Minor | High |
| C-08 | novel control route | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kliemt et al., Phys. Rev. B 95, 134403 (2017), read as arXiv:1703.04114 | full_text | confirmed |
| C-002 | Slade et al., Phys. Rev. B 111, 174421 (2025), OSTI manuscript | full_text | confirmed |
| C-003 | Kliemt and Krellner, J. Cryst. Growth 419, 37 (2015), read as arXiv:1612.00781 | full_text | confirmed |
| C-004 | Ehlers et al., J. Phys.: Condens. Matter 32, 495801 (2020) | full_text | confirmed |
| C-005 | Windsor et al., Commun. Phys. 3, 139 (2020), read as arXiv:2002.01398 | full_text | confirmed |
| C-006 | Becker et al., Phys. Rev. Lett. 118, 117203 (2017) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were read from rendered panels; angles are good to about ±1° and Fig. 1C counts to about ±15 counts/s.
- No raw data or code were available. The model was re-implemented with a K chosen by the reviewer to match the zero-field frequency.
- Sources C-001, C-003 and C-005 were read as preprints and C-002 as an author manuscript; C-006 as an abstract.
- The novelty check was a short web search, not a systematic one.
- References other than those above were checked for record and notices only, not content.
