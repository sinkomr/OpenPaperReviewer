# Review of "Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn3Ga films"

| | |
|---|---|
| Paper | arXiv:2612.13087v1 (submitted 8 Dec 2026), L. Wang, L. Song, A. Zhang, J. Luo, R. Chen, Y.-C. Lau, X. Wang |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-15; only v1 exists; no correction, expression of concern or withdrawal shown) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified copy: technique and claim checklist cards removed for a controlled comparison; only the seven core cards were used) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports terahertz (THz) emission from a single 30 nm film of Mn-rich Mn3Ga (x = 0.14) with the kagome planes standing normal to the surface, excited by 800 nm femtosecond pulses at 10-300 K in fields up to 7 T. It concludes that a bulk anomalous Nernst current driven by the in-plane cluster octupole produces the emission, that the zero-field remanent emission and its angular dependence read out the octupole and not a net magnetization, and that the emission persists to 300 K. The observations hold: the pulse is odd in field, independent of pump polarization, of unchanged polarity when the sample is turned round, hysteretic for an in-plane field (coercive field about 0.4 T, zero-field emission about one third of that at 7 T), linear for a field along c, and follows the crystal when the sample is rotated; the numbers quoted (24% and 16% retention at 300 K, the kink near 190 K) reproduce from the figures. The interpretation does not follow from them. No headline claim fails outright, but five of the seven are only established in a narrower form. The main reason is that everything rests on one measurement (THz emission, one film, one fluence, one thickness) and the tests offered (field reversal, sample flipping, pump polarization, azimuth rotation) are the ones that, by the paper's own sources, cannot separate the anomalous Nernst octupole current from magnetic-dipole emission, an ordinary Nernst current, a crystal-locked thermoelectric background or an exchange-locked net moment. The magnetic state of the film at 10 K is assumed from work on other compositions and is not measured.

**In plain language.** The authors shine a short laser pulse on a thin magnetic film and detect a burst of THz radiation whose size and sign depend on the applied magnetic field and on how the film is turned. That much is well shown. They then say the radiation comes from a particular quantum-mechanical property of the antiferromagnet, its magnetic octupole. The tests they use would give the same result if the radiation came from the small leftover magnetization of the film or from an ordinary heating effect, and they did not measure the film's own magnetization or run the test their own cited literature calls decisive. So the effect is real and interesting, but its origin is not yet pinned down.

## 2. What the paper establishes

Verdict counts over the 56 claims: 33 Supported, 17 Partially Supported, 6 Unsupported, none Contradicted, none Cannot Evaluate. No finding is Critical. Appendix A lists every verdict.

- **A THz pulse that is magnetic in origin and odd in field is generated in the film (B-01, B-04, B-06, B-07, B-09, C-01).** The pulse is present at 7 T and 0 T, much larger than the bare-substrate background at 7 T (about one fifth of the 7 T signal, B-03), reverses sign with the field at every delay (Fig. 2a), does not change with pump polarization (Fig. 1e), and keeps its polarity and has nearly the same amplitude when pumped from the film side or the substrate side (Fig. 1f). The statement about thin-film heat flow that the paper uses for the flip argument matches its source (B-09, C-003). Polarization insensitivity does exclude the polarization-dependent mechanisms named (optical rectification, photogalvanic and photon-drag currents) for the field-odd signal (B-05, B-08).
- **Hysteresis and remanence (C-02, headline, established).** Digitised from Fig. 2c, the zero crossings are at about -0.4 T and +0.4 T and the zero-field emission is 33-40% of the 7 T value (Fig. 1c gives 0.33), in line with "about 34%". The denominator is the 7 T value, not a saturation value.
- **Hard-axis behaviour as an observation (C-05) and the crystal-locked field-even component (C-08, C-09).** For a field along c the response is linear with no hysteresis and has a delayed opposite-sign peak; the field-even part is flat in field, about 0.1 in one orientation and about 1.8 in the other, and obeys a mirror-symmetry argument that matches the symmetry conditions given in the literature (C-009).
- **Angular dependence as observation (D-01, D-03, D-05, D-07).** At 0 T both transverse components are single-harmonic with a 360 degree period (fitted amplitudes 1.65 and 1.31, phase difference 103 degrees, loosely "about 90 degrees"); at 7 T both repeat after 180 degrees, with V-shaped minima of Ey near 90 and 270 degrees and a steep step of Ex there.
- **Persistence and temperature series (E-01, E-02 headline, E-03, E-04, E-07).** Digitised Fig. 4b gives retained fractions of 24.1% (easy plane) and 16.5% (hard axis) from 10 K to 300 K, factors of 4.2 and 6.1, a pulse that is still resolved at 300 K and 7 T, and a break in the easy-plane series at 190 K. The factors are smaller than the order-of-magnitude attenuation the authors' own preprint (C-005) finds for heavy metals.
- **Sample and set-up (A-01, A-02, A-03, A-05, A-08, A-09, A-10, B-02, B-10, B-12, D-04, F-01).** The labelled X-ray reflections agree with positions recomputed for the D0(19) structure and the (02-20) texture implies kagome planes normal to the surface. The set-up is conventional and matches the authors' earlier preprint. Eq. (1) is the standard symmetry form of a Berry-curvature Nernst current. The ordering temperature of about 470 K lies inside the 430-480 K range of the opened sources, although the source cited for it ([27]) gives no ordering temperature. No earlier report of anomalous-Nernst THz emission from a standalone noncollinear antiferromagnet was found in a limited search (low confidence).

