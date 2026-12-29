# Review of "Superconducting Nanowire Based Surface Acoustic Wave Transduction"

| | |
|---|---|
| Paper | arXiv:2607.26312v1 |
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

The paper proposes a meandered NbN nanowire on ScAlN/SiC as a surface-acoustic-wave transducer whose slow electromagnetic wave matches the acoustic wave, reports a simulation and a 500 µm delay line, and says the design removes the lithographic frequency limit of interdigital transducers. A superconducting meander delay line was built and its two wires are superconducting at DC. Acoustic transduction is not demonstrated: the S-parameters break the passive-device bound, the two time-domain packets assigned to different modes have the same frequency content, the second measurement was driven far above the power an 18 µA wire can carry, and there is no control. The simulation copies a field computed at 120 GHz into a 3.9 GHz mechanical problem, so it does not test the matching the concept relies on. The frequency-limit claim conflicts with linearity: the acoustic wave has the drive frequency and needs a period set by the pitch.

**In plain language.** The authors built a very thin superconducting zig-zag wire meant to make sound waves on a chip surface. It may well do so, since a zig-zag metal pattern on this material should couple to sound to some degree, but the measurements shown cannot tell sound apart from ordinary electrical effects. The claim that this gets around the usual manufacturing limit on frequency does not hold.

## 2. What the paper establishes

- A delay line with two nanowire transducers about 500 µm apart was fabricated in one patterning step (C-01, C-06, C-03); both wires are superconducting at DC with switching near 18 µA.
- The film parameters are consistent with an estimate (C-05), and slow electromagnetic propagation in such wires is established (A-03).
- A meander at resonance carries alternating polarity like an interdigital transducer (A-02), and its two resonances depend on different dimensions (B-05, in part).
- In the model, a source with the meander's spatial pattern excites a surface wave in the stack (B-02, in part).
- The processed transmission has delayed packets near 87 and 126 ns, numerically compatible with surface-wave velocities (E-01, E-05 in part).
- The calibration drift and the correction applied are disclosed, and a second kind of measurement was attempted.

## 3. Main problems

### 3.1 Critical

#### I-1: The measurements do not isolate an acoustic path (G-01, E-03, G-04)

Three lines of evidence are offered and each has an unresolved electrical explanation (issues I-4 to I-6). There is one device and one length, no control, and no raw data. The claims of a first demonstration, of unambiguous identification of two modes, and of implications for quantum circuits rest on this. A meander on a piezoelectric should couple to surface waves at some level, so the effect may well be present; it has not been separated. A second delay length with arrivals that shift as length, measured below the switching power with calibrated transmission, would settle it.

#### I-2: The simulation does not test the operating principle (B-01)

The electromagnetic solve is at 120 GHz (Sec. III); its displacement field is mapped onto the structure and used as the source for a mechanical sweep near 3.9 GHz (Fig. 2c). A linear device driven at 120 GHz responds at 120 GHz. What is simulated is a spatially periodic source applied at acoustic frequencies. A coupled solve at one frequency would settle it.

#### I-3: The lithographic frequency limit is not removed (G-02, G-03)

The acoustic frequency equals the drive frequency (App. B relies on this), and coupling needs a spatial period matching v/f, which Sec. II.A assigns to the meander pitch. Changing the aperture or the electromagnetic harmonic moves the electromagnetic resonance only. Spatial harmonics of the pitch could reach higher frequencies, as they can for interdigital transducers; the paper does not analyse them.

#### I-4: Velocity matching is asserted, not shown (A-01)

