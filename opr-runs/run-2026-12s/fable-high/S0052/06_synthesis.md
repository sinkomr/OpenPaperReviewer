# Review of "Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer"

| | |
|---|---|
| Paper | arXiv:2609.27101, version v1 (submitted 22 Sep 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-20) |
| Review | standard; 2026-12-20 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that the transmission of a surface-acoustic-wave (SAW) delay line on LiNbO3 carrying a 60 nm Co film rises by about 4 dB in a narrow field interval at the film's ferromagnetic-resonance (FMR) field, at the 11th harmonic (3.52 GHz) only, and reads this as the first observation of energy flowing from magnons to propagating phonons. What holds: the film's FMR follows a Kittel relation between 3.5 and 8 GHz (B-03), a field-dependent increase appears in the bilayer's plotted transmission and not in a bare line (C-01, C-03, C-04), and its maximum sits at the Kittel field for 3.52 GHz. What does not hold: the mechanism. No energy flow is measured, the magnetization has no power source other than the acoustic wave itself, and the theory the paper cites requires the wave to lose power at resonance (E-04, E-05, E-06). The supporting argument from the harmonics fails on the paper's own numbers: its Kittel relation puts the 7th and 9th harmonics in resonance at 91.5 and 150.1 Oe, inside the field ranges plotted for them, where nothing is seen (D-04). The feature is about 10 Oe wide in Fig. 4 and about 75 Oe wide in Fig. 3(a), against a 120 Oe FMR line; the stated time gate closes before the acoustic signal can arrive; and the paper's own reference [12] already reported transmission peaks at the FMR field in Ni/LiNbO3. The single most important reason the headline does not stand is that an increase in a gated |S21| is taken as energy transfer without a power balance or the exclusion of interference and crosstalk.

**In plain language.** The authors send a sound wave along the surface of a crystal, under a thin magnetic film, and find that at one particular magnetic field more signal comes out the far end. They conclude that the film's magnetism is feeding energy into the sound wave. The measurements shown do not establish that: nothing measures where the energy goes, the film has no energy to give except what the sound wave gave it, and several details of the set-up as described cannot all be true at once. Earlier work, which the paper cites, had already studied this kind of device and mostly found that the film takes energy out of the wave.

## 2. What the paper establishes

- **The film's FMR dispersion (B-01, B-03, B-05; B-04 in part).** A single FMR line is seen at 3.52 GHz, and five resonance fields between 3.5 and 8 GHz follow the in-plane Kittel relation to within 2.5% in frequency. With γ fixed at 2.8 GHz/kOe the points give 4πMeff = 6.7 ± 0.2 kG, consistent with the stated 6900 G. A data point sits at 220 Oe and 3.5 GHz, which is where the SAW comparison is made, so that comparison needs no extrapolation.
- **A field-dependent feature that needs the film (C-01, C-03, C-04).** The bilayer's plotted transmission at about 3.5 GHz rises by about 3 dB near 220 Oe and is back at the bare line's level at both ends of the field range; the bare delay line's does not vary, within the ± 1 dB a perspective plot allows. A bare-line control is the right first control, and it shows that the substrate and the set-up without a film are not the origin.
- **Null traces at two other harmonics, over the ranges plotted (D-01, D-02).** The 7th-harmonic trace is flat between 30 and 122 Oe and the 9th between 120 and 200 Oe, to better than 0.1 dB.
- **Position of the feature (part of C-02, C-06, D-03, D-06).** In the one line trace shown, the maximum is at 220.5 ± 1 Oe, and in Fig. 3(a) at about 220 ± 20 Oe; the Kittel field at 3.52 GHz is 221.9 Oe. That coincidence is real in the plotted data.
- **The substrate choice (A-01)** is a standard one.

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence of energy transfer from magnons to phonons, and an energy balance against it (E-04, E-05, E-06, F-06)

The paper's central interpretation is that "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave", which the abstract calls "an efficient mechanism for transferring energy from magnons to propagating phonons" and the conclusion calls "resonant magnon pumping".

