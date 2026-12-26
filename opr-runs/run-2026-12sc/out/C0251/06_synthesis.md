# Review of "Superconducting levitation and control of a high-reflectivity micromirror"

| | |
|---|---|
| Paper | arXiv:2609.17787, v1 |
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

The paper reports a microfabricated silicon mirror of about 30 µg, carried by four superconducting spheres, levitated in a superconducting quadrupole trap at 3.2 K, stabilized radially by magnetic feedback and read out by interferometry at about 0.1 nm/√Hz near its 167 Hz axial mode. That demonstration holds. What does not yet hold is mostly the step from it to a high-performance optomechanical element: the finesse cannot be checked because the cavity length is not reported, control is shown for the radial motion only, the comparison of lifetimes under light with the earlier sphere needs narrowing to tolerance of higher power, low dissipation is not measured (only a bound Q ≥ 1500 with no stated method), and the "clear path to ground-state cooling" has no budget behind it. Several numbers and labels also need correction, among them the probe power ("several nanowatts" where the data say about 100 nW), an inset axis, "amplitudes" that are RMS values and the shot-noise limit.

**In plain language.** A tiny mirror was made to float on magnets using superconductors, and its position was measured with laser light. That works, for a few minutes at a time. The paper does not yet show that the floating mirror is as good a mirror, or as quiet an oscillator, as the future uses it describes would need.

## 2. What the paper establishes