No pitch, acoustic wavelength or dispersion is given. For pitch p and leg length A the synchronous condition is p/A = v_SAW / v_wire. With v_wire = 1.3e7 m/s (from ε_eff ≈ 550), A = 640 µm and p ≈ 0.52 µm (this review's reading of Fig. 4b, ±30 %), the axial velocity is about 1.0e4 m/s against 4000 to 5900 m/s. Equivalently, the electrical half-wave resonance falls near 10 GHz and the pitch selects 3.9 to 5.7 GHz. Coupling at other frequencies through spatial harmonics remains possible.

### 3.2 Major

#### I-5: The S-parameters are not those of a passive device (D-01, D-03, D-04, D-05)

|S11|² + |S21|² exceeds 1 on 14 % of 1 to 13.5 GHz (maximum 1.76), and S21 reaches 0 dB at 12 GHz. A one-port correction cannot correct transmission. The deep reflection dips at 2.05, 5.26 and 9.09 GHz fall at transmission of −31, −44 and −33 dB, not at maxima; the dip near 3.3 GHz does meet a broad maximum, which alone does not confirm a SAW. Transmission maxima recur only roughly (2.4 to 2.6 GHz from 3.1 to 10.7 GHz, then 1.3 GHz), and nothing ties them to predicted mode orders. The claim of characterization over 0.5 to 20 GHz covers electrical spectra only.

![Measured S11 and S21](figures/fig5bc_crop.png)

*Compare the reflection dips near 2, 5.3 and 9.1 GHz in (b) with the transmission in (c), and the level near 12 GHz. From Fig. 5(b,c) of Guida et al., arXiv:2607.26312v1; cropped.*

#### I-6: The delayed packets and their assignment (E-02, E-04, E-05)

A transducer of fixed period selects one wavelength, at which Sezawa and Rayleigh waves have different frequencies, so their arrivals should differ spectrally. In the plotted data both windows have the same spectral lines between 5.3 and 6.2 GHz apparent frequency. The gate and window parameters are not given, times before 70 ns are not shown, and no dispersion curve supports the comparison with the platform. The late packet's width (about 20 ns at half maximum) is close to what two transducers 0.07 mm wide along the propagation direction would give for the slower velocity, which counts in favour of an acoustic origin for at least part of it; the early packet is as wide, although the faster mode should give a narrower one.

![Fig. 6 data replotted with spectra](figures/fig6_replot_spectrum.png)

*The middle panel shows that the two windows (red, green) have the same spectrum. Data taken from the vector drawing of Fig. 6 of Guida et al., arXiv:2607.26312v1; replotted, spectra computed by this review. Apparent frequency is limited by the 0.081 ns sample step.*

#### I-7: The spectrum-analyser check was driven too hard to be linear and superconducting (F-01)

At 14 dBm the current on the line is milliamperes; the wires switch near 18 µA. Unless more than about 45 dB of unreported loss lies between the source and the chip, the wire was resistive.

#### I-8: The higher-order mode in the model (B-04)

Fig. 3b is at the same acoustic frequency as Fig. 3a. Its extra sign change along the aperture is inherited from the imposed source.

## 4. Minor and cosmetic points

- Eq. A2 does not follow from Eq. A1 (D-02).
- The transducers in Fig. 4a measure about 0.31 mm, not 640 µm (C-02).
- Unidirectionality is stated without evidence (A-04); phonon-loss mitigation is not shown by the cited abstract or the paper (A-05).
- No mBVD fit or k² is given (B-02); the cause of the simulated frequency offset is untested (B-03); two resonances must still coincide (B-05).
- The taper performance is not shown (C-04).
- The pseudo-S21 peaks match four VNA peak positions; amplitudes are not compared and the 10.7 GHz peak is missing (F-02).
- The transducers' orientation in Fig. 4 should be confirmed: if panels (a) and (b) share scan orientation, the legs run nearly along the delay line instead of across it (C-02).
- The harmonic-voting criterion also marks fixed features of the setup (F-03).

## 6. References

[17] supports the slow-wave statement and [27] the taper design (both read as arXiv versions). [28] supports higher output voltage for a tapered detector, not the signal-to-noise of this device. [19], [22] and [25] were read as abstracts only; none of the abstracts shows the specific point the paper attaches to them. The patent application [15] could not be opened, so what was previously proposed was not checked.

## 7. Methods

Simulation: the two physics are not solved at one frequency. Calibration: the drift is disclosed, but the corrected data are not passive. Time domain: parameters and controls are missing. Power: far above the switching current in App. B; VNA power unstated. Design: DC characterization is sound; pitch, width and wavelength are missing. Data are on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 to 3):