- Nothing in the paper measures energy flow. There is no absolute transmission, no reflection coefficient, no absorbed power and no efficiency value. All transmission values are on a normalized positive-dB scale.
- In the paper's own account the precession is driven only by the acoustic wave (p. 7). No other source of power is named. Energy returned by a precession that the wave drives cannot exceed what the wave supplied.
- The size claimed is large. Off resonance the bilayer and the bare line transmit equally (about 8 dB in Figs. 3(a) and 3(b)); on resonance the bilayer is 3.7 dB higher (Fig. 4), a factor of 2.3 in power if ΔS21 is a ratio. The line with the film would deliver more than twice the acoustic power of the line without it.
- The framework the paper cites states the balance the other way: "by energy conservation, the power of the SAW has to be reduced by Im(ΔP) in resonance" [C-002]. The experiments it cites observe attenuation at resonance, in Ni [C-001] and in a Co/Pt film [C-004]. Reference [12] does report transmission peaks in some devices, in normalized power and without a power balance [C-003].
- An increase of |S21| in a passive line has ordinary explanations that involve no gain: interference of the acoustic signal with a second path when the phase shifts at resonance, or a field-dependent electromagnetic path through the film (I-4). None is tested.
- The step from a feature at the Kittel field to magnon pumping as the mechanism (E-06) also relies on the harmonic argument, which fails (I-2).

What would resolve it: a calibrated power balance (|S21| and |S11| for both devices, on and off resonance) in the time-resolved acoustic arrival; or an independent source of magnons, with the acoustic power measured with and without it. These two, with the time-domain data of I-4, are the smallest set that would settle the Critical findings.

### 3.2 Major

#### I-2: The harmonic-selectivity argument is contradicted by the paper's own Kittel relation (D-04, D-05, D-06, D-07)

The paper says that "only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition", and uses the null result at the 7th and 9th harmonics as confirmation.

- The Kittel relation gives a resonance field at every frequency, and the paper says the harmonics were chosen because "they span the frequency range over which the conventional FMR dispersion shown in Fig. 2(b) predicts distinct resonance conditions" (p. 8). With the paper's γ = 2.8 GHz/kOe and 4πMeff = 6.9 kG, H = [−6.9 + √(6.9² + 4(f/2.8)²)] ÷ 2 gives 91.5 Oe at 2.24 GHz (7th), 150.1 Oe at 2.88 GHz (9th) and 221.9 Oe at 3.52 GHz (11th).
- Fig. 4 plots the 7th harmonic from 30 to 122 Oe and the 9th from 120 to 200 Oe. Both resonance fields are inside those ranges, and Fig. 4 itself carries dashed arrows at 92.5 ± 1.5 and 150 ± 1.5 Oe.
- So the condition said to be necessary was met at two further frequencies and produced nothing above 0.1 dB. Within the paper's framework that counts against the Kittel resonance as the cause. In the cited experiments the resonance appears at every harmonic studied [C-001], [C-003].
- The harmonics are plotted over different field ranges. No harmonic other than the 11th is shown at 220 Oe, so Fig. 4 cannot separate a dependence on frequency from a dependence on the field value alone (D-07).
- What remains of the headline statements: only the 11th of three harmonics shows an enhancement (D-05), and the one enhancement lies at its Kittel field (D-06).

A caveat: Fig. 2(b) has no FMR data below 220 Oe. If the Kittel relation fails at lower fields, the paper does not say so, and the lower harmonics' resonance fields would then be unknown, not outside the window.

What would resolve it: all three harmonics over 0 to 300 Oe, and conventional FMR at 2.24 and 2.88 GHz.

#### I-3: The paper's figures disagree on the width of the enhancement, and the narrow peak of Fig. 4 does not match the film's resonance (C-02, C-06, D-03, E-02, E-07)

