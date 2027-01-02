# Review of "Spin-polarized electron transport for the altermagnet CrSb"

| | |
|---|---|
| Paper | arXiv:2607.07334, v1 (journal reference on the listing: Physica B 742, 419369 (2026), not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a CrSb flake on Ni leads shows a hysteretic first-harmonic "anomalous Hall" voltage and a second-harmonic "nonlinear Hall" voltage, both much weaker or absent with Au leads, and reads them as evidence for altermagnetic bulk spin splitting, spin-polarized surface states and a Berry curvature dipole created by spin injection. The measured contrast between Ni- and Au-lead devices and the waisted shape of the field loops are shown. The two interpretations are not established. The most important reasons: a change of Hall-slope sign between two lead configurations is what reciprocity or a polarity convention can produce without any CrSb-specific physics, and the second-harmonic signal is not V ∝ I² in the first device and varies by only about 1.4% with field in the sweep shown. Separately, the four Hall traces of Fig. 2 also appear in an earlier preprint that gives 20° rather than 90° for the rotation and 1.2 K rather than 30 mK for the temperature.

**In plain language.** The experiment sends small currents through a crystal sitting on magnetic (nickel) or non-magnetic (gold) electrodes and measures a sideways voltage. With nickel the voltages are larger. The paper's explanation in terms of unusual quantum states in the crystal is one possibility, but simpler causes connected with the electrodes and wiring have not been ruled out.

## 2. What the paper establishes

- A Ni-lead device gives a field-odd, hysteretic transverse voltage of about ±10 nV at 2 µA that the Au-lead trace shown does not (B-04); the amplitude is about ten times the ordinary Hall voltage estimated for bulk CrSb, so it is not explained by uniform-bulk ordinary Hall effect (estimate in B-01).
- The loops are waisted: branch separation is smaller at zero field than near ±0.15 T (B-02). This is hard to produce by instrumental lag alone.
- Ni-lead devices give a transverse second-harmonic voltage, an order of magnitude or more above the Au reference (D-05), with a sweep-direction dependence near zero field (D-08); in the first device it is linear in I², plus an offset, at high current (D-02), and in the second device it is close to quadratic (D-03).
- The Au-lead reference, the longitudinal second-harmonic trace and the field sweeps are useful controls, and both sweep directions are shown unsmoothed.
- Dissipation at the Hall-measurement current is negligible (A-05), and the inversion requirement for the Berry curvature dipole is stated correctly (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The sign inversion does not support a bulk-altermagnetic plus surface-state origin (C-07)

For a consistently rotated measurement, the Hall (antisymmetric) part of the in-plane resistivity does not change, whatever the band structure. If instead current and voltage pairs are exchanged, Onsager-Casimir reciprocity requires the slope to reverse [C-001]. A reversal by itself is therefore not evidence for k-dependent spin splitting. A symmetric transverse term odd in B could depend on direction if the magnetic order does not reverse with the field (this review's note); the paper neither argues nor isolates one. The paper gives neither the lead assignment of the second configuration nor the flake orientation. The voltage probes flank a current lead (Fig. 1b), and no measurement isolates surface transport. The cited support for the bulk part is a preprint whose Hall traces are these same ones; its magnetometry is separate [C-007]. Resolution: reciprocity-checked data with a pin table on an oriented flake.

#### I-2: The Berry curvature dipole is not demonstrated (E-02)

No dipole is measured or calculated. The second-harmonic voltage in Fig. 4b is about 4.76 µV with about 1.4% field dependence, mostly even in B with an odd part of about 0.2%; it does not change sign when the Ni magnetization component along the field does. The paper's own method reference uses odd field parity to separate the effect from thermoelectric voltage [C-006]. A spin polarization is even under spatial inversion, so injecting spins into centrosymmetric CrSb does not by itself create the dipole (symmetry argument of this review; the inversion requirement is from [C-004]). Current reversal, lead exchange and phase tests are not reported [C-005]. Resolution: those tests, a signal that tracks injector magnetization, and a size estimate.

### 3.2 Major

#### I-3: Conditions and geometry of the Hall data are inconsistently or incompletely documented (B-05, B-06, B-07)

The paper says the second configuration has the current line rotated by 90° and that the data were taken at 30 mK. The four traces of Fig. 2a,b are the same curves, noise included, as the four traces of Fig. 2(c) of arXiv:2512.11344v1 (December 2025), which gives them as two Hall-bar configurations rotated by 20°, measured at 1.2 K [C-007]. The detrended noise correlates at r = 0.99 trace by trace and the scale is the stated 2 µA. That preprint gives no current or lead metal. Which description is right cannot be decided from the two documents. The statement that the slope cannot depend on current direction holds for the Hall part and a consistently handed rotation.

![Overlay of the Hall traces](figures/fig2_overlay.png)

*Each black trace is from Fig. 2a,b of this paper (divided by 2 µA); the orange trace on it is from Fig. 2(c) of Orlova et al., arXiv:2512.11344v1. Redrawn by this review from the vector paths of both PDFs, with axes calibrated from the tick labels and no other shift or scaling.*

#### I-4: An anomalous Hall effect from spin injection is not isolated (B-01, C-03, C-04, C-05)

A hysteretic field-odd voltage is shown, but Ni and Au devices differ in more than spin polarization, the voltage probes are separated from a current lead by only 5 µm gaps, so the argument from "macroscopic" separation does not exclude contact-region effects, and no measurement identifies surface-state transport. Resolution: Ni and Au leads on one flake, probes far from the current leads, and the signal against measured Ni magnetization.

#### I-5: The second-harmonic signal is not shown to be a nonlinear Hall effect (A-04, D-01, D-02, D-06)

Fig. 3 follows about I^1.24 overall (a pure I² law through the top point would give one third of the plotted value at 0.1 mA); at high current it is linear in I², as its inset shows, but with a positive offset. The symmetric probe layout limits but does not exclude thermoelectric voltages, and rectification at pressed contacts is not tested. The Au signal is smaller but not zero, so "only observable for spin-polarized carriers" overstates the comparison.

#### I-6: The bulk-boundary route to a dipole is asserted (E-03)

No calculation links a surface population imbalance to a Berry curvature dipole.

## 4. Minor and cosmetic points

- Stoichiometry is not determined by the powder pattern (A-01); contact quality and frequency independence are asserted (A-02, A-03).
- Bow-tie loops are ascribed by the cited works to skyrmionic textures, not generally to surface textures (B-03).
- The geometrical explanation of the amplitude difference and the resistivity conversion rest on a geometry that is not a Hall bar (B-08, B-09).
- Bulk AHE in CrSb is forbidden by magnetic symmetry even with spin-orbit coupling, which is weak but not negligible (C-01, C-02).
- The Ni-remagnetization origin of the loop width is untested (C-06).
- Bath-temperature dependence does not exclude heating (D-04); the xx ratio and Au field sweep support less than stated (D-07, D-09); the device-to-device difference is unexplained (D-10).
- The argument from Ref. 59 about xx contacts and the link of the 2ω loops to spin injection are asserted (E-04, E-05).
- Ref. 48 is listed as 2025; its DOI record says 2026.

## 5. Concerns raised at intake

None: standard review; the intake question was not asked because the run was automated.

## 6. References

Refs. 20, 27, 43, 44, 55, 56, 57, 58 and 59 were read as arXiv preprints; each supports the paper's use only in part (`04_references/`). Ref. 27 supports the probe layout and also supplies a field-parity test that Fig. 4b meets only in a small part. Ref. 58's Hall traces are those of this paper's Fig. 2. Other references were checked for their records only or not at all.

## 7. Methods

Sound: phase identification by XRD, a common lead pattern for two metals, both sweep directions shown, Au and xx controls. Gaps: no lead pin table or reciprocity check, probes beside a current lead, no reversal/exchange/phase tests for 2ω, no flake orientation, contact data, Ni magnetometry, device count, uncertainties or data statement (`05_methods.md`).

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) a pin table and reciprocal-pair measurements (R12,34 and R34,12) for both Hall configurations; (2) current reversal, voltage-lead exchange, phase and B-parity for 2ω, with a log-log current fit.

Further: correction or explanation of the 90°/20° and 30 mK/1.2 K descriptions; Ni and Au leads on one oriented flake; probes far from current leads; Ni pattern magnetometry or AMR; thickness or nonlocal test for surface transport; device table.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: anomalous Hall effect with Ni leads | established in part |
| B-02: bow-tie hysteresis loop | established |
| B-04: no first-harmonic signal with Au leads | established |
| B-05: opposite slopes in two configurations | established in part |
| C-07: joint bulk and surface-state origin | not established |
| D-01: second-harmonic nonlinear Hall effect | established in part |
| D-06: only spin-polarized carriers | established in part |
| D-08: hysteresis of the second harmonic | established |
| E-02: Berry curvature dipole under spin injection | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase and composition from XRD | 1 | Partially Supported | Minor | High |
| A-02 | Contact quality and stability | 1 | Unsupported | Minor | High |
| A-03 | Frequency independence | 1 | Unsupported | Minor | High |
| A-04 | Geometry excludes thermoelectric signals | 2 | Partially Supported | Major | High |
| A-05 | No heating at 2 µA | 1 | Supported | none | Medium |
| B-01 | Anomalous Hall effect with Ni leads | 3 | Partially Supported | Major | Medium |
| B-02 | Bow-tie shaped loop | 2 | Supported | none | Medium |
| B-03 | Bow-tie loops usually mean surface textures | 1 | Partially Supported | Minor | High |
| B-04 | No first-harmonic signal with Au leads | 2 | Supported | none | Medium |
| B-05 | Opposite slopes in two configurations | 3 | Partially Supported | Major | High |
| B-06 | The second configuration is a 90° rotation | 1 | Contradicted | Major | Medium |
| B-07 | Hall slope cannot depend on current direction | 1 | Partially Supported | Major | High |
| B-08 | Amplitude difference is geometrical | 1 | Unsupported | Minor | High |
| B-09 | Hall resistivity of 0.5 µΩ·cm | 1 | Partially Supported | Minor | Medium |
| C-01 | Why no AHE is expected in CrSb | 1 | Partially Supported | Minor | High |
| C-02 | Spin-orbit coupling negligible | 1 | Partially Supported | Minor | Medium |
| C-03 | Contact-region effects are excluded | 2 | Unsupported | Major | High |
| C-04 | AHE is caused by spin injection from Ni | 3 | Unsupported | Major | High |
| C-05 | Charge imbalance in surface states | 3 | Unsupported | Major | High |
| C-06 | Loop width set by Ni remagnetization | 2 | Unsupported | Minor | Medium |
| C-07 | Joint bulk-altermagnetic and surface-state origin | 3 | Unsupported | Critical | High |
| D-01 | Second-harmonic nonlinear Hall effect with Ni | 2 | Partially Supported | Major | High |
| D-02 | Quadratic current dependence, first device | 2 | Partially Supported | Major | High |
| D-03 | Similar dependence in a second device | 2 | Supported | none | Medium |
| D-04 | Temperature dependence excludes heating | 1 | Unsupported | Minor | High |
| D-05 | Au reference is an order smaller | 2 | Supported | none | High |
| D-06 | Effects need spin-polarized carriers | 3 | Partially Supported | Major | High |
| D-07 | Small longitudinal 2ω confirms geometry | 1 | Partially Supported | Minor | High |
| D-08 | Hysteresis of the second harmonic in field | 2 | Supported | none | Medium |
| D-09 | No field dependence with Au | 1 | Partially Supported | Minor | High |
| D-10 | Device-to-device difference explained | 2 | Unsupported | Minor | High |
| E-01 | NLHE forbidden with inversion symmetry | 1 | Supported | none | High |
| E-02 | NLHE confirms a Berry curvature dipole | 3 | Unsupported | Critical | High |
| E-03 | Dipole through bulk-boundary correspondence | 3 | Unsupported | Major | High |
| E-04 | Spin orientation by current would appear in xx | 2 | Unsupported | Minor | Medium |
| E-05 | 2ω hysteresis set by spin injection | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Moya, Voyemant, Chatterjee, Lee, Skorupskii, Pollak, Schoop, Measuring the Hall Effect in Hysteretic Materials, arXiv:2512.19427 (2025) | full_text | confirmed |
| C-002 | Urata, Hattori, Ikuta, High mobility charge transport in a multicarrier altermagnet CrSb, arXiv:2403.19233 (2024) | full_text | confirmed |
| C-003 | Zhou, Cheng, Hu, Liu, Pan, Song, Crystal design of altermagnetism, arXiv:2403.07396 (2024) | full_text | confirmed |
| C-004 | Sodemann, Fu, Quantum Nonlinear Hall Effect Induced by Berry Curvature Dipole in Time-Reversal Invariant Materials, Phys. Rev. Lett. 115, 216806 (2015) | full_text | confirmed |
| C-005 | Ma et al., Observation of the nonlinear Hall effect under time-reversal-symmetric conditions, Nature 565, 337 (2019) | full_text | confirmed |
| C-006 | Shvetsov, Esin, Timonina, Kolesnikov, Deviatov, Nonlinear Hall effect in three-dimensional Weyl and Dirac semimetals, JETP Letters 109, 715 (2019) | full_text | confirmed |
| C-007 | Orlova, Avakyants, Esin, Timonina, Kolesnikov, Deviatov, Altermagnetic bulk and topological surface magnetizations for CrSb single crystals, arXiv:2512.11344 (2025) | full_text | confirmed |
| C-008 | Yu, Shahid, Liu, Shao, Chen, Sun, Néel vector-dependent anomalous transport in altermagnetic metal CrSb, npj Quantum Materials 10, 47 (2025) | full_text | confirmed |
| C-009 | Li et al., Topological Weyl altermagnetism in CrSb, Communications Physics 8, 311 (2025) | full_text | confirmed |
| C-010 | Lu et al., Signature of Topological Surface Bands in Altermagnetic Weyl Semimetal CrSb, Nano Letters 25, 7343 (2025) | full_text | confirmed |
| C-011 | Golub, Šmejkal, Spin orientation by electric current in altermagnets, arXiv:2503.12203 (2025) | full_text | confirmed |
| C-012 | Tejo et al., Stabilization of Magnetic Skyrmions on Arrays of Self-Assembled Hexagonal Nanodomes for Magnetic Recording Applications, ACS Appl. Mater. Interfaces 12, 53454 (2020) | full_text | confirmed |
| C-013 | Avakyants, Orlova, Timonina, Kolesnikov, Deviatov, Evidence for surface spin structures from first order reversal curves in Co3Sn2S2 and Fe3GeTe2 magnetic topological semimetals, J. Magn. Magn. Mater. 573, 170668 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- The published Physica B version was not opened; it may differ from v1.
- No raw data, supplementary material or lead assignment was available. Plot values are digitized from the figures.
- Cited sources were read as arXiv preprints; Refs. 1–19, 21–26 (other than 25), 28–42, 45–54 and 60–61 were not read. Statements of the paper resting on them are unverified.
- The ordinary-Hall estimate uses slopes read from another group's bulk crystals at 10 K and assumes a uniform 1 µm Hall bar.
- The Ni saturation field (about 0.6 T) is recalled, not checked.
- The comparison of traces shows the curves are the same; it cannot show which description of them is correct.
- The note on a symmetric, field-odd transverse term is this review's own symmetry argument and was not checked against a source.
