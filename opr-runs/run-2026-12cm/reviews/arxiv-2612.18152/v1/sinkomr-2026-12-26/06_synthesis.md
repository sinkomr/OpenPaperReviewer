# Review of "Magnonic Electron Micro-Optics for Ultrafast Transmission Electron Microscopy"

| | |
|---|---|
| Paper | arXiv:2612.18152v1 |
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

The paper builds lithographic permalloy-on-copper electron deflectors, reports deflection of about 300 urad at 80 keV at low frequency and 230 urad near 3 GHz, and uses one deflector to image vortex-core gyration at 50 MHz with windows of about 6 ns. Those measurements largely stand. No finding is Critical: every headline claim stands at least in a narrower form, and the statements contradicted by the figures are specifications and a derived speed that the headline results do not depend on. The main reason for caution is that the "magnonic" explanation of the GHz deflection is not tested against the ordinary alternative, resonances of the unmeasured RF drive line. Three statements also disagree with the paper's own figures: the pole pieces are several hundred um, not 10-100 um; the hysteresis loop is not "hysteresis-free"; and the orbit in Fig. 5 implies about 60 m/s, not 38 m/s.

**In plain language.** The authors made a small magnet that wiggles the electron beam of a microscope quickly enough to take stroboscopic pictures. The pictures of a moving magnetic vortex work. Much faster operation is promised but has not been shown, and the reason the device still works at very high frequencies has not been pinned down.

## 2. What the paper establishes