- In Fig. 4 the enhancement is 10 ± 1.5 Oe wide at half maximum and 17 Oe wide at its base. The film's FMR line at the same frequency is 120 ± 15 Oe wide (read from Fig. 2(a); the paper states no linewidth). Across the base of the peak the film's resonant absorption changes by about 2%, while ΔS21 goes from zero to 3.7 dB and back.
- In the cited work, SAW-driven lines are as wide as the FMR line or wider: about 1.7 times the waveguide-FMR linewidth in [12] [C-003]; equal resonance field and linewidth for the acoustic absorption and the spin-pumping signal in a Co/Pt film [C-004].
- Fig. 3(a), the bilayer map before subtraction, shows the same increase about 75 Oe wide at half maximum (50 to 100 Oe), not 10 Oe. Measured against the flat ridge of the bare line in Fig. 3(b), its crest is at the bare line's level at both ends of the field axis, about 1.5 dB above it at 173 Oe and about 2.2 dB above it at 195 Oe, where Fig. 4 shows 0.0 dB, and about 3 dB above it at its maximum near 220 Oe. Fig. 3(c) also shows a feature elongated in field, and lower than 3.7 dB. Fig. 3 is a perspective plot (± 1 dB, ± 20 Oe), but the disagreement with Fig. 4 exceeds that.
- A width of about 75 Oe would be of the order of the FMR line. The paper's text and Fig. 4 describe a much narrower feature, and no raw trace decides between the two.
- The localization in frequency is the transducer pass band and is the same for the bare line.
- A peak at the FMR field is what any coupling to the film's resonance would give, electromagnetic coupling included, so localization does not make the feature a "fingerprint" of magnon–phonon coupling (E-02, E-07). The tests the cited work uses as the fingerprint, dependence on field angle and shift with frequency [C-001], are absent; the field angle θ is not even stated.
- The result is one trace from one device, with no repeat and no uncertainty.

What stands: an increase near the Kittel field at 3.52 GHz. What would resolve the rest: S21 against field in dB at fixed frequency for both devices, from repeated sweeps over the full range; the feature at more than one frequency; its dependence on field angle.

#### I-4: The time gate and the device description do not fit together, so crosstalk and interference are not excluded (A-05, C-07, E-01, E-03)

- The gate is stated as 145 ns ± 22.5 ns. The delay line is stated as 4.2 mm. The acoustic transit is 820 ns with the velocity implied by the paper's own fundamental and wavelength (5120 m/s) and 1074 ns with the Rayleigh velocity measured on this cut, 3912 m/s [C-003]. The gate closes 650 to 900 ns before the acoustic signal arrives.
- The same gate values are reported in the paper's reference [12] for a 438 μm line, where the transit is 112 ns [C-003].
- Other parts of the description are also inconsistent, at Minor severity on their own: the fundamental at 0.320 GHz does not match λ = 16 μm (A-03), and a 4 mm film cannot be 1 mm from each transducer in a 4.2 mm line (A-04).
- Gating is the only step that separates the acoustic signal from electromagnetic feedthrough. The bare-line control cannot do it for paths that involve the film, because it has no film. A conducting ferromagnetic film 4 mm across lies between the transducers, and its own resonance at 3.52 GHz is at the same Kittel field.
- So "originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession" (E-03) and the exclusion of "instrumental artifacts, electromagnetic crosstalk" (C-07) are not shown. What is shown is that the feature needs the film.
- That SAWs excite magnetization dynamics in such films (E-01) is established in the cited literature; this paper adds no measurement that identifies it in this device.

What would resolve it: the time-domain response of both devices with the gate marked, on and off resonance, with magnitude and phase; a dimensioned micrograph; the value of θ.

#### I-5: The novelty claims are contradicted by work the paper cites (F-01, F-02, F-03)