Practice that was sound: the odd/even decomposition is defined by pairing opposite field sweeps; the bare-substrate control, the pump-polarization series and the film-side and substrate-side comparison were done and are shown; waveforms are shown at 0 T and 7 T and at every temperature; the figures can be read quantitatively, so the numbers could be recomputed.

## 3. Main problems

### 3.1 Critical

None. No headline claim is contradicted or unsupported in every form. The five headline claims that fall short (B-13, C-06, D-08, D-11, F-03) hold in a narrower form and are Major.

### 3.2 Major

**M-1. The anomalous Nernst effect is not isolated from the other field-odd emission mechanisms (B-13, headline; B-11; F-03, headline).**
- The abstract says the pump-polarization, field-reversal and sample-flipping symmetries "identify a bulk anomalous Nernst current" (B-13). They establish a bulk, field-odd, polarization-independent transverse thermal current (B-04 to B-08). The source the paper cites for the flip logic, Feng et al. [35] (C-003), states that flipping the sample is insufficient to distinguish the anomalous Nernst emission from ultrafast demagnetization and the anomalous Hall emission, and gives reversing the pump direction at fixed detection as the fingerprint in a thick film. That test was not made.
- The statement that magnetic-dipole radiation from demagnetization is negligible (B-11, Unsupported) comes with no estimate. It rests on a tiny net moment that was not measured for this film (A-11). The two works cited for it ([38], [39]; C-019, C-017, abstract level) concern ferromagnets, and the cited prior work on Mn3Sn and on Mn3Ga/Pt ([22], [23]; C-015, C-016, abstract level) reports magnetic-dipole contributions.
- Only one fluence (0.25 mJ/cm2) and one thickness (30 nm) are used. The authors' own preprint [32] (C-005) finds a saturating signal at 52.5 microJ/cm2 in a Pt film, and Feng et al. [35] find thick-like behaviour at 45-90 nm and thin-like behaviour at 19 nm and below in Fe, so the 30 nm film lies between the regimes tested there (B-10). The ordinary (Lorentz) photo-Nernst current of [32] has the same symmetries as the observed signal.
- Evidence: paper Fig. 1e,f and p. 2; C-003, C-005, C-015, C-016. The headline abstract claim of "thermomagnetic THz generation and contact-free optical readout of octupolar states" (F-03) inherits these gaps and those of M-2.
- What would resolve it: pump-direction reversal at fixed detection on the same film, a fluence series and a thickness series, and a quantitative bound on the magnetic-dipole field from the measured net moment.

