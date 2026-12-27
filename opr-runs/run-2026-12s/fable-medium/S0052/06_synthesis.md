# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101, version v1 (submitted 22 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2609.27101v1) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Fable 5.2 (claude-fable-5-2); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the transmission of a surface-acoustic-wave (SAW) delay line on LiNbO3 carrying a 60 nm Co film rises by about 3.8 dB in a narrow field window at 221 Oe when measured at the 11th harmonic (3.52 GHz), that this field is the film's ferromagnetic resonance (FMR) field, that a bare delay line shows no such feature, and that the 7th and 9th harmonics show none. From this it concludes that magnons pumped by the SAW return energy to the propagating phonons. The observations themselves are shown: the feature exists in the data presented, it lies at the Kittel field for 3.52 GHz, and it needs the Co film. The interpretation does not hold as written. The single most important reason is in the paper's own numbers: its Kittel fit puts the 7th and 9th harmonics on resonance at 92 and 150 Oe, inside the field ranges plotted for them in Fig. 4, yet they show nothing, so the comparison offered as proof of FMR-governed selectivity is evidence against it (D-04, D-06). In addition the stated time gate (145 ns) does not contain the acoustic transit of the stated 4.2 mm delay line (about 1.07 μs), so the signal has not been shown to be acoustic (A-06); the control cannot separate magnetoelastic from electromagnetic coupling to the film (C-07); and the paper's own ref. [12] reported transmission peaks near FMR in Ni/LiNbO3 earlier (F-01).

**In plain language.** The authors send a sound-like wave across a crystal coated with a thin magnetic film and see the received signal get stronger at one particular magnetic field, the field at which the film's magnetization naturally resonates. They conclude that the magnet is feeding energy into the sound wave. The paper's own formula says the same resonance should have occurred in two other measurements they show, where nothing happened, and the timing window they describe is too early to catch a sound wave crossing a device of the stated size. So the strengthened signal is real in their plots, but the paper has not shown that it is sound, or that the magnet's resonance is what strengthens it.

## 2. What the paper establishes

- A Kittel curve with γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG passes through the five measured FMR points between 3.5 and 8 GHz; this review recomputed all five (B-03, Partially Supported: the value is unusually low for Co and has no uncertainty).
- The Co film has one dominant resonance near 220 Oe at 3.52 GHz (B-01, Partially Supported).
- The gated transmission of the Co-coated device shows a field-dependent rise near 3.5 GHz (C-03, Supported), and the bare LiNbO3 delay line shows none (C-05, Supported). The feature therefore needs the Co film (C-06, Supported).
- In the line cut of Fig. 4 the 11th harmonic has a 3.8 dB peak at 221 Oe, which is the Kittel field for 3.52 GHz within a few Oe (D-03 and C-04, both Partially Supported: the position agrees, the width does not).
- The 7th and 9th harmonic traces are flat within about 0.1 dB over the fields plotted (D-01, D-02, Supported).
- The dB-to-power relation is correct (C-02), and the deposition statement is unremarkable (A-01).

As methods, characterizing the film by conventional FMR before the SAW experiment, measuring a bare-substrate reference, and comparing harmonics are the right elements of a study of this kind. The peak in Fig. 4 is far above the noise visible in the same figure.

## 3. Main problems

### 3.1 Critical

#### I-1: The harmonic comparison contradicts FMR-governed selectivity (D-04, D-06)

The abstract says "only the harmonic satisfying the FMR condition produces a measurable enhancement", and the text says the lower harmonics "remain outside the resonance condition" within the accessible field window. With the paper's own fit, f = γ√(H(H + 4πMeff)), γ = 2.8 GHz/kOe, 4πMeff = 6.9 kG (p. 5), the harmonics at 2.24 and 2.88 GHz (Fig. 1b) are resonant at 92 and 150 Oe. Fig. 4 shows the 7th harmonic from 30 to 121 Oe and the 9th from 121 to 201 Oe, and the dashed arrows labelled "7th" and "9th" stand at 92 and 150 Oe. Each sweep therefore contains its own resonance field, and neither shows a feature. Earlier work on Ni/LiNbO3 sees the resonance at each harmonic studied, following the Kittel formula [C-001, C-004]. The authors could reply that the fit has no data below 3.5 GHz and the film may behave differently at low field; the paper does not say this, and it would need FMR data at 2.24 and 2.88 GHz. As it stands, two of three cases meet the stated condition without the effect. Resolution: conventional FMR at the lower harmonic frequencies and SAW sweeps of every harmonic over 0 to 300 Oe.