- The paper says the influence of SAW-driven FMR on phonon transport "has not yet been experimentally established" and that, "Unlike previous studies", it "directly investigates" it.
- Its reference [1] (2011) measured "the SAW magneto-transmission at room temperature as a function of frequency, external magnetic field magnitude, and orientation" in Ni/LiNbO3 [C-001]; [2] (2012) modelled it quantitatively [C-002]; [7] (2012) found resonant SAW absorption in a Co/Pt film [C-004].
- Its reference [12] (2020), titled "Phonon transport controlled by ferromagnetic resonance", states the same aim, "how the propagation of phonons can be modulated via ferromagnetic resonance", and reports transmission increases: "These peaks indicate that the SAW transmission intensity increases near the FMR field" [C-003].
- The paper cites [12] only for "electrical control and detection of magnetization dynamics" and for the dB-to-power conversion.
- What stands of "first" (F-01): a report for a Co/LiNbO3 device. This review did not search for earlier reports in Co films.

What would resolve it: an introduction that states what [1], [2], [7] and [12] measured, and what is different here.

## 4. Minor and cosmetic points

- A-03 (Minor): λ = 16 μm with a fundamental at 0.320 GHz implies 5120 m/s; the Rayleigh velocity on this cut is about 3900 m/s, which gives 0.245 GHz. The spectrum matches a 12 μm period.
- A-04 (Minor): film size, line length and film-to-IDT separation do not add up.
- A-06 (Minor): S21 is plotted on a positive-dB scale (up to +16 dB) with no stated reference, and Fig. 1(b) is not attributed to a device.
- C-05 (Minor): ΔS21 is described as a difference of linear coefficients shown in dB, but its 0 dB baseline is that of a ratio; the formula is needed.
- A-02, B-02 (Minor): the benefit of 600 K deposition and the "relatively narrow" linewidth have no supporting data; no linewidth is stated, and the fit curve named in the caption of Fig. 2(a) is not in the figure.
- B-04 (Minor): 4πMeff has no uncertainty, γ is fixed and not fitted, and [27-30] are not sources for the value.
- F-04 (Minor): "spin pumping reduces damping" is the reverse of what the cited [13] reports [C-007].
- F-07 (Minor): the "new strategy" for control is an outlook with no demonstrated control function.
- F-05 (Cosmetic): [20] is about Rashba–Edelstein magnetoresistance, not the Einstein–de Haas effect [C-010].
- Cosmetic, not tied to a verdict: the vertical axis of Fig. 2(b) is labelled "FMR Signal (a. u.)" but carries frequency; "3th" in Fig. 1(b); [16]/[17] and [23]/[29] are duplicate entries; [8] misspells the first author; [25] has "thin" for "thick" in its title; the title says "Magnon Pumping" while Fig. 4 labels the peak "Phononic Pumping".

## 5. Concerns raised at intake

None: this is a standard review, and no concerns were given.

## 6. References

Eleven of the paper's thirty references were opened. All thirty records exist; three have small errors of form ([8], [23]/[29], [25]).

- [12] Zhao et al. (2020), full text of the preprint [C-003]: does not support the statement it is cited for, and its actual content, SAW transmission controlled by FMR with both dips and peaks at several harmonics, is what the paper says has not been established. Several of the paper's stated settings (gate at 145 ns with 45 ns width; fundamental near 0.32 GHz) coincide with those of this source, where they belong to a 438 μm line with λ = 12 μm.
- [1] Weiler et al. (2011), full text of the preprint [C-001]: supports "phonon-induced ferromagnetic resonance (FMR)" in part; reports resonant attenuation and an angular fingerprint; not a source for phonon pumping or spin currents.
- [2] Dreher et al. (2012), full text of the preprint [C-002]: supports the statement it is cited for; its energy balance runs against the paper's mechanism. An erratum (Phys. Rev. B 98, 099901) exists and could not be opened.
- [7] Weiler et al. (2012), full text of the preprint [C-004]: supports its use; reports resonant SAW absorption in a Co film.
- [4] Gowtham et al. (2016) and [5] Sasaki et al. (2017), abstracts [C-005], [C-006]: support their use.
- [13] Kapelrud and Brataas (2013), abstract [C-007]: contradicts the sentence it is cited for.
- [20] Mendes et al. (2021), abstract [C-010]: does not support the sentence it is cited for.
- [16] Cunha et al. (2015), abstract [C-009]: could not be judged as a source for the Kittel equation from its abstract; its subject is three-magnon dynamics in yttrium iron garnet.
- [28] Mosendz et al. (2010), abstract [C-008]: supports in part (a spin-pumping study; not a source for the Co magnetization).
- [9] Holanda et al. (2021), abstract [C-011]: supports in part.
- Not opened beyond their records: the other nineteen, including [6], [27], [29] and [30].