- A levitator with a coated micromirror can be fabricated and trapped, with the mass claimed (A-01, A-04, B-01). The design with separated spheres and a small coated patch works as a levitated reflector.
- Lifetime falls with trap current, consistent with a field-dependent transition temperature (B-07, B-08).
- Radial motion is reduced enough by camera and then intensity feedback for axial interferometry to work, with fits to the camera data shown before and after (C-06).
- The trap frequencies agree with the quadrupole-trap model, with an axial enhancement of 1.35 for pressed spheres (C-01, C-02, E-03).
- The axial spectrum has a floor of order 100 pm/√Hz near 167 Hz, lower with the cryocooler off, and the frequency drifts down at about 42 mHz/s (D-01, D-05, C-08).
- Compared with the earlier single-sphere experiment, the device takes hundreds of times more optical power for a comparable lifetime and is read out about ten times better (B-13, E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The finesse cannot be checked from what is reported (A-05)

One room-temperature trace from an unreleased mirror is shown (Fig. 1e). Converting its width (about 0.33 GHz, read from the plot) into F ≥ 10^4 needs a cavity length of at most about 45 µm, and the length is never given [C-009 for the usual procedure]. Neither a finesse value with uncertainty nor any measurement of a released, loaded mirror is given. Reporting L, Δν and F, and measuring a released device, would settle it.

#### I-2: Axial control is claimed but not shown (C-07)

The discussion states control of all three translations. Fig. 3 shows the two radial ones; an axial feedback loop appears in the schematic (Fig. 2a) but no result uses it. The abstract's narrower statement, transverse feedback enabling axial readout, is supported. Axial spectra with the loop off and on would settle it.

#### I-3: Low dissipation and the quantum-optomechanics prospects run ahead of the measurements (E-02, E-04, E-05, E-09)

The only dissipation figure is Q ≥ 1500, without ringdown, linewidth or analysis. Removing clamps removes clamping loss, but other losses are not measured; 2.6×10^7 was reached with a bare sphere in a colder, isolated trap [C-007], which does not transfer. No cavity uses the levitated mirror and lifetimes are minutes at most, so "platform" and "practical suspension mechanism" hold for displacement sensing as a first demonstration, not yet for cavity optomechanics. The same authors' earlier estimate for a 6 µg levitator required finesse 10^5, Q = 2.6×10^7, 15 mK and excess noise below 0.8 fm/√Hz [C-001]; the present free-space floor is 16 pm/√Hz, and the gain of a finesse-10^4 cavity (about 6×10^3) would not close the gap even if all noise fell with it. A ringdown of the levitated mirror and a cooling budget would settle how close the device is.

#### I-4: Lifetimes under light are not longer than the sphere's at every power (E-01)

The discussion says the approach enables extended levitation timescales under laser illumination compared with [15]. The paper's Fig. 2(c) shows the sphere lasting up to about 2000 s at about 0.01 nW [C-001], while the levitator is shown lasting at most 96 s under light and 129 s in the dark at the same current (Fig. 2b); even the stated maximum of about 600 s is shorter. What the data show is tolerance of far higher power: 96 s at 42 nW against similar sphere lifetimes near 0.08 nW. p. 7 itself says the levitators have shorter levitation times; the discussion should say the same.

## 4. Minor and cosmetic points

- A-02: depth 4 µm over 20 µm diameter gives a curvature radius near 12.5 µm, not 120 µm (a 120 µm radius gives a depth of 0.42 µm).
- B-12: 3×10^11 photons/s at 637 nm is 94 nW, and Fig. 2(c) shows 24–34 s at 87–104 nW; "several nanowatts" is wrong.
- B-11: the inset of Fig. 2(c) has its lower x tick labelled 10^-2 nW; the point spacing and both data sets require 10^-3 nW [C-001].
- B-10: lifetime does not scale inversely with power; t·P falls from 4030 to 1220 nJ between 42 and 306 nW (the last three points are in the inset only).
- C-04, C-11: the quoted radial "amplitudes" equal the fitted amplitudes of Fig. 3 divided by √2; they are RMS values (before feedback the x amplitude is 67 µm). The 0.05 µm x value is an upper limit.
- C-05: the camera-cooling reduction is 4.7 in x and 3.4 in y.
- D-03: 10 pW detected gives a shot-noise limit of about 6 pm/√Hz by the formula of [C-001], not 2.5.
- D-02, D-04: the estimator and calibration behind 16 pm/√Hz and the attribution of excess noise are not shown.
- B-05, B-06: no aperture series is shown, and radiative heating predicts lifetime falling with aperture area, not rising linearly.
- B-02, B-03: the force ratio of 3 at 1 A and the 600 s maximum have no supporting data.
- B-04: the cited adhesion study [C-003] does not concern levitation lifetime.
- B-09: the cited lead measurement [C-004] is for pure Pb and departs from the parabola; the alloy is type II [C-007].
- B-13, E-08: the beam is also far from the superconducting spheres, and little light reaches silicon under the coating, so the roles of coating and silicon absorption are untested.
- C-03, A-06: tilt-mode observations and the finesse-versus-length behaviour are stated without data.
- C-09, E-06, E-07: heating as the cause of drift, a several-order sensitivity gain and "technical rather than fundamental" limits are plausible but not isolated.
- C-10: state how Q ≥ 1500 was obtained; a drift of 42 mHz/s alone smears a single spectrum by about 0.2 Hz.
- A-01: say how the method differs from the earlier superconductively levitated cavity mirror of milligram mass [C-002].
- Cosmetic: "to to", "andor", the introduction's "superconducting patches" for spheres, and "Fig. 1(d)" for the linewidth trace, which is Fig. 1(e).

## 6. References

The trap-model references [28], [33], [34] support their use. Ref. [15] supports the comparisons. Ref. [29] supports only a statistical spread in detachment, not in lifetime. Ref. [30] concerns pure lead and is not a source for the parabolic law for the alloy. Ref. [10] supports its use but is the closest prior work and is not distinguished. Apart from [15], sources were read only as abstracts, some with selected passages.

## 7. Methods

Sound: flux reset above 12 K between lifetime runs; sideband frequency calibration of the cavity trace; camera data with fits before and after feedback; a cryocooler on/off comparison. Gaps: interferometer calibration and lock correction; cavity length; device and run counts; aperture data; the Q analysis; no data deposit yet.

## 8. What would settle the open questions

1. Cavity length, linewidth and finesse, then the same on a released levitator (I-1).
2. Axial feedback spectra (I-2).
3. Ringdown of the levitated mirror, and a cooling budget (I-3).
4. A calibration tone and the lock correction for the displacement scale.
5. Lifetime against aperture area and power with repeats and a device table, and sphere and levitator compared at the same powers (I-4).
6. Corrections to Fig. 2(c)'s inset, the probe power, the RMS labels, the dimple geometry and the shot-noise value.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: levitation method for a 30 µg mirror | established |
| B-01: stable levitation | established |
| C-06: feedback enables axial readout | established |
| D-01: order of 100 pm/√Hz | established |
| E-01: longer life under light, better sensitivity than [15] | established in part |
| A-05: finesse above 10^4 | not established |
| C-07: control of three translations | established in part |
| E-02: minimal dissipation | established in part |
| E-04: platform for sensing and quantum optomechanics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | superconducting levitation of a 30 µg micromirror | 2 | Supported | none | High |
| A-02 | dimple geometry | 1 | Contradicted | Minor | High |
| A-03 | localized coating reduces stress deformation | 1 | Supported | none | Medium |
| A-04 | mass budget | 1 | Supported | none | High |
| A-05 | finesse above 10^4 | 2 | Cannot Evaluate | Major | Medium |
| A-06 | finesse loss at long spacing is geometric | 1 | Unsupported | Minor | High |
| B-01 | stable levitation | 2 | Supported | none | High |
| B-02 | lift-off at 1 A, three times gravity | 1 | Unsupported | Minor | Medium |
| B-03 | maximum levitation about 600 s | 1 | Unsupported | Minor | High |
| B-04 | device-to-device variation and [29] | 1 | Unsupported | Minor | Medium |
| B-05 | lifetime linear in pinhole area | 1 | Unsupported | Minor | High |
| B-06 | room-temperature radiation dominates | 2 | Unsupported | Minor | Medium |
| B-07 | lifetime falls with trap current | 1 | Supported | none | High |
| B-08 | field at the spheres and deformation | 1 | Supported | none | Medium |
| B-09 | Eq. (3) cited to [30] | 1 | Partially Supported | Minor | Medium |
| B-10 | lifetime inversely proportional to power | 1 | Contradicted | Minor | High |
| B-11 | inset shows the same data on logarithmic axes | 1 | Contradicted | Minor | High |
| B-12 | "several nanowatts" for tens of seconds | 1 | Contradicted | Minor | High |
| B-13 | resilience to light due to the coating | 2 | Partially Supported | Minor | Medium |
| C-01 | frequencies scale with gradient | 1 | Supported | none | Medium |
| C-02 | axial frequency raised 1.3–1.4 times | 1 | Supported | none | Medium |
| C-03 | tilt modes | 1 | Unsupported | Minor | High |
| C-04 | initial radial amplitudes | 1 | Contradicted | Minor | High |
| C-05 | factor-of-five reduction | 1 | Partially Supported | Minor | High |
| C-06 | feedback makes the signal usable | 2 | Supported | none | High |
| C-07 | control of all three translations | 2 | Partially Supported | Major | High |
| C-08 | frequency drift | 1 | Supported | none | High |
| C-09 | drift caused by heating and penetration | 2 | Partially Supported | Minor | Medium |
| C-10 | Q at least 1500 | 2 | Unsupported | Minor | Medium |
| C-11 | residual radial displacements | 1 | Partially Supported | Minor | High |
| D-01 | order of 100 pm/√Hz near 167 Hz | 2 | Supported | none | Medium |
| D-02 | 16 pm/√Hz at 1 kHz | 1 | Partially Supported | Minor | Medium |
| D-03 | shot-noise limit 2.5 pm/√Hz | 1 | Contradicted | Minor | High |
| D-04 | excess noise from the interferometer and laser frequency noise | 1 | Unsupported | Minor | High |
| D-05 | cryocooler off reduces low-frequency noise | 1 | Supported | none | High |
| E-01 | longer lifetime under light and better sensitivity than [15] | 2 | Partially Supported | Major | High |
| E-02 | minimal dissipation | 3 | Partially Supported | Major | High |
| E-03 | tunable frequencies | 1 | Supported | none | Medium |
| E-04 | platform for sensing and quantum optomechanics | 2 | Partially Supported | Major | Medium |
| E-05 | practical suspension for high-performance optical elements | 2 | Partially Supported | Major | Medium |
| E-06 | several orders of magnitude from a cavity | 2 | Partially Supported | Minor | Medium |
| E-07 | limits are technical, not fundamental | 2 | Partially Supported | Minor | Medium |
| E-08 | longer wavelength reduces silicon absorption | 1 | Partially Supported | Minor | Medium |
| E-09 | clear path to ground-state cooling | 3 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. J. Hansen et al., Optical interferometric readout of a magnetically levitated superconducting microsphere, Phys. Rev. Applied 25, 044080 (2026), read as arXiv:2508.11731v1 | full_text | confirmed |
| C-002 | X. Jiang, J. Rudge, M. Hosseini, Superconducting levitation of a mg-scale cavity mirror, Appl. Phys. Lett. 116, 244103 (2020) | abstract | confirmed |
| C-003 | F. Resare, S. I. Soke, W. Wieczorek, Modification of adhesion between microparticles and engineered silicon surfaces, J. Appl. Phys. 138, 225304 (2025) | abstract | confirmed |
| C-004 | G. Chanin, J. P. Torre, Critical-field curve of superconducting lead, Phys. Rev. B 5, 4357 (1972) | abstract | confirmed |
| C-005 | J. Hofer, A numerical approach to levitated superconductors and its application to a superconducting cylinder in a quadrupole field, Phys. Scr. 99, 095526 (2024) | abstract | confirmed |
| C-006 | N. Bort-Soldevila et al., Modeling magnetically levitated superconducting ellipsoids, cylinders, and cuboids for quantum magnetomechanics, Phys. Rev. Research 6, 043046 (2024) | abstract | confirmed |
| C-007 | J. Hofer et al., High-Q magnetic levitation and control of superconducting microspheres at millikelvin temperatures, Phys. Rev. Lett. 131, 043603 (2023) | abstract | confirmed |
| C-008 | J. Hofer, M. Aspelmeyer, Analytic solutions to the Maxwell-London equations and levitation force for a superconducting sphere in a quadrupole field, Phys. Scr. 94, 125508 (2019) | abstract | confirmed |
| C-009 | G. Wachter et al., Silicon microcavity arrays with open access and a finesse of half a million, Light Sci. Appl. 8, 37 (2019) | abstract | confirmed |

## Appendix C: Limits of this review

- The data are not yet deposited; all values from figures were read from the PDF (several from its vector coordinates).
- References were read as arXiv versions where listed; [10] and [30] only as abstracts; background references and [36], [37] were not opened.
- The finesse trace's linewidth is an estimate from the plotted figure.
- No claim was checked against supplementary material, as none exists.