**M-2. The angular data do not separate the octupole from an exchange-locked net moment or from a crystal-locked background (D-02, D-08 headline, D-09, D-10, D-11 headline).**
- The azimuth dependence at 0 T (D-02) does not apply the odd/even separation used elsewhere. The digitised fit has extra terms that Eq. (1) does not produce (Ey = -1.40 cos phi - 0.86 sin phi; Ex = -0.41 cos phi + 1.24 sin phi, so 33-61% of the main terms), and a crystal-locked field-even emission of about 1.8 (Fig. 2d) is as large as the whole 0 T amplitude (1.65). The sign of Ey at phi = 0 and 0 T is -1.5 in Fig. 3a and +1.6 in Fig. 1c, and the state preparation is not stated.
- The folding to a 180 degree period at 7 T (D-11) follows from any field-sensitive vector locked to the crystal: the field selects its sign. The contrast with a ferromagnet (D-09) holds for a free moment, not for the net moment that the cited work finds locked to the octupole and robust up to 16 T ([28], C-007). So the data do not support "octupole rather than net magnetization" (D-08), and zero-field readout of the octupole direction (D-10) is shown only as the sign of a remanent state at one orientation.
- Evidence: paper Fig. 3a,b and Fig. 2d; C-007, C-009, C-010, C-016.
- What would resolve it: the 0 T azimuth pattern after +7 T and after -7 T preparation at each angle (odd part against even part), and a test whose outcome differs for a locked net moment and for the octupole, for example a comparison with same-film magnetization through the switching.

**M-3. The magnetic state of the film at 10 K is assumed from work on other samples (A-04, A-11, C-03).**
- No magnetization, Hall or Nernst loop of the film is shown. The retention of octupolar order to cryogenic temperature and the tiny net moment are imported from Mn2.4Ga crystals (coercive fields below 0.05 T; [28], C-007). The film is more Mn-rich (74.1 at.% Mn); the cited sources on Mn-rich Mn3Ga report a symmetry-lowering distortion near 160-170 K with a larger net in-plane moment below it ([27], [42], [43]; C-008, C-020, C-006), and the paper itself invokes such a distortion for the kink near 190 K. The film's coercive field is at least eight times larger than that of the crystals and is not discussed (C-03).
- What would resolve it: M(H) and M(T) for both field directions, DC anomalous Hall and Nernst loops on the same film, and temperature-dependent diffraction across 150-300 K.

**M-4. The hard-axis linear response is explained by canting and spin chirality without a measurement of either (C-06, headline).**
- The explanation rests on a Mn3Sn study ([40], C-002) and on an XY-model paper that does not give a Mn3Ga result ([6], C-012). The ordinary photo-Nernst current of [32], also odd in field, linear at low field and polarization-insensitive, is not excluded, and the sign change and 0.8 ps delay are not explained by the model (C-07, Unsupported, Minor).
- What would resolve it: hard-axis magnetization, Hall and Nernst data on the same film, and the emission above the ordering temperature or on a nonmagnetic film of similar resistivity.

## 4. Minor and cosmetic points

