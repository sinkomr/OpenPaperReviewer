# Group B: Emission symmetries and mechanism identification

### B-01: Pulse at 7 T and at 0 T

**Check.** Fig. 1c shows a 7 T waveform with peak-to-peak about 8.3 (peak +3.9, trough -4.4) and a 0 T waveform with peak-to-peak about 2.7, a ratio of 0.33; Fig. 1d shows the matching spectra. The observation is plain.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Zero-field signal excludes the ordinary Nernst effect

**Claim (verbatim).** "The persistence of THz emission at 0 T excludes the Lorentz-force-driven ordinary Nernst effect as the origin of the zero-field signal, indicating that it stems from spontaneous magnetic order." (p. 2)

**Internal evidence.** The 0 T signal is one third of the 7 T signal (Fig. 1c). In Fig. 2c the zero-field Eodd is about +1.5 on the descending branch and -1.5 on the ascending branch, so the zero-field signal changes sign with field history, as a remanent magnetic state would. This is shown for the easy-plane configuration, where Eeven is at the background level.

**Literature.** In the authors' preprint [32] (C-005) the ordinary photo-Nernst emission of a Pt film collapses at zero field to a negligible background, as expected for a Lorentz-force effect.

**Alternatives.** Zero-field signals that do not reverse with history (window background, transverse thermoelectric, photon drag) are separated by the odd/even decomposition at this orientation. "Spontaneous magnetic order" also covers a net-moment demagnetization emission; that distinction is B-11, not this claim.

**Standard practice.** Field-history dependence at zero field, as done. 

**Strongest reading.** As written, for the easy-plane configuration.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Bare-MgO control

**Claim (verbatim).** "Exciting a bare MgO substrate under identical conditions yields only a weak, field-independent background from the parasitic nonlinear response of the cryostat windows [32]." (p. 2)

**Internal evidence.** The bare-MgO trace appears in Fig. 1c,d at 7 T only. Its peak-to-peak is about 1.7 and it has an echo near 3 ps of about ±1.5. This is about a fifth of the 7 T film signal (8.3) but about 0.6 of the 0 T film signal (2.7). Field independence of the substrate background is not shown by a second field value. The flat Eeven in Fig. 2c (about 0.1) shows that the field-even part of the film signal is small and field independent in that orientation. The suppressed echo in the film traces fits the paper's statement that the metal film attenuates the window background.

**Literature.** [32] (C-005) describes the same zero-field "parasitic emission of the cryostat windows" for a Pt film on MgO.

**Alternatives.** A background that depends on field, for example through the window material.

**Standard practice.** The control at both field values and a cap-only or non-magnetic film control (P-6); the latter would be optional.

**Strongest reading.** A weak substrate-plus-window background exists at 7 T, small compared with the 7 T signal and comparable to the 0 T signal; its field independence is inferred.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-005
- **Would settle it:** the bare-MgO trace at 0 T and at -7 T under the same conditions.

### B-04: Pump polarization

**Check.** In Fig. 1e the LP, LCP and RCP waveforms overlap; the inset shows ten points between 0 and 90 degrees within the marker size (about 4.5). No uncertainty is given and the test is for one orientation (easy plane, 7 T), where the field-even part is negligible. Adequate for the statement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Polarization insensitivity excludes three mechanisms

**Claim (verbatim).** "This polarization insensitivity rules out optical rectification, the photogalvanic effect [33], and the helicity-dependent photon-drag currents reported in Mn3 Sn [24]." (p. 2)

**Internal evidence.** Fig. 1e (B-04).

**Literature.** [24] (C-010) reports in an 80 nm Mn3Sn film photocurrents with helicity-dependent and linear-polarization-dependent parts plus a polarization-independent background, with no dependence on field (tested at ±0.86 mT); it also notes that a bulk photogalvanic effect needs broken inversion symmetry, which Mn3Sn respects. The mechanisms excluded here are those with polarization dependence; the field-odd signal here is polarization-independent. [33] was not opened (C-032).

**Alternatives.** Polarization-independent mechanisms are not addressed by this claim (see B-13).

**Standard practice.** A polarization test, as done.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Field reversal inverts the waveform

**Check.** In Fig. 1f the +7 T and -7 T waveforms are mirror images in both the film-side and substrate-side cases. This establishes that the emission is odd in field, hence magnetic in the sense of depending on field or magnetization. It does not by itself separate a Nernst-type current driven by the octupole from the ordinary Nernst current, magnetic-dipole radiation or a Hall-type contribution; B-13 deals with that.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-07: Sample flipping preserves the polarity