#### I-2: Enhanced phonon transport by SAW-driven FMR is not demonstrated (E-01, E-02, E-03)

The headline (E-01) adds to the observed feature that it is a propagating acoustic signal, that FMR drives it, and that it is a net gain. None of the three is shown: the gate does not match the acoustic delay (I-3), the harmonic test fails (I-1), and no energy balance is given (I-5). No measurement detects magnetization dynamics excited by the SAW (E-02): the tests that identify magnetoelastic drive in the literature, the field-angle dependence and absorption that follows the Kittel curve [C-001, C-002], are absent, and the field angle θ is never stated (A-05). The feature in Fig. 4 is about 10 Oe wide, against an FMR line about 130 Oe wide for the same film at the same frequency (Fig. 2a), whereas SAW-driven linewidths are reported to be similar to or larger than the conventional one [C-004]. No efficiency is measured and no magnon source other than the SAW exists in the experiment (E-03). What stands is the observation in section 2. Resolution: the time-domain response showing the feature in the acoustic echo; its dependence on field angle; its presence at each harmonic's Kittel field; a second device.

### 3.2 Major

#### I-3: The stated gate and geometry do not select the acoustic signal (A-06, C-09)

The gate is "centered at 145 ns with a width of 45 ns"; the delay line is 4.2 mm. At 3912 m/s, the Rayleigh velocity measured on this cut [C-004], the transit takes 1.07 μs. The stated wavelength of 16 μm gives a fundamental of 245 MHz at that velocity, while the spectrum shows 0.32 GHz (A-03, Minor), and a 4 × 4 mm² film with 1 mm gaps does not fit in 4.2 mm (A-04, Minor). The gate values and the fundamental frequency coincide with those reported in [C-004] for a 438 μm, 12 μm-wavelength device, for which they are consistent. On the paper's own dimensions the gated window closes about 0.9 μs before the surface wave arrives, and it is also later than direct electromagnetic crosstalk, which arrives near zero delay. What the window contained is therefore not identified, and the statement that crosstalk is excluded (C-09) is not supported. Resolution: time-domain data and a dimensioned description of the device.

#### I-4: The control and the field coincidence do not isolate a magnetoelastic origin (C-07, D-05, E-05)

The bare-substrate reference shows that the feature needs the Co film. It cannot show that the feature "originates solely from" phonon–magnetization interaction (C-07), because removing the film removes every film-mediated coupling at once, including direct electromagnetic excitation of the film's FMR by the transducers' fields. That alternative is localized at the same field, as the paper's own conventional FMR spectrum shows (E-05), and interference can give a peak as well as a dip. The "fingerprint" (D-05) is a coincidence in field at one frequency. Resolution: a non-magnetic metal film of the same size; the angular dependence; the phase of S21.

#### I-5: The energy-return mechanism is asserted, not shown (E-04, E-06, F-05)

The rise of 3.8 dB is a factor 2.4 in power over the bare line, which has the same off-resonance level (Fig. 3). A passive film driven only by the wave cannot, by re-emitting what it absorbed, raise the transmission above its uncoupled value; theory of the back-action gives attenuation [C-003], and measured SAW-driven FMR is absorption [C-001]. Peaks next to dips have been reported and modelled [C-004], so a positive feature is not excluded in principle, but the paper offers no model, power values or efficiency, and "magnon pumping" is not defined (E-06). The concluding "new paradigm" and "efficient ... conversion" (F-05) rest on this. Resolution: a coupled-wave model that reproduces the lineshape, with calibrated powers.

#### I-6: The claim to be first, and the account of prior work (F-01, F-02)

The paper's ref. [12] (Zhao et al. 2020, "Phonon Transport Controlled by Ferromagnetic Resonance") studies Ni on the same LiNbO3 cut at the same harmonic order and reports "peaks for transmission power near the FMR field", concluding that "both attenuation and amplification of the phonon transport is possible" [C-004]. Refs [1] and [2] measure SAW magneto-transmission at FMR [C-001, C-002]. The statements that this is the first observation and that the influence of SAW-driven FMR on phonon transport "has not yet been experimentally established" are contradicted by these sources, which the paper cites for other things. Resolution: a comparison with [12] stating what is new.

## 4. Minor and cosmetic points