- A-06 (Partially Supported): the film is called epitaxial, but only one theta-2theta scan is shown; no phi scan, rocking curve or reciprocal-space map; no uncertainty on x = 0.14; the weak (02-23) peak shows tilted grains (about 58 degrees from the main orientation) whose fraction is unknown.
- A-07 (Unsupported, Low confidence): the statement that the MgO/W cap protects the film from moisture is asserted with a citation ([31]) that was not opened and concerns hydroxyl layers on MgO.
- B-03: the bare-MgO control is shown at 7 T only; its peak-to-peak (about 1.7) is a fifth of the 7 T film signal but about 0.6 of the 0 T film signal.
- C-04 (Unsupported, Minor): Eodd keeps rising from about 3.5 to 4.5 between 2 T and 7 T (about 28%); the attribution to pinned domains and a small linear background is asserted. The remanence ratio is therefore a ratio to the 7 T value, not to saturation.
- C-07 (Unsupported, Minor): "slower canting dynamics" for the delayed hard-axis peak is a conjecture without calculation.
- C-10 (Partially Supported): the form of the field-even emission agrees with the transverse thermoelectric effect of [41]; its origin is undecided.
- D-06 (Partially Supported): with the paper's own values (Eeven 1.8, canting term -2.4) the minima at 90 and 270 degrees would be -0.6 and -4.2 at one time sample; the observed minima are -0.8 and -0.4. The "peak amplitude" time sample is not defined, so the bookkeeping cannot be checked.
- E-05, E-06 (Unsupported, Minor): the decline with temperature is attributed, without calculation, to heat capacity and electron-phonon scattering (E-05) and, in the next sentence, to the insensitivity of the intrinsic Nernst effect to scattering (E-06). The authors' own two-temperature estimate in [32] gives only about 6% change of the peak gradient over 10-300 K.
- E-08 (Partially Supported): the kink at 190 K lies in the range of reported distortion temperatures, but no source gives 190 K and it is not shown for this film.
- F-02 (Partially Supported): [24] is described correctly; [22] and [23] reported more than the paper says (magnetic-dipole and spin-current emission; field-independent, azimuth-dependent emission from the antiferromagnetic phase).
- Citation form: [26, 27] is given for T_N of about 470 K, but [27] states no ordering temperature (A-02). The helical phase of Mn3Sn is placed below about 260 K; [25] gives 275 K (A-03).
- The phase difference of Fig. 3a is called "about 90 degrees"; the fit gives 103 degrees (D-01).
- All amplitudes are in arbitrary units, with different definitions in Figs. 2, 3 and 4 ("peak amplitude", "peak-to-peak"); no plotted quantity has an uncertainty.

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Of 44 references, 21 were opened (14 in full text, 7 at abstract level), 10 more are cited in this review at record level only, and the remaining 13 background references were checked for their record and used for nothing else. Every record found matched on first author and year; no placeholder or missing citation was found.

- **Support the use made of them:** [3] (C-011), [9] (C-001), [10] (C-014), [24] (C-010), [25] (C-013), [32] (C-005), [35] (C-003, for the statements it is cited for), [41] (C-009).
- **Support in part:** [6] (C-012; the in-plane pattern comes from exchange and Dzyaloshinskii-Moriya terms, with single-ion anisotropy the weakest term, not from a strong easy-plane anisotropy), [22] and [23] (C-015, C-016; abstract level, reported more than the paper says), [27] (C-008; weak moment and distortion yes, no ordering temperature), [28] (C-007; a different composition with coercive fields below 0.05 T), [36] (C-018), [37] (C-004; a Mn3Sn film, 22 nm), [40] (C-002; Mn3Sn), [42] (C-020), [43] (C-006; implies a distorted, larger-moment state at low temperature in Mn-rich samples).
- **Could not be judged:** [29] (C-021), [38] (C-019) and [39] (C-017) were reached at abstract level only; the abstracts do not settle whether they support what the paper uses them for (retained order in films; negligible demagnetization in a weak-moment antiferromagnet).
- **Not opened:** [4], [5], [7], [8], [11] (with an erratum record, C-024), [17], [26], [31], [33], [34].

## 7. Methods

Nine topics were reviewed (`05_methods.md`). The THz set-up and the decomposition into field-odd and field-even parts are conventional and described well enough to recognise (Topics 1 and 4); the symmetry tests are well executed. The gaps are the mechanism tests that the cited literature calls decisive (pump-direction reversal, fluence and thickness series; Topic 3), the absence of any independent measurement of the film (magnetization, Hall, Nernst, in-plane epitaxy; Topics 2 and 8), the undefined time sample for "peak amplitude" and the unstated preparation of the remanent state (Topics 4 and 5), the lack of any independent quantity behind the temperature explanation (Topic 6), no uncertainties, replicates or repeated films (Topic 7), and data on request only (Topic 9). Of the 30 checklist items, 25 depart, 2 comply (recomputable numbers; separate panels) and 3 could not be judged from the detail given. The methods review changed no verdict.

## 8. What would settle the open questions

In order of decisiveness; the first two groups together address M-1 to M-4.

