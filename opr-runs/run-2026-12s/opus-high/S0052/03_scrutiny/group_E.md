# Phase 3, Group E: Headline interpretation and significance

Passages re-read: abstract (p. 1), introduction (p. 2), conclusion (p. 10). The Phase 4 deep-dive on ref. [12] (Zhao et al. 2020) was written before these verdicts (`04_references/ref_12.md`).

### E-01: First experimental observation

**Claim (verbatim).** "We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer." (Abstract, p. 1)

**Internal evidence.** The priority claim is asserted. The paper's own ref. [12], Zhao et al., "Phonon transport controlled by ferromagnetic resonance" (2020), is cited only for spin pumping "in paramagnetic/ferromagnetic heterostructures" (p. 2) and is not discussed as prior work.

**Literature.** Zhao et al. [C-001], opened in full: a Ni film on 127.86° Y-X LiNbO3 SAW delay lines, Al IDTs, VNA time gating, field swept through the Kittel condition at several SAW harmonics. They report "Notably, peaks for transmission power near the FMR field are also observed … These peaks indicate that the SAW transmission intensity increases near the FMR field", and conclude "This suggests that both attenuation and amplification of the phonon transport is possible due to the magnon-phonon interaction." That is a resonantly enhanced SAW transmission at FMR in a ferromagnetic/piezoelectric bilayer, interpreted as phonon generation by magnetization dynamics, published six years earlier. Gowtham et al. [C-004] (2016) treat the back-action of spin-wave resonance on SAW propagation theoretically.

**Alternatives.** The authors might argue that their effect differs in kind (Co rather than Ni; enhancement relative to a bare substrate). The abstract's claim is not restricted to Co, and Zhao et al. also compare field-dependent transmission at the FMR field.

**Standard practice.** A priority claim normally discusses the closest prior work (P-12, P-14).

**Strongest reading.** The paper reports a field-localized increase in gated SAW-line transmission at the FMR field of a Co film on 128° Y-X LiNbO3 (C-06). Whether this is the first such report for Co was not checked; it is not the first for a ferromagnetic/piezoelectric bilayer.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract; p. 2; ref. [12]; C-001
- **Would settle it:** A discussion of Zhao et al. 2020 stating what, if anything, the present observation adds.
- **Summary:** Zhao et al. 2020, ref. [12] of the paper, already reported SAW transmission increasing near FMR in Ni/LiNbO3.

### E-02: The effect "remains elusive"

**Claim (verbatim).** "Despite these remarkable advances, direct experimental evidence demonstrating resonantly enhanced transport of propagating phonons mediated by magnetization dynamics remains elusive." (p. 2)

**Internal evidence.** Asserted. The next sentences add that the influence of SAW-driven FMR on phonon transport "has not yet been experimentally established".

**Literature.** As for E-01: Zhao et al. [C-001] report transmission peaks near the FMR field and state that "amplification of the phonon transport is possible due to the magnon-phonon interaction"; Weiler et al. [C-003] and Dreher et al. [C-002] established experimentally that SAW-driven FMR modifies SAW transmission (as absorption). The influence of SAW-driven FMR on SAW transport has been studied experimentally since 2011.

**Alternatives.** None.

**Standard practice.** As in E-01.

**Strongest reading.** Resonant enhancement of SAW transmission at FMR is less studied than absorption.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 2; C-001; C-003
- **Would settle it:** Not applicable beyond citing and discussing [12].
- **Summary:** Ref. [12] already reported resonantly increased SAW transmission at FMR; [1], [2] established FMR effects on SAW transport.

### E-03: SAWs excite magnetization dynamics in Co through magnetoelastic coupling

**Claim (verbatim).** "Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling." (Abstract, p. 1)

**Internal evidence.** The evidence is a field-localized feature in gated S21 at the Co FMR field at 3.52 GHz (C-06, D-04). Against the magnetoelastic, acoustic reading: the stated gate cannot contain the acoustic transit (A-05); the stated wavelength does not fit the harmonic frequencies of a Rayleigh wave (A-03); the feature is ≈ 11 Oe wide against an FMR line of ≈ 120 Oe at the same frequency (C-03); no feature appears at the 7th and 9th harmonics although they meet the FMR condition in the scanned windows (D-02); and θ is not stated or varied (A-07).

**Literature.** SAW-driven FMR through magnetoelastic coupling is well established in Ni [C-003], [C-002], [C-001], so the claim is plausible for Co. The accepted test is the field-orientation dependence [C-003], and the drive vanishes at particular angles ([C-002], Eq. (11); [C-001]).