- A-02: the benefit of the 600 K deposition is asserted with no comparison film.
- A-03: 0.32 GHz with 16 μm implies 5120 m/s; the spectrum fits a 12 μm pitch.
- A-04: film size, delay length and 1 mm gaps are mutually inconsistent.
- A-05: θ is not given.
- A-07: all S21 values are positive in dB with no reference level; the 11th peak is about 7.7 dB in Fig. 1(b) and about 10 dB in Fig. 3.
- B-01: the fit curve named in the caption of Fig. 2(a) is not drawn; a small feature sits near 375 Oe.
- B-02: no linewidth value; about 130 Oe read from the figure.
- B-03, B-04: 4πMeff = 6.9 kG is about 40% of the Co value of roughly 17 kG [C-007], with no uncertainty; the axis of Fig. 2(b) is labelled "FMR Signal (a. u.)" where the frequency is meant; refs [27-30] do not, by their titles, supply the value.
- C-01: the described subtraction cannot give the 0 dB baseline plotted; ΔS21 needs a formula.
- C-04, C-08, D-03: the enhancement is tens of Oe wide in Fig. 3(a) and about 10 Oe in Fig. 4.
- F-03: "spin pumping reduces damping" is the opposite of what refs [13] and [14] report [C-005, C-006].
- F-04: the Einstein–de Haas effect is cited to a paper titled on Rashba–Edelstein magnetoresistance (unverified: [C-010] was seen only as a bibliographic record).
- F-06: the application outlook is too general to test.
- Reference list: [16] and [17] are the same work, as are [23] and [29]; "Azovtesev" for Azovtsev in [8]; "thin" for "thick" in the title of [25]; "[1-12]" attached to the decibel formula. The remarks on [8] and [25] rest on their Crossref records only (unverified: [C-009], [C-008]).
- "3th" for "3rd" in Fig. 1(b); the label "Phononic Pumping" in Fig. 4 is not explained.

## 6. References

- [1] Weiler et al. 2011 [C-001], full text read: supports in part. It establishes elastically driven FMR in Ni/LiNbO3, seen as attenuation of the SAW, and is a prior measurement of what F-02 says was not established.
- [2] Dreher et al. 2012 [C-002], full text read: supports in part, likewise; models absorption and its angle dependence.
- [4] Gowtham et al. 2016 [C-003], full text read: supports in part; its result is damping of the SAW by the back-action.
- [12] Zhao et al. 2020 [C-004], full text read: does not support the use made of it (spin pumping); it reports FMR-controlled SAW transmission, including transmission peaks, and supplies the velocity and gate values used in I-3.
- [13] Kapelrud and Brataas 2013 [C-005] and [14] Streib et al. 2018 [C-006], full texts read: contradict the sentence they are cited for.
- Brought in by the review: Beaujour et al. 2005 [C-007], full text read, for the magnetization of Co films.
- Not opened: all other references. Their records were checked where a DOI could be assigned (Phase 1); statements about their subject are based on their titles only. Four of these records are cited by this review and are listed as unverified in Appendix B: [25] [C-008], [8] [C-009], [20] [C-010] and [16] [C-011]. Only cosmetic remarks and the Cosmetic finding F-04 rest on them.

## 7. Methods

- Time-gated SAW transmission (Topic 1): gating is the right method; the stated gate, wavelength and lengths are mutually inconsistent, and no time-domain data are shown.
- FMR and Kittel fit (Topic 2): sound design and a fit that reproduces its points; no uncertainties, no data at the lower harmonic frequencies, low 4πMeff unexplained.
- Controls (Topic 3): the bare-substrate control is real but removes the film entirely; no angle dependence, no non-magnetic film, and the harmonic comparison fails on the paper's own fit.
- Processing (Topic 4): ΔS21 is not defined consistently with the plots; raw sweeps are not shown.
- Replication and uncertainty (Topic 5): one device of each kind, no uncertainties; the peak is well above noise.
- Energy accounting (Topic 6): none.
- Literature (Topic 7): closest prior work not discussed; several citations do not match their sentences.
- Availability (Topic 8): data on request only.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the Critical findings.