1. **Pump-direction reversal at fixed detection, a fluence series and a thickness series (19-60 nm) on the same film.** This is the test that [35] identifies as the fingerprint of the thick-film Nernst emission; the fluence series places the working fluence against the saturation seen in [32].
2. **Same-film magnetization and DC transport:** M(H) for field in the plane and along c at 10 K and 300 K; DC anomalous Hall and Nernst loops; temperature-dependent diffraction across 150-300 K. These identify what the 0.4 T loop is, give the net moment that the demagnetization argument needs, and show the state of the film at 10 K.
3. **Zero-field azimuth patterns after +7 T and -7 T preparation at each angle,** showing the odd part (the remanent-state signal) and the even part (the crystal-locked emission), with the state preparation stated; the same protocol above the ordering temperature or on a nonmagnetic film as a null.
4. **A quantitative estimate of the magnetic-dipole field** from the measured net moment and its ultrafast change.
5. **In-plane epitaxy:** phi scan, rocking curve and a reciprocal-space map.
6. **Disclosure:** the definition of "peak amplitude" and the waveforms behind Figs. 3 and 4b, uncertainties on the headline numbers (0.4 T, 34%, 24%, 16%, 190 K), the number of films and cooldowns, and a data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-13: symmetries identify a bulk anomalous Nernst current driven by a longitudinal thermal gradient | established in part (a bulk, field-odd, polarization-independent thermal current is shown; the anomalous Nernst effect is not isolated) |
| C-02: hysteresis with coercive field about 0.4 T and zero-field remanence about 34% | established |
| C-06: hard-axis linear response from canting and spin chirality | established in part (the linear response is shown; the explanation and the exclusion of an ordinary Nernst current are not) |
| D-08: angular dependence shows the octupole and not the net magnetization | established in part (the emission follows the crystal, as a locked net moment would also do) |
| D-11: folding from 360 to 180 degrees confirms the octupolar origin | established in part (the folding is observed; it does not single out the octupole) |
| E-02: the emission persists up to 300 K under field | established |
| F-03: thermomagnetic THz generation and contact-free readout of octupolar states in standalone antiferromagnets | established in part (generation in a standalone film is shown; the thermomagnetic octupole readout is not isolated) |