**Check.** In Fig. 1f the film-side and substrate-side pulses at +7 T both start negative and then positive, with peak-to-peak amplitudes within about 10% of each other (read by eye), the substrate-side pulse arriving about 2.5 ps earlier. How the sample was flipped without moving the film position is not described (a requirement stated in [35], C-003).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-08: Flip invariance excludes the cap as the emitter

**Claim (verbatim).** "This invariance excludes interfacial spin-to-charge conversion from the capping layer, as flipping a magnetic/heavy-metal bilayer reverses the spin-current direction and inverts the inverse spin Hall signal [17, 34]." (p. 2)

**Internal evidence.** Fig. 1f (B-07): same polarity and nearly the same amplitude on both pump sides.

**Literature.** [35] (C-003) states that for a bilayer "the THz polarity should be reversed upon flipping the sample", the cited logic. [17] and [34] were not opened (C-030, C-031).

**Alternatives.** A small interfacial contribution would not be excluded; amplitudes equal within about 10% bound it to a small fraction of the total, if the two pump sides are otherwise equivalent.

**Standard practice.** Flip test, as done.

**Strongest reading.** The capping-layer interface is not the dominant source of the emission.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-09: Thin-film heat flow inverts the polarity on flipping

**Check.** [35] (C-003) states that for a film below a critical thickness the temperature gradient "is always pointing away from the FM|substrate interface regardless of the laser pump direction", with MgO given as an example substrate, and that the polarity then reverses on flipping. This agrees with the sentence. The abstract of [36] (C-018) reports a polarity reversal when a SiO2 buffer reverses the gradient. The authors' own Pt data in [32] (5 nm Pt on MgO) reverse on flipping, as expected for a thin film.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-10: The 30 nm film is in the thick-film regime

**Claim (verbatim).** "Since the 30-nm thickness of Mn3 Ga exceeds the typical optical penetration depth of hexagonal Mn3 X metals at 800 nm [37], laser absorption produces a bulk longitudinal temperature gradient … fixed by the pump propagation direction regardless of sample orientation [35]." (p. 2)

**Internal evidence.** The flip data of Fig. 1f (B-07) are the direct evidence: polarity preserved and amplitude nearly equal. No optical constants or penetration depth for Mn3Ga are given.

**Literature.** [37] (C-004) states: "The film thickness of 20 nm is less than the penetration depth (22 nm) of the optical pump". That is a polycrystalline Mn3Sn film, not Mn3Ga, so 30 nm exceeds it by a factor of 1.4. [35] (C-003) finds thick-film behaviour (polarity preserved on flipping) for Fe films of 45-90 nm, with a penetration depth of 17.3 nm, and thin-film behaviour at 19 nm and below; the critical thickness lies between about 1.1 and 2.6 penetration depths, so 1.4 times does not by itself place the film in the thick regime.

**Alternatives.** A mixed regime with a partial interface gradient; the near-equal amplitudes of Fig. 1f limit this.

**Standard practice.** A thickness series, or the film's optical constants (P-26). Not shown.

**Strongest reading.** The flip data show that the gradient is dominated by the pump-fixed absorption profile; the justification through [37] rests on a different material and a marginal ratio.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-11: Demagnetization emission is negligible

**Claim (verbatim).** "magnetic-dipole radiation from ultrafast demagnetization is negligible [38, 39]" (p. 2)

**Internal evidence.** None. The statement rests on the premise of a "tiny net magnetization" (A-11), which itself is not measured for this film. No estimate of the emission expected from the net moment, no comparison with a ferromagnetic reference film, no fluence, thickness or pump-direction test that would separate it is given.

**Literature.** [38] (C-019) is the first report that demagnetization of Ni films emits THz as a magnetic dipole, proportional to d²M/dt²; [39] (C-017) separates demagnetization from the anomalous Hall effect in single Fe films. Both concern ferromagnets (abstracts only) and say nothing about weak-moment antiferromagnets. The abstract of [22] (C-015) says that in Mn3Sn films the THz emission "originates from both magnetic-dipole and superdiffusive transient spin current", and the abstract of [23] (C-016) attributes the stronger field-independent THz fields from the AFM phase of Mn3Ga to "pulsed magnetizations through magnetic dipole transitions". The paper cites [22] and [23] itself. [35] (C-003) says that demagnetization emission "is expected to maintain its sign when the sample is flipped", so the flip test (B-07) does not exclude it.