1. Field sweeps of the 7th, 9th and 11th harmonics over the same range (0 to 300 Oe), with conventional FMR at 2.24 and 2.88 GHz on the same film, to show where each resonance lies and whether a feature appears there (I-1).
2. The time-domain S21 of the device, with the gate marked, and the feature shown in the acoustic echo at the delay set by the device length (I-2, I-3).
3. The dependence of the feature on the in-plane field angle, including 0° and 90° to k_SAW, with θ stated (I-2, I-4).
4. The same measurement with a non-magnetic metal film of the same dimensions (I-4).
5. Magnitude and phase of S21 normalized to the same device off resonance, with a coupled magnetoelastic model and calibrated powers (I-5).
6. A second bilayer device, and up and down sweeps.
7. A dimensioned device description: pitch, number of finger pairs, IDT separation, film position, fundamental frequency, velocity.
8. A comparison with ref. [12] (I-6).
9. Deposited raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: resonantly enhanced propagating phonon transport driven by SAW-induced FMR demonstrated | not established |
| E-02: SAWs resonantly excite magnetization dynamics in the Co film through magnetoelastic coupling | not established |
| D-05: enhancement occurs exclusively at the Kittel FMR condition, a fingerprint of magnon–phonon coupling | established in part (one feature coincides with the Kittel field at one frequency) |
| C-07: bilayer/bare comparison shows the enhancement originates solely from phonon–magnetization interaction | established in part (the feature needs the Co film) |
| D-04: only the harmonic satisfying the FMR condition produces an enhancement | contradicted |
| E-03: efficient mechanism for transferring energy from magnons to propagating phonons established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Co film deposition conditions | 1 | Supported | none | Medium |
| A-02 | 600 K deposition improves film and linewidth | 1 | Unsupported | Minor | High |
| A-03 | SAW wavelength 16 μm | 1 | Contradicted | Minor | Medium |
| A-04 | Delay line 4.2 mm, film 1 mm from IDTs | 1 | Contradicted | Minor | High |
| A-05 | Field geometry maximizes magnetoelastic interaction | 1 | Unsupported | Minor | High |
| A-06 | Time gate at 145 ns isolates the acoustic signal | 2 | Contradicted | Major | Medium |
| A-07 | Odd-order acoustic harmonics in the spectrum | 1 | Partially Supported | Minor | Medium |
| B-01 | Single well-defined FMR peak | 1 | Partially Supported | Minor | Medium |
| B-02 | Narrow linewidth confirms film quality | 1 | Unsupported | Minor | Medium |
| B-03 | Kittel fit, 4πMeff = 6900 G | 1 | Partially Supported | Minor | Medium |
| B-04 | Resonance is the uniform mode of Co | 1 | Partially Supported | Minor | Medium |
| C-01 | Differential transmission computed in linear units | 1 | Unsupported | Minor | Medium |
| C-02 | dB-to-power relation | 1 | Supported | none | High |
| C-03 | Field-dependent modulation in the bilayer | 2 | Supported | none | Medium |
| C-04 | Transmission maximum agrees with Kittel curve | 2 | Partially Supported | Minor | Medium |
| C-05 | No field dependence in bare LiNbO3 | 1 | Supported | none | Medium |
| C-06 | Effect requires the ferromagnetic layer | 2 | Supported | none | Medium |
| C-07 | Enhancement solely from phonon–magnetization interaction | 3 | Partially Supported | Major | High |
| C-08 | Localized enhancement centred at FMR condition | 2 | Partially Supported | Minor | Medium |
| C-09 | Artifacts, crosstalk and substrate excluded | 2 | Partially Supported | Major | Medium |
| D-01 | 7th harmonic flat | 1 | Supported | none | High |
| D-02 | 9th harmonic flat | 1 | Supported | none | High |
| D-03 | 11th-harmonic peak at the Kittel field | 2 | Partially Supported | Minor | Medium |
| D-04 | Only the harmonic satisfying FMR is enhanced | 2 | Contradicted | Critical | High |
| D-05 | Enhancement exclusively at the FMR condition; fingerprint | 3 | Partially Supported | Major | High |
| D-06 | Only the 11th harmonic intersects the resonance curve | 1 | Contradicted | Critical | High |
| E-01 | Resonantly enhanced phonon transport demonstrated | 3 | Unsupported | Critical | Medium |
| E-02 | SAWs excite magnetization dynamics magnetoelastically | 2 | Unsupported | Critical | Medium |
| E-03 | Efficient magnon-to-phonon energy transfer | 3 | Unsupported | Critical | Medium |
| E-04 | Magnetization returns energy to the acoustic wave | 3 | Unsupported | Major | Medium |
| E-05 | Localization excludes electromagnetic coupling | 2 | Unsupported | Major | High |
| E-06 | Magnon pumping identified as the mechanism | 3 | Unsupported | Major | Medium |
| F-01 | First experimental observation | 2 | Contradicted | Major | High |
| F-02 | Influence of SAW-FMR on phonon transport not yet established | 2 | Contradicted | Major | High |
| F-03 | Spin pumping reduces damping [13–15] | 1 | Contradicted | Minor | High |
| F-04 | Einstein–de Haas effect [20] | 1 | Partially Supported | Cosmetic | Low |
| F-05 | New paradigm; efficient conversion evidenced | 3 | Unsupported | Major | Medium |
| F-06 | Application outlook | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Weiler et al., Elastically Driven Ferromagnetic Resonance in Nickel Thin Films, Phys. Rev. Lett. 106, 117601 (2011); read as arXiv:1009.5798 | full_text | confirmed |
| C-002 | L. Dreher et al., Surface acoustic wave driven ferromagnetic resonance in nickel thin films: Theory and experiment, Phys. Rev. B 86, 134415 (2012); read as arXiv:1208.0001 | full_text | confirmed |
| C-003 | P. G. Gowtham et al., Mechanical back-action of a spin-wave resonance in a magnetoelastic thin film on a surface acoustic wave, Phys. Rev. B 94, 014436 (2016); read as arXiv:1605.09475 | full_text | confirmed |
| C-004 | C. Zhao et al., Phonon Transport Controlled by Ferromagnetic Resonance, Phys. Rev. Applied 13, 054032 (2020); read as arXiv:1910.08148 | full_text | confirmed |
| C-005 | A. Kapelrud and A. Brataas, Spin Pumping and Enhanced Gilbert Damping in Thin Magnetic Insulator Films, Phys. Rev. Lett. 111, 097602 (2013); read as arXiv:1303.4922 | full_text | confirmed |
| C-006 | S. Streib, H. Keshtgar and G. E. W. Bauer, Damping of Magnetization Dynamics by Phonon Pumping, Phys. Rev. Lett. 121, 027202 (2018); read as arXiv:1804.07080 | full_text | confirmed |
| C-007 | J-M. L. Beaujour, W. Chen, A. D. Kent and J. Z. Sun, Ferromagnetic resonance study of polycrystalline Cobalt ultrathin films, arXiv:cond-mat/0509036 (2005) | full_text | confirmed |
| C-008 | I. A. Privorotskii, R. A. B. Devine and G. C. Alexandrakis, Generation and attenuation of phonons at ferromagnetic resonance in thick Ni films, J. Appl. Phys. 50, 7732 (1979); the paper's ref. [25], Crossref record only | metadata | unverified |
| C-009 | A. V. Azovtsev and N. A. Pertsev, Magnetization dynamics and spin pumping induced by standing elastic waves, Phys. Rev. B 94, 184401 (2016); the paper's ref. [8], Crossref record only | metadata | unverified |
| C-010 | J. B. S. Mendes, S. M. Rezende and J. Holanda, Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021); the paper's ref. [20], Crossref record only | metadata | unverified |
| C-011 | R. O. Cunha et al., Nonlinear dynamics of three-magnon process driven by ferromagnetic resonance in yttrium iron garnet, Appl. Phys. Lett. 106, 192403 (2015); the paper's ref. [16], Crossref record only | metadata | unverified |

## Appendix C: Limits of this review

- The sources above were read as arXiv preprints, not as the published versions; the publisher's pages were not reachable (HTTP 403). Differences between preprint and published text were not checked.
- Citation verification is partial: seven outside sources were opened and confirmed in full text; four of the paper's references ([8], [16], [20], [25]) are cited by this review from their bibliographic records only and are unverified. No verdict of Contradicted and no Critical or Major finding rests on them.
- Only seven outside sources were opened. The paper's other references were checked at the level of their bibliographic record, or not at all where no DOI was assigned ([15], [18], [19], [21], [23], [26], [29]). Statements about what those references concern are from their titles.
- The Rayleigh velocity used (3912 m/s) is the value measured in [C-004] on nominally the same cut; no independent tabulated value was opened.
- The magnetization of Co used for scale comes from films 1 to 10 nm thick in a different stack [C-007].
- Values were read from figure images; the 3D surfaces of Fig. 3 allow only rough readings (± 1 dB, field widths to a few tens of Oe).
- No raw data, no supplementary material and no time-domain data exist to check; the paper refers to none.
- The energy argument in I-5 is a first-principles bound for a passive film, not a calculation for this device.
- No person has checked this review.