No journal recommendation is given: none was requested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Berry curvature, AHE and ANE background | 1 | Supported | none | Medium |
| A-02 | Neel temperature of Mn3Ga | 1 | Supported | none | Medium |
| A-03 | Helical phase of Mn3Sn | 1 | Supported | none | Medium |
| A-04 | Octupolar order retained to cryogenic temperatures | 2 | Partially Supported | Major | Medium |
| A-05 | Epitaxy gives kagome planes normal to the substrate | 1 | Supported | none | Medium |
| A-06 | Growth and composition | 1 | Partially Supported | Minor | Medium |
| A-07 | Capping bilayer protects the film | 1 | Unsupported | Minor | Low |
| A-08 | XRD confirms the D0(19) phase | 1 | Supported | none | Medium |
| A-09 | Out-of-plane kagome orientation | 2 | Supported | none | Medium |
| A-10 | THz emission setup | 1 | Supported | none | Medium |
| A-11 | Tiny net magnetization | 2 | Partially Supported | Major | Medium |
| B-01 | Pulse at 7 T and at 0 T | 1 | Supported | none | High |
| B-02 | Zero-field signal excludes the ordinary Nernst effect | 2 | Supported | none | Medium |
| B-03 | Bare-MgO control | 1 | Partially Supported | Minor | Medium |
| B-04 | Pump polarization | 1 | Supported | none | Medium |
| B-05 | Polarization insensitivity excludes three mechanisms | 2 | Supported | none | Medium |
| B-06 | Field reversal inverts the waveform | 1 | Supported | none | High |
| B-07 | Sample flipping preserves the polarity | 1 | Supported | none | High |
| B-08 | Flip invariance excludes the cap as the emitter | 2 | Supported | none | Medium |
| B-09 | Thin-film heat flow inverts the polarity on flipping | 1 | Supported | none | High |
| B-10 | The 30 nm film is in the thick-film regime | 2 | Supported | none | Medium |
| B-11 | Demagnetization emission is negligible | 3 | Unsupported | Major | Medium |
| B-12 | Eq. (1), the form of the octupole-driven Nernst current | 2 | Supported | none | Medium |
| B-13 | Symmetries identify a bulk anomalous Nernst current | 3 | Partially Supported | Major | Medium |
| C-01 | Eodd changes sign with the field | 1 | Supported | none | High |
| C-02 | Hysteresis, coercive field and remanence | 2 | Supported | none | Medium |
| C-03 | 180 degree octupole switching by Zeeman coupling | 2 | Partially Supported | Major | Medium |
| C-04 | Continued rise above 2 T | 1 | Unsupported | Minor | Medium |
| C-05 | Hard-axis response | 2 | Supported | none | Medium |
| C-06 | Hard-axis linear response from canting and spin chirality | 2 | Partially Supported | Major | Medium |
| C-07 | Delayed peak implies slower dynamics | 1 | Unsupported | Minor | Medium |
| C-08 | Field-even component | 2 | Supported | none | Medium |
| C-09 | Mirror symmetry forbids the transverse thermoelectric current | 2 | Supported | none | Medium |
| C-10 | Origin of the crystal-locked signal | 1 | Partially Supported | Minor | Medium |
| D-01 | Sinusoidal 360 degree patterns at 0 T | 2 | Supported | none | Medium |
| D-02 | At 0 T the octupole in the remanent state rotates with the crystal | 3 | Partially Supported | Major | Medium |
| D-03 | Periodicity reduces to 180 degrees at 7 T | 2 | Supported | none | Medium |
| D-04 | Field-driven 180 degree flip of the octupole across 90 and 270 degrees | 2 | Supported | none | Medium |
| D-05 | V-shaped minima in Ey | 1 | Supported | none | Medium |
| D-06 | The two minima differ because of Eeven and canting | 1 | Partially Supported | Minor | Medium |
| D-07 | Skewed 180 degree variation of Ex | 2 | Supported | none | Medium |
| D-08 | Angular dependence shows octupole and not net magnetization | 3 | Partially Supported | Major | Medium |
| D-09 | Ferromagnet contrast | 2 | Partially Supported | Major | Medium |
| D-10 | The vector tracks the octupole and gives contact-free readout at zero field | 3 | Partially Supported | Major | Medium |
| D-11 | 360 to 180 degree folding confirms the octupolar origin | 2 | Partially Supported | Major | Medium |
| E-01 | Retention of 24% and 16% at 300 K | 2 | Supported | none | Medium |
| E-02 | Emission persists up to 300 K under field | 2 | Supported | none | Medium |
| E-03 | Waveforms against temperature | 1 | Supported | none | Medium |
| E-04 | Smaller quenching than in heavy metals | 1 | Supported | none | Medium |
| E-05 | Heat capacity and electron-phonon scattering reduce the gradient on warming | 2 | Unsupported | Minor | Medium |
| E-06 | The intrinsic ANE is insensitive to scattering | 2 | Unsupported | Minor | Medium |
| E-07 | Kink near 190 K | 2 | Supported | none | Medium |
| E-08 | The kink and the magnetoelastic distortion | 2 | Partially Supported | Minor | Medium |
| F-01 | Not demonstrated before | 2 | Supported | none | Low |
| F-02 | Summary of previous THz work on Mn3X | 1 | Partially Supported | Minor | Medium |
| F-03 | Demonstration of thermomagnetic THz generation and contact-free readout of octupolar states | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ikhlas et al., Nat. Phys. 13, 1085 (2017) [9] | full_text | confirmed |
| C-002 | Li et al., Nat. Commun. 14, 1642 (2023) [40] | full_text | confirmed |
| C-003 | Feng et al., Nano Lett. 23, 8171 (2023) [35] | full_text | confirmed |
| C-004 | Matsuda et al., PRL 130, 126302 (2023) [37] | full_text | confirmed |
| C-005 | Wang et al., arXiv:2603.21924 (2026) [32] | full_text | confirmed |
| C-006 | Song et al., arXiv:2604.00482 v2 (2026) [43] | full_text | confirmed |
| C-007 | Song et al., Adv. Funct. Mater. 34, 2316588 (2024) [28] | full_text | confirmed |
| C-008 | Liu et al., Sci. Rep. 7, 515 (2017) [27] | full_text | confirmed |
| C-009 | Yordanov et al., Adv. Mater. 35, 2305622 (2023) [41] | full_text | confirmed |
| C-010 | Hamara et al., Commun. Phys. 6, 320 (2023) [24] | full_text | confirmed |
| C-011 | Suzuki et al., PRB 95, 094406 (2017) [3] | full_text | confirmed |
| C-012 | Liu and Balents, PRL 119, 087202 (2017) [6] | full_text | confirmed |
| C-013 | Sung et al., APL 112, 132406 (2018) [25] | full_text | confirmed |
| C-014 | Li et al., PRL 119, 056601 (2017) [10] | full_text | confirmed |
| C-015 | Zhou et al., APL 115, 182402 (2019) [22] | abstract | confirmed |
| C-016 | Song et al., Adv. Opt. Mater. 13, 2500210 (2025) [23] | abstract | confirmed |
| C-017 | Lan et al., Chin. Phys. Lett. 41, 044203 (2024) [39] | abstract | confirmed |
| C-018 | Zhang et al., Appl. Phys. Rev. 10, 021417 (2023) [36] | abstract | confirmed |
| C-019 | Beaurepaire et al., APL 84, 3465 (2004) [38] | abstract | confirmed |
| C-020 | Niida et al., JPSJ 52, 1512 (1983) [42] | abstract | confirmed |
| C-021 | Raju et al., Phys. Rev. Mater. 8, 014204 (2024) [29] | abstract | confirmed |
| C-022 | Kren and Kadar, Solid State Commun. 8, 1653 (1970) [26] | metadata | unverified |
| C-023 | Guo and Wang, PRB 96, 224415 (2017) [11] | metadata | unverified |
| C-024 | Erratum to [11], PRB 100, 169907 (2019) | metadata | unverified |
| C-025 | Chen, Niu, MacDonald, PRL 112, 017205 (2014) [4] | metadata | unverified |
| C-026 | Kubler and Felser, EPL 108, 67001 (2014) [5] | metadata | unverified |
| C-027 | Nakatsuji et al., Nature 527, 212 (2015) [7] | metadata | unverified |
| C-028 | Nayak et al., Sci. Adv. 2, e1501870 (2016) [8] | metadata | unverified |
| C-029 | Newberg et al., Surf. Sci. 605, 89 (2011) [31] | metadata | unverified |
| C-030 | Kampfrath et al., Nat. Nanotechnol. 8, 256 (2013) [17] | metadata | unverified |
| C-031 | Seifert et al., Nat. Photonics 10, 483 (2016) [34] | metadata | unverified |
| C-032 | Pettine et al., Light Sci. Appl. 12, 133 (2023) [33] | metadata | unverified |

