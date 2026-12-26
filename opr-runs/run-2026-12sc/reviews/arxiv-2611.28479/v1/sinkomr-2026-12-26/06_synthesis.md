# Review of "Curling Superconducting Vortices by Nematic Fluxon-Skyrmion Interaction"

| | |
|---|---|
| Paper | arXiv:2611.28479v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material, on which several controls rest, was not available.

## 1. Summary

The paper reports a transverse voltage, even in magnetic field, in the superconducting transition of Nb (70 nm) on a skyrmion-hosting La0.67Sr0.33MnO3 film, and attributes it to anisotropic vortex drag from elongated skyrmions, which could then be rewritten with a magnetic tip. The signal itself is clearly shown and is absent from the bare Nb film. Its stated origin is not established. The single most important reason: in Fig. 2d the transverse resistivity resembles the field derivative of the longitudinal resistivity (closely at negative field, less so at positive field), a known signature of a slightly inhomogeneous superconductor, and the main text dismisses that explanation without making this comparison. The enhancement over bare Nb is about 20–40 times in the figures shown, not nearly 100; and reversible, selective control of vortex transport is not demonstrated.

**In plain language.** The researchers see an unexpected sideways voltage when a superconductor sits on a magnet with tiny magnetic whirls, and they say the whirls steer the moving magnetic vortices. The voltage is real in their data. But an uneven superconductor can produce a very similar voltage without any steering, and the data shown do not rule that out. Writing more whirls raised the voltage in one test, but turning it back or steering at will was not shown.

## 2. What the paper establishes

- A transverse resistivity with the same sign for both field polarities appears inside the resistive transition of Nb/LSMO (C-01); it is not a conventional Hall effect (C-03). Raw traces at both polarities are shown, with a small, odd normal-state value that argues against large contact misalignment.
- Bare LSMO shows co-aligned elliptical bubbles in one image (B-03); a second measurement from the published image gives an axis ratio of about 1.3.
- The force-balance formula for two unequal viscosities is algebraically correct (D-01), and a 2 nm spacer leaves the stray field nearly unchanged (D-05).
- A magnetic tip displaced a magnetic bubble (E-03). Imaging across a full field sweep on the hybrid device, and combining tip writing with transport, are valuable experiments.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed mechanism is not separated from inhomogeneity (D-02, D-03)

A superconductor whose transition field differs slightly between parts of a Hall bar gives a transverse voltage that is even in field and proportional to dVxx/dH; the sign depends on which part is stronger and can differ between identically made samples [C-001]. Non-uniform current paths at the onset of superconductivity, including in Nb, have also been reported [C-002]. The paper says Tc inhomogeneity is "definitively ruled out" because the controls would show it too, because it cannot reverse sign on 90° rotation, and because it cannot respond to skyrmion density (p. 9). None of these follows: the controls are different films, two separate bars can differ in sign by chance, and added stray fields can change the local transition. The Nb/SkX transition is visibly broader than that of bare Nb (Fig. 2c,d). Digitizing Fig. 2d, the peaks of the signal and of |dρxx/dH| coincide within about 0.01 T, with r = 0.98–0.99 at negative and 0.93–0.96 at positive field (smoothing 0–15 mT); at positive field the derivative is broader on the high-field side. ρxy/ρxx falls from about 0.06 to 0.004 across the transition. In the four-resistor model [C-001] the field offset needed is a few millitesla (about 4 and 2 mT for a square segment), a few percent of the transition width. The main text gives no viscosity values or ρxx for the two bars, and only three directions, one of them in the supplement; fits are said to be in Supplementary Section 10.

This does not show that inhomogeneity is the cause: two single-peaked curves correlate easily. The ratio of the two field-polarity amplitudes (about 1.8) is not explained by the simplest version of either picture, nor is the reported sweep-direction reversal by the simplest inhomogeneity relation.

![Digitized transverse resistivity and derivative of longitudinal resistivity](figures/fig2d_derivative.png)

*What to look at: the red transverse signal and the black derivative curve peak together; they agree closely at negative field, less so on the high-field side at positive field. From Fig. 2d of Bao et al., arXiv:2611.28479v1; values digitized by this review from the published panel, derivative computed (Gaussian smoothing 5 mT) and scaled separately for each polarity; redrawn.*

**Resolve by:** ρxy against dρxx/dH and dρxx/dT for every bar; several bars per angle, or current and voltage leads exchanged on one cross; ρxx(θ) and ρxy(θ) fitted by one anisotropic tensor.

### 3.2 Major

#### I-2: The enhancement factor is overstated (C-02)

Fig. 2d peaks at about 112 nΩ·cm; bare Nb in Fig. 2c reaches about 5.9 nΩ·cm (4.2 at the transition edge), and that is an odd Hall signal. The ratios are 19–27, or 41 using the largest peak of Fig. 3b. "About one order of magnitude" holds; "about two" needs a like-for-like even component that is not shown.

#### I-3: Coexistence with skyrmions is not shown where the signal peaks (C-05)