**Alternatives.** Direct electromagnetic FMR of the Co film inside the gate (C-08, C-09); a feature of another origin coinciding at one frequency (C-03). Not excluded.

**Standard practice.** Angle dependence (P-26), time-domain trace and gate (P-24), linewidth comparison (P-27), several frequencies (P-13).

**Strongest reading.** Something tied to the Co film's FMR changes the gated S21 of the device at 3.52 GHz. Acoustic, magnetoelastic excitation is plausible but not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 2(a); Fig. 4; C-003; C-002
- **Would settle it:** The θ dependence of the feature compared with the magnetoelastic driving-field symmetry, with the time-domain trace showing the gate on the acoustic pulse.
- **Summary:** A feature at the Co FMR field is shown; that SAWs excite it magnetoelastically is not tested.

### E-04: Exclusively at the Kittel condition; a fingerprint of magnon–phonon coupling

**Claim (verbatim).** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion, providing a direct experimental fingerprint of resonant magnon–phonon coupling." (Abstract, p. 1)

**Internal evidence.** The single feature in the data lies on the Kittel curve (D-04), so the narrower statement that the enhancement occurs only where the FMR condition is met holds for the data shown. But the FMR condition is also met at the 7th and 9th harmonics in their scanned windows without any feature (D-02, D-03), so coincidence with the Kittel condition at one point is not a fingerprint of magnon–phonon coupling. Electromagnetically driven FMR of the same film coincides with the Kittel condition too (Fig. 2(a); C-09).

**Literature.** The fingerprint used in the field is the field-orientation dependence: "can be used as a fingerprint to distinguish acoustically driven FMR from conventional FMR" [C-003].

**Alternatives.** As in E-03.

**Standard practice.** P-26, P-13.

**Strongest reading.** The one feature observed lies at the Kittel field of the 11th harmonic; it is not observed away from that field.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 2(a)–(b); C-003
- **Would settle it:** Angle dependence of the feature, and its absence or presence at the Kittel points of other harmonics explained.
- **Summary:** The feature lies on the Kittel curve, but so do 7th/9th points with no feature, and EM-driven FMR would coincide too.

### E-05: The comparison shows the enhancement originates solely from phonon–precession interaction

**Claim (verbatim).** "A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession." (Abstract, p. 1)

**Internal evidence.** The comparison is one Co device against one bare device (Fig. 3). It shows the feature needs the Co film (C-05). It does not separate the acoustic route from electromagnetic coupling to the film (C-08, C-09), and the gate does not match the acoustic transit (A-05). "Systematic" amounts to one pair of devices; no repeat, no second film, no angle series (P-20).

**Literature.** [C-003]: orientation dependence is the test that separates acoustic from conventional FMR.

**Alternatives.** Direct EM-driven FMR of the Co film; crosstalk modulated by the film; device-to-device differences (which affect the magnitude of ΔS21, not its field dependence).

**Standard practice.** P-6, P-8, P-25, P-26.

**Strongest reading.** The field-localized feature requires the Co film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; p. 3, 6–7; C-003
- **Would settle it:** The angle dependence of the feature and the time-domain trace with the gate on the acoustic pulse.
- **Summary:** One bare device shows the Co film is needed; it cannot show the coupling is "solely" phonon–precession.

### E-06: An efficient mechanism for transferring energy from magnons to phonons

**Claim (verbatim).** "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons" (Abstract, p. 1)

**Internal evidence.** No energy flow is measured and no efficiency is defined or quantified anywhere in the paper. In the SAW experiment the magnons are excited by the SAW itself; no independent magnon source (e.g. microwave-driven FMR during the SAW measurement) is described, so any energy in the magnetization came from the phonons. The only quantity shown is a ≈ 3.8 dB ΔS21 peak, whose definition and reference are unclear (C-01) and whose acoustic origin is not established (A-05, C-06). The mechanism behind a net increase is unsupported (C-07). The conclusion repeats it as "direct experimental evidence of an efficient magnon-to-phonon energy conversion process" (p. 10).

**Literature.** In SAW-FMR the net energy flow at resonance is from the SAW into the magnetization, observed as absorption [C-003], [C-002]; Zhao et al. [C-001] fit their dips and peaks with a model of "phonon attenuation and generation", in a system where the SAW is the only drive and with no efficiency of magnon-to-phonon transfer given.

**Alternatives.** Not applicable: there is no measurement to explain.