1. Two or more delay lengths and a non-coupling control, measured below the switching power, with packet delay scaling as length.
2. Two-port calibration at base temperature (or a through line), raw data released, |S11|² + |S21|² ≤ 1.
3. A coupled single-frequency model with stated pitch, width, leg length and count, showing the meander dispersion against the SAW branches.
4. Transmission versus drive power, with chip-plane power stated.
5. Gate and window parameters, full time trace and per-packet spectra.
6. For the frequency-limit claim: transduction measured well above v/(2p) and shown not to be a spatial harmonic.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: nanowire wave matched to the SAW velocity | not established |
| B-01: principle validated by coupled FEM | not established |
| D-05: broadband transduction over 0.5-20 GHz | established in part |
| E-03: Rayleigh and Sezawa unambiguously identified | not established |
| E-05: 500 µm delay line with 125 ns delay | established in part |
| G-01: first demonstration of transduction | not established |
| G-02: lithographic frequency limit removed | contradicted |
| G-04: emerging class with quantum implications | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Velocity matching and coherent drive | 2 | Unsupported | Critical | Medium |
| A-02 | Periodic field like an IDT | 1 | Supported |  | Medium |
| A-03 | Kinetic inductance slows the wave | 1 | Supported |  | High |
| A-04 | Unidirectional transducer | 2 | Unsupported | Minor | Medium |
| A-05 | Phonon-loss mitigation | 2 | Unsupported | Minor | Medium |
| B-01 | Simulation validates the principle | 2 | Unsupported | Critical | High |
| B-02 | mBVD-like admittance | 2 | Partially Supported | Minor | High |
| B-03 | Cause of the frequency offset | 1 | Unsupported | Minor | Medium |
| B-04 | Higher-order Rayleigh mode | 2 | Unsupported | Major | High |
| B-05 | Two independent geometric parameters | 2 | Partially Supported | Minor | Medium |
| C-01 | 500 um delay line | 1 | Supported |  | High |
| C-02 | Aperture of 640 um | 1 | Contradicted | Minor | Medium |
| C-03 | Superconducting at DC | 1 | Supported |  | High |
| C-04 | Tapers match and raise SNR | 2 | Cannot Evaluate | Minor | Medium |
| C-05 | Kinetic inductance value | 1 | Supported |  | High |
| C-06 | Single-mask fabrication | 1 | Supported |  | High |
| D-01 | Correction explains S11 above 0 dB | 2 | Unsupported | Major | High |
| D-02 | Eq. A2 follows from Eq. A1 | 1 | Contradicted | Minor | High |
| D-03 | Dips and maxima confirm SAW | 2 | Unsupported | Major | High |
| D-04 | 3 GHz periodic harmonic series | 2 | Unsupported | Major | High |
| D-05 | Broadband characterization 0.5-20 GHz | 2 | Partially Supported | Major | Medium |
| E-01 | Two packets in processed S21 | 1 | Supported |  | High |
| E-02 | Velocities and mode assignment | 2 | Unsupported | Major | Medium |
| E-03 | Modes unambiguously identified | 2 | Unsupported | Critical | Medium |
| E-04 | Agreement with platform dispersion | 2 | Unsupported | Major | Medium |
| E-05 | Delay line with 125 ns delay | 2 | Partially Supported | Major | Medium |
| F-01 | Source harmonics probe the device linearly | 2 | Contradicted | Major | Medium |
| F-02 | Pseudo-S21 agrees with VNA S21 | 2 | Partially Supported | Minor | Medium |
| F-03 | Harmonic agreement identifies true transmission | 2 | Unsupported | Minor | Medium |
| G-01 | First demonstration of nanowire SAW transduction | 2 | Unsupported | Critical | Medium |
| G-02 | Lithographic frequency limit removed | 3 | Contradicted | Critical | High |
| G-03 | Independent tuning for optimization | 3 | Contradicted | Major | Medium |
| G-04 | Emerging class with quantum implications | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [17] Santavicca et al. 2016 | full_text | confirmed |
| C-002 | [27] Zhao et al. 2017 | full_text | confirmed |
| C-003 | [28] Zhu et al. 2019 | full_text | confirmed |
| C-004 | [19] Tabrizian et al. 2009 | abstract | confirmed |
| C-005 | [25] Colombo et al. 2022 | abstract | confirmed |
| C-006 | [22] Guida and Ghosh 2024 | abstract | confirmed |
| C-007 | [15] US20250015780A1 | none | unverified |
| C-008 | Du et al., arXiv:2311.08694 | full_text | confirmed |
| C-009 | US 3,866,154 (dropped) | none | removed |
| C-010 | US 4,434,481 (dropped) | none | removed |

## Appendix C: Limits of this review

- The patent application [15] was not reachable (network policy). [19], [22], [25] were read as abstracts only; arXiv versions of [17], [27], [28] were read in place of the published ones. [29] and the background references were not opened.
- Data are not public. Curves of Figs. 5 and 6 were taken from the vector drawings in the PDF; they are the plotted data, not the raw data. Frequencies in the Fig. 6 data are apparent ones (aliasing and offset depend on processing details not given).
- Dimensions from the SEM images have ±15 to 30 % reading uncertainty. The nanowire width, line impedance and power estimate are this review's estimates.
- Priority ("first") was not established either way.