The signal is confined to the resistive transition. But the image at −0.36 T (point E, a peak) shows elongated, stripe-like domains mixed with bubbles, the zero-field image is a labyrinth, and the Fig. 3b peaks lie near ±0.1 T with no image at that field and temperature. Imaging temperatures are not given.

#### I-4: Sign reversal with current direction rests on one pair of bars (C-07)

The two bars in Fig. 3b have peaks at different fields, so they are not equivalent, and inhomogeneity alone gives opposite signs in two bars about half the time. The text also reports a sign change with sweep direction. Several bars or a lead exchange are needed.

#### I-5: K ≈ 1 does not identify anisotropy (C-10)

Misalignment and, at the foot of an exponential transition, inhomogeneity also give ρxy ∝ ρxx. Proportionality holds only at low ρxx. The cited K = 2 result is for one cuprate and for the odd Hall signal [C-004].

#### I-6: The sweep-direction reversal cannot be checked (D-04)

The main-text model depends on the sign of B, the angle and the two viscosities, not on sweep history. The paper argues qualitatively for a Bean critical-state origin and refers to Supplementary Note 10.4; that note and the data (Fig. S10) were not available.

#### I-7: The two controls that single out skyrmions and exchange are not available (C-04, D-06)

Absence in bare Nb is shown. The Nb/non-SkX and MgO-barrier results are only in the supplement. Both change more than the intended ingredient: LSMO thickness in one, the growth surface of Nb in the other. Transition curves for these films are needed. These claims are rated Cannot Evaluate, not wrong.

#### I-8: Programmable, reversible control is not demonstrated (E-01, E-02, E-04, E-05)

Fig. 4b is one monotonic five-point sequence with undefined error bars (about ±2 on values 1–17), no ρxx, no stated temperature, field or current, and no counting rule for images that contain elongated, merged domains. Nothing is erased or returned. No transport accompanies the skyrmion motion of Fig. 4d, and Fig. 4c is a schematic. MFM tips can also move vortices in Nb [C-009]. What stands is that Vxy rose during tip writing.

**Resolve by:** write, move and erase cycles with ρxx and ρxy at each step, repeated, with the counting rule and conditions.

## 4. Minor and cosmetic points

- Fig. 3a: |ρxy| reaches about 10^5 nΩ·cm, above ρxx; the curves appear offset by powers of ten without saying so. No fit range or uncertainty (C-09).
- Reconfigurable vortex pinning already exists and is not mentioned [C-008, C-009] (A-01, E-06). Ref. 18 supports only the interface-symmetry part [C-006].
- The cited skyrmion-platform paper was readable only as an abstract [C-003] (A-02); the temperature-window data are in the supplement (C-06), as is the [110] bar (C-08).
- Nb on LSMO has a broader transition than bare Nb (B-01).
- "Number of skyrmions gradually increases" simplifies images that include stripe and labyrinth states (B-02).
- Fig. 3c: the ±0.25 is undefined and larger than the histogram's standard deviation (about 0.11); temperature and field are not given.
- The text refers to a "method section" that the manuscript does not have (p. 10). Ref. 30, cited for MFM tip control, used a spin-polarized STM current [C-005].
- No data availability statement.
- Typographical: "skymion" (Fig. 3 caption); "derives" for "drives" (p. 7).

## 6. References

Ref. 30 does not support its use (different instrument and mechanism) [C-005]. Ref. 44 supports a narrower statement [C-004], as does ref. 18 [C-006]. Ref. 43 could not be judged from its abstract [C-003]. Ref. 25 is relevant prior work and also shows that skyrmion stray fields alone affect vortices in Nb [C-007]. Relevant work not cited: inhomogeneity-induced transverse voltage [C-001, C-002], reconfigurable spin-ice pinning [C-008] and MFM manipulation of vortices [C-009].

## 7. Methods

Sound: raw transverse traces at both polarities; a bare-Nb control; imaging on the transport device over a full sweep. Gaps: no derivative test, current reversal or lead exchange reported; one device per configuration as far as stated; controls and transition curves only in the supplement; undisclosed offsets and fit ranges; no methods section, imaging temperatures, counting rule or data statement.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical issue.