- Fabrication of planar dipole deflectors by standard lithography (A-01).
- Low-frequency deflection of about 300 urad peak-to-peak at 80 keV and nominal 125 mA (B-04), with soft magnetic reversal (B-02) and stripe domains (B-01).
- A non-monotonic GHz response with 230-236 urad at 2.75 and 3.25 GHz in one device (C-01, C-02).
- Extra low-field FMR branches in the pole pieces, reasonably assigned to stripe domains, across three heights (C-04, C-05). FMR is a suitable tool here and the height series is informative.
- A working stroboscopic experiment: the vortex arc advances with set phase, clockwise, as simulated (D-09, D-04), with about 6 ns windows (D-03). Experiment and simulation both peak at 52 MHz (D-01), and the much larger measured orbit is reported openly (D-02).
- The speed, whatever its exact value, is far below the reversal threshold (D-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnon origin of the GHz deflection is not isolated from the drive circuit (A-04, C-06, C-07, C-09)

The deflection sweep was taken at a nominal generator current. No S-parameters or delivered current are reported (A-04). The chip is wire bonded and fed through coax; by the reviewer's estimate, 1 mm of bond wire (about 1 nH) is already 19 ohm at 3 GHz against a 50 ohm load, so peaks and dips of the current with frequency are expected unless shown otherwise. A comparable RF-biased TEM study added an attenuator to suppress standing waves [C-002]. The dashed "band limit" curve in Fig. 2(b) has no stated origin. The FMR comparison is visual: no frequencies are listed, the zero-field map shows broad weight rather than lines at 2.75 or 3.25 GHz, and it was taken on a different sample (C-06). The pole pieces do have stripe-domain resonances in this band, so magnetic resonance is a plausible contributor, but "responsible" and "identified" are stronger than the data (C-07). Tunability by material was not tried, and no deflection peak was shown to move with height (C-09). Would resolve it: deflection per measured ampere, with a saturating static field on and off, or a chip without pole pieces.

#### I-2: The vortex speed does not follow from the orbit shown (D-06)

For a circular orbit the mean speed is v = pi d f. With the 1 um bar of Fig. 5(a), the marker loop in Fig. 5(b) is about 340 x 430 nm, so d is about 385 nm and v = 3.14 x 385e-9 m x 50e6 /s = 60 m/s. Supplementary Video 1 gives about 53 m/s after correcting for the arc's finite length. The stated average of 38 m/s corresponds to d = 242 nm, close to the Fig. 3 value at 50 MHz. The colour scale of Fig. 5 (and the 46 m/s maximum) carries the same normalization. The reviewer's readings have about +/-10% uncertainty, smaller than the discrepancy. 38 m/s matches the diameter Fig. 3 gives at 50 MHz (248 nm), which may be what was used, but Sec. IV says the radius came from this dataset. A wrong scale bar would also explain it. Would resolve it: the radius used, the calibration, and tracked positions.

#### I-3: Sub-nanosecond and picosecond performance is projected, not shown (C-10, E-03, E-04)

The imaging used 50 MHz and about 6 ns windows, without the GHz resonances and without a chopping aperture, as the paper states. The abstract's "sub-nanosecond" and the conclusion's "picosecond range" rest on Appendix S2. GHz data are steady-state, time-averaged sinusoids; no switching transient is measured. A slit estimate, t = asin(w/D)/(pi f), gives about 70 ps for a 5 um aperture at 104 urad and 3 GHz, and about 3 ps for a 250 nm aperture, before spot size, current and jitter, which the paper does not analyse. Would resolve it: a measured pulse from the proposed three-condenser setup.

#### I-4: "Hysteresis-free" is contradicted by the loop shown (B-03)

Fig. 2(a) has an open loop: at zero field M is about +0.5 and -0.45 of saturation on the two branches, separated from about -5 to +4.5 mT, and strongly curved. Appendix S1 shows near-harmonic beam motion at 1 MHz, which speaks for near-linearity at that drive but cannot show hysteresis without a current reference. The claim survives only as "magnetically soft, near-linear at 1 MHz". No deflection-versus-current curve is given. Would resolve it: beam position against drive current over one cycle.

#### I-5: The devices shown are not 10-100 um (A-02)

On the 300 um bar of Fig. 2(a) the yoked pole piece is about 0.8 mm across with a central bar about 0.2 mm wide; on the 250 um bar of Fig. 1(b) each pole piece is about 200 x 140 um. Fig. 2's caption ties the deflection and FMR data to the yoked geometry. The devices are still small compared with conventional coils, but size-based reasoning (inductance, speed) should use the real dimensions. Would resolve it: a dimension table per device and data set.

#### I-6: The orbit deformation is not tied to a defect (D-05)

The orbit is visibly non-circular, but no grain or defect is imaged, the whole loop is elongated, and current-plus-Oersted drive gives elliptical orbits in general [C-002]. Earlier work showing orbits that avoid large grains used correlated grain maps [C-003]. Would resolve it: a structural image of the site and a drive-phase or amplitude series.

## 4. Minor and cosmetic points

- A-03: only dipoles are shown; other multipoles are expected, not demonstrated.
- A-05: "several hundred mA" at GHz is not documented; only a nominal 125 mA.
- B-05: the response below 1 GHz varies by about 20%; "roughly flat" rather than constant.
- C-03, C-08: ellipticity also appears at the 1 GHz minimum and at 1 MHz, so it is not tied to precession.
- D-07: agreement with other studies is asserted without numbers.
- D-10: no convergence test for one 33 nm cell through the thickness.
- D-04 (note): the parenthesis "anti-parallel ... to the electron beam" depends on an unstated z convention and image handedness; please check.
- E-01: the cited paper gives 100 MHz for the whole assembly and does not attribute it to pole-piece inductance [C-001].
- E-02: cavity and stripline choppers reach about 0.7-10 ps [C-004, C-005, C-006].
- E-05: at 3.0 GHz Fig. 2(b) shows 161 urad, not 220; 220 urad at 80 keV is about 104 urad at 300 keV (momentum ratio 0.471), not 130; 65 ps does not follow exactly from either; 250 nm would scale to about 3 ps, not 2 ps.
- Methods: experimental defocus -13.73 mm and simulated 2 um differ in size and sign, unexplained.
- Cosmetic: the reversal boundary is 13.5 mT in the text and about 12.5 mT in Fig. 2(a); Fig. 4 labels 22.5 ns for a 20 ns period.

## 6. References

Sources that support their use: [23], [31], [32], [33], [34], [38]. In part: [9] (no speed to compare), [11] and [15] (their 10 ps and 1 ps are limited only against laser sources), [18] (100 MHz yes, the stated cause no), [30] (same order of magnitude), [36] (83 nm per urad is derived from its numbers). Not readable: [22], record only; no verdict rests on it.

## 7. Methods

The optical readout of deflection and the FMR height series are sound and useful. Gaps: the RF drive is uncharacterized; pulse width is not measured; velocity analysis uses single-pixel brightness without uncertainties; simulation omits the Oersted field (stated) and shows no convergence test. Data and code are promised on publication.

## 8. What would settle the open questions

1. Deflection per measured strip current versus frequency, with saturating field on/off or a no-pole-piece control. (Smallest set for I-1.)
2. Orbit radius, image calibration and tracked positions for Fig. 5. (I-2.)
3. A measured pulse duration with a chopping aperture at GHz drive. (I-3.)
4. Beam position versus current over one low-frequency cycle. (I-4.)
5. Dimensions of each device. (I-5.)
6. Structural image of the deformation site. (I-6.)

None of these addresses a Critical finding; there is none.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: deflection angle | established |
| C-02: GHz deflection comparable to low frequency | established |
| C-06: FMR and ED frequencies match | established in part |
| C-07: FMR causes the enhancement | established in part |
| C-09: tunability | established in part |
| C-10: sub-ns switching | established in part |
| D-03: 6 ns time window | established |
| D-05: defect deforms orbit | established in part |
| D-09: time-resolved demonstration | established |
| E-03: abstract: sub-ns time resolution | established in part |
| E-04: picosecond outlook | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | wafer-scale fabrication | 1 | Supported | none | High |
| A-02 | pole-piece size | 2 | Contradicted | Major | High |
| A-03 | other multipoles | 1 | Partially Supported | Minor | Medium |
| A-04 | RF matching | 2 | Unsupported | Major | Medium |
| A-05 | drive current | 1 | Unsupported | Minor | Medium |
| B-01 | stripe domains | 1 | Supported | none | Medium |
| B-02 | three reversal regions | 1 | Supported | none | High |
| B-03 | hysteresis-free | 2 | Contradicted | Major | Medium |
| B-04 | deflection angle | 2 | Supported | none | High |
| B-05 | flat response below 1 GHz | 1 | Partially Supported | Minor | High |
| C-01 | GHz structure | 2 | Supported | none | Medium |
| C-02 | GHz deflection comparable to low frequency | 2 | Supported | none | Medium |
| C-03 | perpendicular deflection | 1 | Partially Supported | Minor | Medium |
| C-04 | low-field FMR branches | 2 | Supported | none | High |
| C-05 | stripe origin | 2 | Supported | none | Medium |
| C-06 | FMR and ED frequencies match | 2 | Partially Supported | Major | Medium |
| C-07 | FMR causes the enhancement | 3 | Partially Supported | Major | Medium |
| C-08 | precession causes perpendicular deflection | 2 | Unsupported | Minor | Medium |
| C-09 | tunability | 2 | Partially Supported | Major | Medium |
| C-10 | sub-ns switching | 2 | Partially Supported | Major | Medium |
| D-01 | resonance frequency agreement | 1 | Supported | none | High |
| D-02 | larger measured orbit | 1 | Supported | none | High |
| D-03 | 6 ns time window | 2 | Supported | none | Medium |
| D-04 | polarity | 1 | Supported | none | Medium |
| D-05 | defect deforms orbit | 2 | Partially Supported | Major | Medium |
| D-06 | vortex speed | 2 | Contradicted | Major | Medium |
| D-07 | agreement with other studies | 1 | Unsupported | Minor | Medium |
| D-08 | below critical velocity | 1 | Supported | none | High |
| D-09 | time-resolved demonstration | 2 | Supported | none | High |
| D-10 | uniform along thickness | 1 | Unsupported | Minor | Medium |
| E-01 | prior magnetic optics limit | 1 | Partially Supported | Minor | Medium |
| E-02 | striplines and cavities limited | 1 | Partially Supported | Minor | High |
| E-03 | abstract: sub-ns time resolution | 2 | Partially Supported | Major | High |
| E-04 | picosecond outlook | 2 | Partially Supported | Major | Medium |
| E-05 | 65 ps estimate | 2 | Contradicted | Minor | High |
| E-06 | quadrupole route | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Huber et al. (doi:10.1038/s41467-022-30703-y) | full_text | confirmed |
| C-002 | Möller et al. (doi:10.1038/s42005-020-0301-y) | full_text | confirmed |
| C-003 | Möller et al. (doi:10.1103/PhysRevResearch.4.013027) | full_text | confirmed |
| C-004 | Verhoeven et al. (doi:10.1016/j.ultramic.2018.03.012) | full_text | confirmed |
| C-005 | Reisbick et al. (doi:10.1016/j.ultramic.2023.113733) | full_text | confirmed |
| C-006 | Bongiovanni et al. (doi:10.1063/4.0000782) | full_text | confirmed |
| C-007 | Pohl et al. (doi:10.1038/s41598-017-01077-9) | full_text | confirmed |
| C-008 | Lee et al. (doi:10.1103/PhysRevLett.101.267206) | full_text | confirmed |
| C-009 | Vansteenkiste et al. (doi:10.1038/nphys1231) | full_text | confirmed |
| C-010 | Bolte et al. (doi:10.1103/PhysRevLett.100.176601) | full_text | confirmed |
| C-011 | Berganza et al. (doi:10.1038/s41598-022-07407-w) | full_text | confirmed |
| C-012 | Schoen et al. (doi:10.1103/PhysRevB.95.134411) | full_text | confirmed |
| C-013 | Wang et al. (doi:10.1103/n256-fyx1) | metadata | unverified |
| C-014 | Hubert and Schäfer, Magnetic domains (book, 1998) | none | unverified |

## Appendix C: Limits of this review

- [22] was not read (publisher refused; no open copy found), so the similarity of stripe-domain modes to its films is unchecked.
- Several sources were read as preprints or submitted versions, noted in the citations table.
- [10], [16], [21] and background references were not read. The stripe-domain background for B-01 from [21] (C-014) is unchecked.
- Raw data and code are not yet deposited.
- Dimensions, speeds and spectral positions read from figures carry reading uncertainties of about 5-10%.
- Circuit, slit and momentum estimates are the reviewer's, not measurements.