**Standard practice.** An efficiency claim needs a defined efficiency, measured powers (e.g. P_SAW from S11 as in [C-002]) and an independent magnon drive if the direction magnon→phonon is claimed (P-12, P-15).

**Strongest reading.** None: the paper establishes a field-localized feature (C-06), not an energy transfer from magnons to phonons or its efficiency.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-07
- **Basis:** paper: p. 3, 6–10 (no independent magnon drive, no efficiency defined); C-003; C-002
- **Would settle it:** A measurement with magnons driven independently (e.g. microwave FMR) while detecting the acoustic output, with absolute powers and an efficiency.
- **Summary:** No energy transfer from magnons is measured and no efficiency defined; the magnons are driven by the SAW itself.

### E-07: A new strategy for active control of acoustic transport

**Claim (verbatim).** "provide a new strategy for actively controlling coherent acoustic transport in hybrid spintronic, straintronic, and quantum phononic platforms." (Abstract, p. 1)

**Internal evidence.** The data show that a magnetic field near the FMR condition changes the gated transmission of the Co device (C-06). No control speed, contrast or device metric is given.

**Literature.** Field control of SAW transmission through FMR has been shown before ([C-003]: up to ≈ 16 dB attenuation at FMR; [C-001]: dips and peaks), so the strategy is not new.

**Alternatives.** Not applicable.

**Standard practice.** An outlook statement; P-14.

**Strongest reading.** Magnetic-field tuning of SAW-line transmission via FMR, as known, is shown for a Co film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract; p. 10; C-003; C-001
- **Would settle it:** Not applicable; a wording change.
- **Summary:** Field tuning of SAW transmission through FMR is shown but has been shown before; "new" is not supported.

### E-08: Resonant magnon pumping identified as the mechanism

**Claim (verbatim).** "These observations establish that efficient phonon transport enhancement requires resonance matching between the acoustic and magnetic subsystems, thereby identifying resonant magnon pumping as the physical mechanism responsible for the observed increase in phonon transmission." (p. 10)

**Internal evidence.** "Magnon pumping" is never defined or modelled. The requirement of resonance matching rests on the 7th/9th argument, which is contradicted by the paper's own numbers (D-02, D-03, D-06). The mechanism for a net increase is not given (C-07). The feature does sit at the FMR field (D-04).

**Literature.** As in C-07.

**Alternatives.** As in C-07 and E-03.

**Standard practice.** Mechanism claims need a model that predicts sign, magnitude and line shape (P-8, P-12).

**Strongest reading.** The observed feature is associated with the FMR of the Co film. The mechanism is not identified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-07, D-06
- **Basis:** paper: p. 7–10; Fig. 4
- **Would settle it:** A quantitative model of the line shape and sign, tested at several harmonics and field angles.
- **Summary:** The feature is tied to FMR, but "magnon pumping" is undefined and the resonance-matching argument fails at the 7th/9th.

### E-09: Only the harmonic satisfying the FMR condition produces an enhancement

**Claim (verbatim).** "Furthermore, measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon." (Abstract, p. 1)

**Internal evidence.** By the paper's own Kittel parameters all three harmonics measured satisfy the FMR condition within their scanned ranges (7th at 91.5 Oe, 9th at 150.1 Oe, 11th at 221.9 Oe), and Fig. 4 marks the 7th and 9th resonance fields with arrows inside the plotted ranges (D-02, D-03). Only the 11th shows a feature. The statement that the 11th is "the harmonic satisfying the FMR condition", and that this explains the selectivity, is contradicted by Fig. 2(b) and Fig. 4.

**Literature.** Zhao et al. [C-001] observed FMR-related transmission features at several harmonics of one device, each at its Kittel field.

**Alternatives.** A frequency-dependent coupling, angle or passband effect could make the feature appear at the 11th only; none is proposed.

**Standard practice.** P-13, P-17.

**Strongest reading.** Of three harmonics swept through their Kittel fields, only the 11th showed a feature. The frequency selectivity is real in the data; the explanation given for it is contradicted.

The narrower statement removes the reason the abstract gives for the selectivity, which is the claim's content; the claim as written does not stand, so the headline rule makes this Critical.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), p. 4–5; Fig. 4, p. 9; Fig. 1(b)
- **Would settle it:** The authors' computed resonance fields for each harmonic and a mechanism for the absence of features at the 7th and 9th.
- **Summary:** All three harmonics meet the FMR condition in their scanned windows; only one shows a feature.

## Group E summary

- Verdicts: 0 Supported, 5 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