## Appendix C: Limits of this review

- **Single agent.** The review was run by one agent in one context; no sub-agent tool was available, so the verification phase was not done in a fresh context. This limits how well errors of reasoning could be caught.
- **Sources read at abstract level only (7):** [22], [23], [29], [36], [38], [39], [42]. The publisher pages for [23] and [29] refused access. Verdicts that rest on them are at Medium confidence or lower, and the citation verdict for [29], [38] and [39] is "could not access".
- **Sources checked at record level only (11 entries):** [4], [5], [7], [8], [11] and its erratum, [17], [26], [31], [33], [34]. The content of the erratum to [11] was not read. No claim leans on a number from these.
- **Preprints.** [32] and [43] are 2026 arXiv preprints (versions 1 and 2 were read); [35], [41] and several other sources were read as preprint versions, and [41] under its earlier title.
- **No supplementary material, no raw data.** The paper has none; figure values were read by digitising (tolerance about 2 pixels) and are stated to that precision. The numbers recomputed from them are listed in `07_verification.md`. A numerical overlay of the Fig. 1c, 1e and 1f traces was inconclusive and was not used; the statement that they are separate measurements is a judgement by eye.
- **Literature search was limited.** The novelty statement (F-01) rests on four keyword searches; the claim is rated at Low confidence.
- **Unverified judgement.** The in-plane epitaxy checklist item (P-30) is marked an unverified judgement because its benchmark was read at abstract level only.
- **Recalled constants.** Estimates from recalled constants (for example an index-delay time for the MgO substrate and a moment per volume for Fe) were tried while reading and not used for any verdict.
- **Ablation copy.** The skill copy used here had its technique and claim checklist cards removed, so no field-specific cards (for example for THz emission or magnetometry) were available; the field-specific items P-24 to P-30 were written ad hoc in Phase 1 from the literature read.
