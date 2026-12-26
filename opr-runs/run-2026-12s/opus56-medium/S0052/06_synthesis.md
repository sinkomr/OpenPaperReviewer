# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that microwave transmission through a LiNbO3 surface-acoustic-wave (SAW) delay line with a 60 nm Co film rises by about 4 dB at 3.52 GHz when the field reaches the film's ferromagnetic resonance (FMR) near 220 Oe. It reads this as energy pumped from magnons into the acoustic wave, seen for the first time. What holds is an independent FMR measurement with a sound Kittel fit, a clean bare-substrate control, and a transmission maximum at the FMR field at that one frequency. What does not hold is most of what is built on it. The most important reason is the paper's own test of selectivity: its Kittel fit puts the 7th and 9th harmonics at resonance at 92 and 150 Oe, inside the sweeps of Fig. 4, and neither shows any enhancement. In addition, a net gain in a device driven only by the SAW has no energy source, reference [12] reported transmission peaks near FMR in Ni/LiNbO3 in 2020, and the stated time gate closes long before a surface wave could cross the stated 4.2 mm.

**In plain language.** A sound-like ripple was sent across a crystal carrying a thin cobalt layer, and the signal grew stronger at one magnetic field. The authors say the magnet handed energy to the ripple. But the magnet had no energy except what the ripple gave it, and the same test at two other frequencies, where the magnet should also have responded, showed nothing. The timing used to pick out the ripple also does not match the time it needs to cross the device as described.

## 2. What the paper establishes

- The Co film has a single FMR line, at 220 Oe for 3.52 GHz (B-01), and its resonance fields from 3.5 to 8 GHz follow the Kittel equation (B-03).
- The IDTs give clear odd harmonics up to the 11th (A-04), on a standard SAW substrate (A-05).
- A bare LiNbO3 device shows no field dependence at the 11th harmonic (C-01). This needed control excludes a field response of the substrate and the set-up.
- At 3.52 GHz the maximum of S21 in the Co device falls at the FMR field measured separately, within about 2 Oe (C-04).
- The 7th harmonic shows no change from 30 to 120 Oe (C-05).

Together: the Co film causes a field-dependent rise of the gated S21 at 3.52 GHz, largest at its FMR field.

## 3. Main problems

### 3.1 Critical

#### I-1: The harmonics said to be off resonance are on resonance (C-06, C-07, C-08, D-05)

The paper says that only the 11th harmonic meets the FMR condition and uses the flat 7th and 9th harmonic traces as proof of selectivity (Abstract; p. 9). With its own parameters (p. 5, γ = 2.8 GHz/kOe, 4πMeff = 6900 G) the resonance fields are 92 Oe at 2.25 GHz (7th), 150 Oe at 2.88 GHz (9th) and 222 Oe at 3.52 GHz (11th). Fig. 4 sweeps the 7th from 30 to 120 Oe and the 9th from 120 to 200 Oe, and its arrows for them stand at 92 and 150 Oe. All three meet the condition; one shows a peak of 3.8 dB, two show less than 0.1 dB. The statement that the lower harmonics lie outside resonance (C-08) and the abstract's selectivity claim (C-06) are therefore contradicted. Weaker coupling at lower frequency or an unsaturated film at low field might explain the nulls, but the paper offers neither; its stated reason is that resonance is not reached. What survives of C-07 and of the rule that both conditions are needed (D-05) is the 11th harmonic alone: there the enhancement is largest at the FMR field and vanishes away from it. Resolution: sweep all harmonics over 0 to 300 Oe, mark the Kittel field of each, and explain the two nulls.

#### I-2: No energy source for the claimed gain (D-02, D-04)

The paper describes FMR driven by the SAW and no other excitation (pp. 3, 7). Energy in the precession then came from the wave, and handing part of it back cannot make the wave stronger than it was. Fig. 4 shows +3.8 dB, 2.4 times the power of the device without Co, while off resonance the two devices agree within 0.1 dB, so no film loss is visible that resonance could remove. Theory and experiment on SAW-driven FMR find attenuation [C-002, C-005]. Phonon pumping that adds power uses an external microwave drive [C-008]. Transmission peaks near FMR have been seen before [C-001], so the observation may be real; interference with crosstalk or a change in transducer matching could produce it without gain. No efficiency is given for the "efficient" conversion (D-04). Resolution: calibrated S21, S11 and S22 on and off resonance.

#### I-3: Not the first observation (E-01, E-02)

Reference [12] measured SAW transmission through a Ni film on the same cut of LiNbO3. It states that "peaks for transmission power near the FMR field are also observed" and explains its data by "both phonon attenuation and generation" [C-001]. The paper cites [12] for spin pumping (p. 2) and in a range for a unit conversion (p. 6), and never mentions this result. Its statement that the influence of SAW-driven FMR on acoustic transport "has not yet been experimentally established" (p. 2) is also contradicted by [2] and [5] [C-002, C-007]. Resolution: drop the priority claim and compare with [12]. A claim limited to Co would need its own literature comparison; the paper gives none.