1. Plot ρxy against dρxx/dH and dρxx/dT for every bar, with ρxx for both bars of Fig. 3b.
2. Exchange current and voltage leads on one cross, and measure several bars at several angles.
3. Show a sample in the transition with no skyrmions (same 150 nm film or erased state) and the transition curves of all control films.
4. Write, move and erase cycles with full transport.
5. MFM at the temperature and field of every transport peak.
6. Supply the supplement, methods, offsets and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: even-in-field transverse signal | established |
| C-02: nearly two orders over bare Nb | established in part (about one order) |
| C-05: only where flux flow and skyrmions coexist | established in part (confined to the transition) |
| C-07: polarity reverses between current directions | established in part (one pair of bars) |
| D-02: nematic fluxon–skyrmion interaction | not established |
| E-01: signal linear in written skyrmions | established in part (one sequence) |
| E-05: selective, reversible control | established in part (one-way change on writing) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Vortex landscapes cannot be reconfigured in operation | 1 | Partially Supported | Minor | Medium |
| A-02 | LSMO holds a wide-window skyrmion phase | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | High-quality superconducting layers | 1 | Partially Supported | Minor | High |
| B-02 | Domain evolution with field | 1 | Partially Supported | Minor | High |
| B-03 | Elliptical, co-aligned skyrmions | 2 | Supported | none | Medium |
| C-01 | Even-in-field transverse signal | 2 | Supported | none | High |
| C-02 | Nearly two orders over bare Nb | 2 | Partially Supported | Major | High |
| C-03 | Even response is not a Hall effect | 1 | Supported | none | High |
| C-04 | Absent in Nb and non-SkX controls | 2 | Cannot Evaluate | Major | High |
| C-05 | Only where skyrmions and flux flow coexist | 2 | Partially Supported | Major | High |
| C-06 | Non-monotonic in T, inside THE window | 2 | Cannot Evaluate | Minor | High |
| C-07 | Polarity reverses between current directions | 2 | Partially Supported | Major | High |
| C-08 | Reduced along [110] | 2 | Cannot Evaluate | Minor | Medium |
| C-09 | K = 1.03–1.19 | 2 | Partially Supported | Minor | High |
| C-10 | Linearity marks resistivity anisotropy | 2 | Unsupported | Major | High |
| D-01 | Anisotropic-drag formula | 1 | Supported | none | High |
| D-02 | Nematic fluxon–skyrmion interaction | 3 | Unsupported | Critical | Medium |
| D-03 | Trivial origins ruled out | 2 | Unsupported | Critical | Medium |
| D-04 | Bean state explains sweep reversal | 2 | Cannot Evaluate | Major | Medium |
| D-05 | MgO leaves stray field | 1 | Supported | none | High |
| D-06 | MgO control shows exchange | 3 | Cannot Evaluate | Major | High |
| E-01 | Signal linear in written skyrmions | 2 | Partially Supported | Major | High |
| E-02 | Proof of programmable dissipation | 3 | Unsupported | Major | High |
| E-03 | Skyrmions displaced by tip | 2 | Supported | none | Medium |
| E-04 | Moving skyrmions shifts vortex friction | 3 | Unsupported | Major | Medium |
| E-05 | Selective, reversible transport control | 3 | Partially Supported | Major | High |
| E-06 | Conceptual shift in vortex physics | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Segal, M. Karpovski, A. Gerber, Inhomogeneity and transverse voltage in superconductors, Phys. Rev. B 83, 094531 (2011) | full_text | confirmed |
| C-002 | S. Sengupta et al., Transverse resistance due to electronic inhomogeneities in superconductors, arXiv:2407.16662 (2024) | abstract | confirmed |
| C-003 | Y. Zhang et al., Strain-Driven Dzyaloshinskii-Moriya Interaction for Room-Temperature Magnetic Skyrmions, Phys. Rev. Lett. 127, 117204 (2021) | abstract | confirmed |
| C-004 | A. V. Samoilov, Universal behavior of the Hall resistivity of single crystalline Bi2Sr2CaCu2Ox in the thermally activated flux flow regime, Phys. Rev. Lett. 71, 617 (1993) | abstract | confirmed |
| C-005 | N. Romming et al., Writing and Deleting Single Magnetic Skyrmions, Science 341, 636 (2013) | abstract | confirmed |
| C-006 | X. Xu, Y. Li, C. L. Chien, Anomalous transverse resistance in the topological superconductor β-Bi2Pd, Nat. Commun. 13, 5321 (2022) | abstract | confirmed |
| C-007 | A. P. Petrović et al., Skyrmion-(Anti)Vortex Coupling in a Chiral Magnet-Superconductor Heterostructure, Phys. Rev. Lett. 126, 117205 (2021) | abstract | confirmed |
| C-008 | Y.-Y. Lyu et al., Reconfigurable pinwheel artificial-spin-ice and superconductor hybrid device, arXiv:2011.12472 (2020) | abstract | confirmed |
| C-009 | E. W. J. Straver et al., Controlled Manipulation of Individual Vortices in a Superconductor, arXiv:0810.0790 (2008) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Sections 1–6 and 10, Figs. S1–S11) was not supplied and is not among the arXiv files.
- Full texts of refs. 43 and 30 were refused by the session's network settings; refs. 43, 30, 44, 18, 25 and most added sources were read as abstracts or selected passages. Refs. 45 and 46 were not opened. The record of ref. 3 was not checked.
- Values from figures were digitized from the embedded 300 dpi images; the correlation and ratios carry reading errors of a few percent; their dependence on derivative smoothing is given in 3.1. No raw data were available.
- The Fig. 3c ellipticity (1.30–1.34 over a range of colour thresholds) comes from a published, smoothed MFM image. The domains in Fig. 4 are too small and blurred for a reliable shape measurement, and none is used.