## 7. Methods

- **Time gating (gap).** The stated gate precedes the acoustic transit of the stated line by 650 to 900 ns.
- **Device description (gap).** Wavelength, fundamental frequency, line length, film size and separation are mutually inconsistent; θ is not given.
- **Controls (partly sound).** The bare-line control is sound for what it can test. The harmonic control is not a control: the lower harmonics are resonant inside their plotted ranges, and the ranges do not overlap at the field of the peak. No angle dependence.
- **Processing (gap).** Normalization and the definition of ΔS21 are not as stated or not stated; no raw traces; the views of the result disagree on its width.
- **Conventional FMR (sound for its use at 3.52 GHz).** The Kittel fit is good and anchored by a data point at 220 Oe; no uncertainties, no linewidth, no data below 3.5 GHz.
- **Consistency between techniques (gap).** Position agrees at one frequency; the width is 10 Oe in Fig. 4, a factor of twelve below the FMR line, and about 75 Oe in Fig. 3(a).
- **Replication and power balance (gap).** One device of each kind, one trace, no uncertainties, no power measurement.
- **Availability (gap).** Data on request only.

## 8. What would settle the open questions

Most decisive first. Items 1 and 2 are the smallest set that would resolve the Critical findings.

1. The time-domain response of S21 for both devices, on and off resonance, with the gate marked, in magnitude and phase: shows whether the field-dependent change sits in the acoustic arrival or in the feedthrough, and whether it is a change of amplitude or of interference.
2. A calibrated power balance, |S21| and |S11| of both devices on and off resonance, or an independent magnon source: shows whether acoustic power is gained.
3. The 7th, 9th and 11th harmonics over one common field range, 0 to 300 Oe, with conventional FMR at 2.24 and 2.88 GHz.
4. The dependence of the feature on the in-plane field angle.
5. Raw S21 against field in dB at fixed frequency for both devices, from repeated up and down sweeps; the formula for ΔS21.
6. The FMR linewidth with its uncertainty, set beside the width of the acoustic feature at more than one frequency.
7. A dimensioned micrograph of the device and the measured acoustic delay.
8. A comparison with references [1], [2], [7] and [12].

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: first observation of resonantly enhanced phonon transport by magnon pumping | established in part |
| E-01: SAWs resonantly excite magnetization dynamics in the Co film | established in part |
| D-06: enhancement occurs exclusively at the Kittel FMR condition | established in part |
| E-02: a direct fingerprint of resonant magnon–phonon coupling | established in part |
| E-03: enhancement originates solely from phonon–precession interaction | established in part |
| D-05: only the harmonic satisfying the FMR condition is enhanced | established in part |
| E-05: an efficient mechanism for transferring energy from magnons to phonons | not established |
| C-06: a highly localized enhancement at the FMR condition | established in part |
| D-03: the 11th harmonic shows a localized enhancement at the Kittel field | established in part |
| B-03: FMR data described by the Kittel equation | established |
| E-06: resonant magnon pumping identified as the mechanism | not established |