### 3.2 Major

#### I-4: The gated signal may not be the surface wave (A-02, A-03, D-01, D-03)

At the Rayleigh velocity of 3996 m/s [C-003] a wave needs 1.05 μs to cross the stated 4.2 mm. The gate passes 122.5 to 167.5 ns (p. 3). The stated 16 μm wavelength also disagrees with the spectrum: it predicts a fundamental at 0.25 GHz, and Fig. 1(b) shows 0.32 GHz, which fits about 12.5 μm. The gate and the frequencies would suit a much shorter device with a 12 μm wavelength, like the one in [12], which used the same gate settings on a 438 μm line [C-001]. Some of the stated values must be wrong. Until this is settled, crosstalk altered by FMR in the Co film is not excluded: it too would be absent without Co and peak at FMR. The bare-substrate comparison cannot rule it out (D-03), so it does not show that the enhancement comes "solely" from the phonon–magnetization interaction (D-01). The angle between field and wave vector, whose variation would test this, is never stated. Resolution: the ungated time-domain trace, the device layout, and an angle sweep.

#### I-5: The size of the resonance window differs between figures (C-03, E-03)

The same 11th-harmonic resonance is 72 ± 15 Oe wide at half height in Fig. 3(a) and 9.6 ± 1 Oe wide in Fig. 4. The conventional FMR line in Fig. 2(a) is about 120 Oe wide. Subtracting a flat reference cannot narrow a peak, the differential map in Fig. 3(c) is itself broad, and the peak in Fig. 4 drops to zero without tails. A rise near 220 Oe stands; "highly localized" does not. The proposed use for active control (E-03) rests on this one device at one frequency, and control of SAWs through FMR was shown before [C-001, C-002]. Resolution: raw field sweeps with repeats on more than one device.

## 4. Minor and cosmetic points

- A-01: a 4 mm film with 1 mm gaps on each side does not fit in 4.2 mm.
- A-06: the geometry is said to maximize the coupling, but θ is never given.
- B-02: the "relatively narrow" linewidth is not quoted; it is about 120 Oe in Fig. 2(a).
- B-04: 4πMeff = 6900 G has no uncertainty and is about a third of the value for Co used in [C-004]; this is not discussed.
- B-05: 6900 G is a fit result in the text and a cited value in the caption of Fig. 2.
- B-06: the benefit of deposition at 600 K is asserted without a comparison film.
- C-02: a linear difference that is zero off resonance cannot be plotted at 0 dB; Fig. 4 appears to show a ratio in dB.
- E-04: the outlook names six uses and no testable requirement for any.
- E-05: [20], cited for the Einstein–de Haas effect, is by its title about magnetoresistance.
- Presentation: S21 values up to +16 dB need a stated reference (Fig. 1(b)); the fit curve in Fig. 2(a) is missing; the vertical axis of Fig. 2(b) is mislabelled; [16] and [17], and [23] and [29], are the same papers.

## 6. References

- [12] does not support the sentence it is attached to and contradicts the priority claim [C-001].
- [2], [4] and [5] support their use as background on SAW-driven FMR; the paper does not say that they find attenuation or absorption [C-002, C-005, C-007].
- [28] does not support 4πMeff = 6900 G for Co; it concerns permalloy [C-006].
- [18], [20] and [27] were confirmed as records only; their titles do not fit the sentences that cite them.

## 7. Methods

- Sound: the independent FMR reference and the bare-substrate control (Topics 2, 5).
- Gaps: identification of the acoustic signal (Topic 1), the harmonic test (Topic 3), the processing of ΔS21 (Topic 4), energy balance (Topic 6), and replication and uncertainty (Topic 7).

## 8. What would settle the open questions

Smallest set for the Critical findings: 1, 2 and 3.