**Alternatives.** A magnetic-dipole contribution from the net moment (hysteretic, remanent and odd in field, as observed), which would add to a Nernst current with identical symmetry under the tests done here.

**Standard practice.** An estimate of the demagnetization-driven field from the measured moment and its ultrafast change, or a measurement that separates the two (pump-direction reversal, thickness series, reference ferromagnet) (P-8, P-12, P-24). None offered.

**Strongest reading.** A small static net moment is expected to make the demagnetization signal small; "negligible" is asserted.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 2, no estimate or measurement; C-019; C-017; C-015; C-016
- **Would settle it:** the pump-direction reversal at fixed detection for this film, or a time-resolved magneto-optic measurement of the net-moment change under the same fluence.

### B-12: Eq. (1), the form of the octupole-driven Nernst current

**Claim (verbatim).** "The resulting transverse charge current jc (t) follows jc (t) ∝ ∂z T (t) (ẑ × K)." (p. 2, Eq. (1))

**Internal evidence.** A symmetry statement; no derivation or calculation for Mn3Ga.

**Literature.** [3] (C-011): "the AHE in Mn3 Z is characterized with the magnetization of a cluster octupole moment in the same manner as that in bcc Fe characterized with the magnetization of the dipole moment". The anomalous Nernst effect of an in-plane octupole in Mn3Sn [9] (C-001) has the same form as that of a magnetization, so a current perpendicular to both the gradient and the in-plane octupole follows. The form assumes the hexagonal symmetry of the ideal structure and ignores symmetric terms of the Seebeck/Nernst tensors, which the paper itself invokes later for Eeven.

**Alternatives.** Not applicable to a symmetry form.

**Standard practice.** Fine for a symmetry statement.

**Strongest reading.** As written, within hexagonal symmetry (see A-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-13: Symmetries identify a bulk anomalous Nernst current (headline)

**Claim (verbatim).** "Pump-polarization, field-reversal, and sample-flipping symmetries identify a bulk anomalous Nernst current driven by a laser-induced longitudinal thermal gradient." (Abstract; p. 2)

**Internal evidence.** The three tests are shown in Fig. 1e,f and establish, as supported claims (B-04 to B-08, B-10): the emission is odd in field, independent of pump polarization, and unchanged in polarity when the sample is flipped. They separate a magnetic origin from optical nonlinearities and from interfacial spin-to-charge conversion. They do not by themselves identify the anomalous Nernst effect. There is no pump-direction reversal at fixed detection, no fluence series (a single 0.25 mJ/cm² is used; in [32] the Pt signal saturates at 52.5 µJ/cm²), no thickness series, and no independent DC measurement on the film.

**Literature.** [35] (C-003) says that "the current method based on flipping sample ... is insufficient to distinguish the ANE induced THz emission from the other two contributions" (ultrafast demagnetization and the anomalous Hall effect), and that for a thick film the ANE polarity "remains the same upon the sample flipping, but flips its sign when the pump direction is reversed", which it calls "a fingerprint". That test was not made here. [32] (C-005), by the same authors, shows that the ordinary (Lorentz) photo-Nernst effect in a single metal film at 10 K and 7 T is odd in field, polarization-independent and perpendicular to the field, with the same symmetries.

**Alternatives.** (1) Ordinary photo-Nernst current at 7 T: not excluded in the field-linear part (see C-06). (2) Magnetic-dipole demagnetization emission: not excluded (B-11). (3) Anomalous Hall-type contributions: not addressed. (4) A crystal-locked transverse thermoelectric current: shown to exist (C-08), separated only in the field-odd channel.

**Standard practice.** Pump-direction reversal, thickness and fluence series, and DC AHE/ANE on the same film (P-24 to P-26, P-29). None done.

**Strongest reading.** A bulk, thermally driven, transverse current odd in field and independent of pump polarization generates the emission; its identification as the octupole-driven anomalous Nernst effect, as against demagnetization or ordinary Nernst contributions, is not established. The claim depends on B-11, but it fails on its own evidence as well, so it is not listed as blocked.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e,f; p. 2; C-003; C-005; C-015
- **Would settle it:** reversing the pump direction at fixed detection (the fingerprint of [35]), together with a fluence series and a thickness series.

## Group B summary

- Verdicts: 10 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-13 (F-03), B-11 (B-13), B-07 (B-08, B-10)
- Registry changes made in this phase: none