For each claim "established in part", the part that stands is stated in its block and, in brief: F-01, a report for Co/LiNbO3, not a first; E-01, the effect is established elsewhere, not shown here; D-06, E-02, one coincidence with the Kittel field at one frequency; E-03, the film is needed; D-05, only the 11th of three harmonics shows it; C-06, D-03, an increase near the Kittel field, with its localization not established.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 128° Y-X LiNbO3 chosen for coupling, low loss, Rayleigh waves | 1 | Supported | — | Medium |
| A-02 | 600 K deposition gives narrower FMR lines | 1 | Unsupported | Minor | High |
| A-03 | λSAW = 16 μm from 2(w+g) | 1 | Contradicted | Minor | High |
| A-04 | 4.2 mm delay line, film 1 mm from IDTs | 1 | Contradicted | Minor | High |
| A-05 | Gate at 145 ns, 45 ns wide, isolates the acoustic signal | 1 | Contradicted | Major | High |
| A-06 | Spectrum shows odd harmonics of the IDTs | 1 | Partially Supported | Minor | High |
| B-01 | A single FMR peak, no secondary modes | 1 | Supported | — | Medium |
| B-02 | Narrow linewidth confirms film quality | 1 | Unsupported | Minor | High |
| B-03 | FMR data described by the Kittel equation | 1 | Supported | — | High |
| B-04 | γ fixed at 2.8 GHz/kOe; 4πMeff = 6900 G | 1 | Partially Supported | Minor | High |
| B-05 | Resonance is the uniform mode | 1 | Supported | — | Medium |
| C-01 | Field-dependent modulation in the bilayer | 2 | Supported | — | Medium |
| C-02 | Agreement with Kittel curve shows resonant magnetization dynamics | 2 | Partially Supported | Major | Medium |
| C-03 | No field dependence in the bare line | 1 | Supported | — | Medium |
| C-04 | Substrate does not produce the effect; the film does | 2 | Supported | — | Medium |
| C-05 | ΔS21 is a difference of linear transmission coefficients | 1 | Contradicted | Minor | Medium |
| C-06 | Highly localized enhancement at the FMR condition | 2 | Partially Supported | Major | Medium |
| C-07 | Artefacts, crosstalk and substrate excluded | 2 | Partially Supported | Major | High |
| D-01 | 7th harmonic: no change | 1 | Supported | — | High |
| D-02 | 9th harmonic: no peak | 1 | Supported | — | High |
| D-03 | 11th harmonic: localized enhancement at the Kittel field | 2 | Partially Supported | Major | Medium |
| D-04 | Only the 11th harmonic intersects the resonance curve | 1 | Contradicted | Major | High |
| D-05 | Only the harmonic satisfying the FMR condition is enhanced | 2 | Partially Supported | Major | High |
| D-06 | Enhancement exclusively at the Kittel condition | 2 | Partially Supported | Major | Medium |
| D-07 | Selectivity rules out a trivial field dependence | 2 | Unsupported | Major | High |
| E-01 | SAWs resonantly excite magnetization dynamics in the Co film | 2 | Partially Supported | Major | Medium |
| E-02 | Direct fingerprint of resonant magnon–phonon coupling | 3 | Partially Supported | Major | Medium |
| E-03 | Enhancement originates solely from phonon–precession interaction | 3 | Partially Supported | Major | High |
| E-04 | Precession returns energy to the wave, raising transmission | 3 | Unsupported | Critical | High |
| E-05 | Efficient mechanism for magnon-to-phonon energy transfer | 3 | Unsupported | Critical | High |
| E-06 | Resonant magnon pumping identified as the mechanism | 3 | Unsupported | Critical | High |
| E-07 | Localization is a signature of resonant energy transfer | 2 | Unsupported | Major | High |
| F-01 | First observation of resonantly enhanced phonon transport | 3 | Partially Supported | Major | High |
| F-02 | Influence of SAW-driven FMR on phonon transport not yet established | 2 | Contradicted | Major | High |
| F-03 | Unlike previous studies, directly investigates phonon transport | 2 | Contradicted | Major | High |
| F-04 | Spin pumping reduces damping [13–15] | 1 | Contradicted | Minor | Medium |
| F-05 | Einstein–de Haas effect, citing [20] | 1 | Unsupported | Cosmetic | Medium |
| F-06 | New paradigm; direct evidence of efficient conversion | 3 | Unsupported | Major | High |
| F-07 | New strategy for controlling acoustic transport | 2 | Unsupported | Minor | Medium |