1. Field sweeps of all three harmonics over 0 to 300 Oe with the Kittel field of each marked (I-1).
2. Calibrated S21, S11 and S22 on and off resonance, giving the acoustic power balance (I-2).
3. A comparison with the transmission peaks in Fig. 3 of [12] (I-3).
4. The ungated time-domain S21 with the gate drawn on it, and the device layout (I-4).
5. ΔS21 at resonance against the angle θ from 0° to 90° (I-4).
6. Raw 3.52 GHz field sweeps for both devices, with repeats and a second pair of devices (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: First observation | contradicted |
| C-07: Enhancement occurs exclusively at FMR | established in part |
| C-03: Localized enhancement at resonance | established in part |
| C-06: Only the harmonic at FMR is enhanced | contradicted |
| D-01: Enhancement solely from the phonon–magnetization interaction | established in part |
| D-02: Magnetization returns energy to the wave | not established |
| D-04: Efficient magnon-to-phonon conversion | not established |
| E-03: New strategy for active control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Delay-line geometry | 1 | Contradicted | Minor | High |
| A-02 | Acoustic wavelength | 1 | Contradicted | Major | High |
| A-03 | Time gate isolates the acoustic signal | 2 | Contradicted | Major | High |
| A-04 | Odd harmonics | 1 | Supported | none | High |
| A-05 | Choice of substrate | 1 | Supported | none | Medium |
| A-06 | Field geometry maximizes the coupling | 2 | Unsupported | Minor | High |
| B-01 | Single resonance | 1 | Supported | none | High |
| B-02 | Linewidth and film quality | 1 | Unsupported | Minor | Medium |
| B-03 | Kittel fit | 1 | Supported | none | High |
| B-04 | Effective magnetization | 1 | Partially Supported | Minor | Medium |
| B-05 | Source of the magnetization value | 1 | Unsupported | Cosmetic | Medium |
| B-06 | Effect of the deposition temperature | 1 | Unsupported | Minor | High |
| C-01 | Bare substrate shows no field dependence | 1 | Supported | none | High |
| C-02 | How the differential map was made | 1 | Contradicted | Minor | High |
| C-03 | Localized enhancement at resonance | 2 | Partially Supported | Major | Medium |
| C-04 | Peak field equals the FMR field | 2 | Supported | none | Medium |
| C-05 | No enhancement at the 7th harmonic | 1 | Supported | none | High |
| C-06 | Only the harmonic at FMR is enhanced | 2 | Contradicted | Critical | High |
| C-07 | Enhancement occurs exclusively at FMR | 2 | Partially Supported | Major | High |
| C-08 | Lower harmonics lie outside resonance | 2 | Contradicted | Major | High |
| D-01 | Enhancement solely from the phonon–magnetization interaction | 3 | Partially Supported | Major | High |
| D-02 | Magnetization returns energy to the wave | 3 | Unsupported | Critical | High |
| D-03 | Artifacts and crosstalk excluded | 2 | Partially Supported | Major | High |
| D-04 | Efficient magnon-to-phonon conversion | 3 | Unsupported | Critical | High |
| D-05 | Both conditions are required | 2 | Partially Supported | Major | Medium |
| E-01 | First observation | 3 | Contradicted | Critical | High |
| E-02 | Influence of SAW-driven FMR not yet established | 2 | Contradicted | Major | High |
| E-03 | New strategy for active control | 2 | Partially Supported | Major | Medium |
| E-04 | Possible applications | 1 | Unsupported | Minor | High |
| E-05 | Einstein–de Haas citation | 1 | Partially Supported | Cosmetic | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Zhao et al., Phonon Transport Controlled by Ferromagnetic Resonance, Phys. Rev. Applied 13, 054032 (2020) | full_text | confirmed |
| C-002 | L. Dreher et al., Surface acoustic wave driven ferromagnetic resonance in nickel thin films: Theory and experiment, Phys. Rev. B 86, 134415 (2012) | full_text | confirmed |
| C-003 | T. Kawada et al., Model calculations of the strains associated with surface acoustic waves, arXiv:2504.12752 (2025) | full_text | confirmed |
| C-004 | M. Rovirola et al., Study of the magnetoelastic effect in nickel and cobalt thin films at GHz range using X-ray microscopy, arXiv:2312.15269 (2023) | full_text | confirmed |
| C-005 | P. G. Gowtham et al., Mechanical back-action of a spin-wave resonance in a magnetoelastic thin film on a surface acoustic wave, Phys. Rev. B 94, 014436 (2016) | full_text | confirmed |
| C-006 | O. Mosendz et al., Quantifying Spin Hall Angles from Spin Pumping: Experiments and Theory, Phys. Rev. Lett. 104, 046601 (2010) | full_text | confirmed |
| C-007 | R. Sasaki et al., Nonreciprocal propagation of surface acoustic wave in Ni/LiNbO3, Phys. Rev. B 95, 020407(R) (2017) | full_text | confirmed |
| C-008 | X. Zhang et al., Unidirectional Pumping of Phonons by Magnetization Dynamics, arXiv:2003.02519 (2020) | full_text | confirmed |
| C-009 | J. B. S. Mendes et al., Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) | metadata | unverified |
| C-010 | J. Holanda et al., Effective surface anisotropy in polycrystalline ferromagnetic nanowires, J. Alloys Compd. 617, 639 (2014) | metadata | unverified |
| C-011 | R. McCurrie, Permanent Magnet Properties of Platinum-Cobalt Alloys, Nature 216, 149 (1967) | metadata | unverified |

## Appendix C: Limits of this review

- Values were read from embedded figure images of limited resolution. Fields read from the 3D plots of Fig. 3 carry about ± 10 to 15 Oe.
- The published versions of [2], [4], [5], [12] and [28] were not compared with the arXiv versions that were read.
- [18], [20] and [27] were confirmed as records only (C-009, C-010, C-011). Only the cosmetic points B-05 and E-05 touch on them.
- References [1], [3], [6] to [11], [13] to [17], [19], [21] to [26], [29] and [30] were not read.
- The raw data are not public, so the width and processing of Fig. 4 could not be checked.