Counts: 9 Supported, 12 Partially Supported, 10 Unsupported, 8 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Weiler et al., Elastically Driven Ferromagnetic Resonance in Nickel Thin Films, Phys. Rev. Lett. 106, 117601 (2011); read as arXiv:1009.5798 (paper's ref. [1]) | full_text | confirmed |
| C-002 | L. Dreher et al., Surface acoustic wave driven ferromagnetic resonance in nickel thin films: Theory and experiment, Phys. Rev. B 86, 134415 (2012); read as arXiv:1208.0001 (ref. [2]) | full_text | confirmed |
| C-003 | C. Zhao et al., Phonon Transport Controlled by Ferromagnetic Resonance, Phys. Rev. Applied 13, 054032 (2020); read as arXiv:1910.08148 (ref. [12]) | full_text | confirmed |
| C-004 | M. Weiler et al., Spin Pumping with Coherent Elastic Waves, Phys. Rev. Lett. 108, 176601 (2012); read as arXiv:1110.1187 (ref. [7]) | full_text | confirmed |
| C-005 | P. G. Gowtham et al., Mechanical back-action of a spin-wave resonance in a magnetoelastic thin film on a surface acoustic wave, Phys. Rev. B 94, 014436 (2016); arXiv:1605.09475 (ref. [4]) | abstract | confirmed |
| C-006 | R. Sasaki et al., Nonreciprocal propagation of surface acoustic wave in Ni/LiNbO3, Phys. Rev. B 95, 020407(R) (2017); arXiv:1605.04058 (ref. [5]) | abstract | confirmed |
| C-007 | A. Kapelrud and A. Brataas, Spin Pumping and Enhanced Gilbert Damping in Thin Magnetic Insulator Films, Phys. Rev. Lett. 111, 097602 (2013); arXiv:1303.4922 (ref. [13]) | abstract | confirmed |
| C-008 | O. Mosendz et al., Quantifying Spin Hall Angles from Spin Pumping: Experiments and Theory, Phys. Rev. Lett. 104, 046601 (2010); arXiv:0911.2725 (ref. [28]) | abstract | confirmed |
| C-009 | R. O. Cunha et al., Nonlinear dynamics of three-magnon process driven by ferromagnetic resonance in yttrium iron garnet, Appl. Phys. Lett. 106, 192403 (2015) (refs. [16], [17]) | abstract | confirmed |
| C-010 | J. B. S. Mendes et al., Rashba-Edelstein magnetoresistance in two-dimensional materials at room temperature, Phys. Rev. B 104, 014408 (2021) (ref. [20]) | abstract | confirmed |
| C-011 | J. Holanda et al., Evidence of phonon pumping by magnonic spin currents, Appl. Phys. Lett. 118, 022409 (2021) (ref. [9]) | abstract | confirmed |

## Appendix C: Limits of this review

- The four sources read in full were read as arXiv preprints, not as the published versions; differences between the two were not checked. For [2] an erratum exists (Phys. Rev. B 98, 099901 (2018)) whose text could not be opened; the review uses that source only for its general energy-balance statement and its experimental description.
- Seven sources were read as abstracts only ([4], [5], [9], [13], [16], [20], [28]). Nineteen of the paper's references were checked as bibliographic records only.
- Values from Fig. 3 were read from perspective plots and carry about ± 1 dB and ± 20 Oe. The comparison of Fig. 3(a) with Fig. 4 rests on those readings. Heights on the ridge of Fig. 3(a) were measured against the flat ridge of Fig. 3(b), to allow for the perspective; a first reading that did not was corrected in verification.
- The benchmark for checklist item P-28 (what a broadband FMR fit should report) is the review's own judgement, with no source opened for it.
- The review did not evaluate finite-wavevector (spin-wave) corrections to the resonance condition of a SAW-driven film, or the expected harmonic content of the transducers.
- No search was made for earlier reports of enhanced SAW transmission in Co films, so the narrower form of the priority claim (F-01) is not confirmed either way.
- No raw data were available: the paper offers data on request only, and the run was automated.
- The intake question was not asked, because the run was automated; the review is a standard one.
- No person has checked this review.
