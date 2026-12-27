# Group E: Origin of the effect and the energy-transfer claims

### E-01: Localization excludes electromagnetic coupling

**Claim (verbatim).** "Such localization is a characteristic signature of resonant energy transfer and would not be expected from purely electromagnetic coupling or instrumental artifacts."

**Internal evidence.** The paper's own Fig. 2a is a resonance of the same film, localized in field (≈220 Oe) at the same frequency (3.52 GHz), and it is measured by electromagnetic excitation ("microwave excitation", p. 4). A film driven by the microwave fields of the IDTs, or of the VNA's feedthrough, would resonate at the same field with the same localization, and its precession would re-radiate into the receiving IDT. So localization in field and frequency at the Kittel condition does not separate acoustic from electromagnetic FMR coupling; it is expected for both.

**Literature.** [C-001] treats electromagnetic crosstalk as a signal that must be removed by time-gating and uses the field-angle dependence as the fingerprint separating acoustic from conventional FMR: "the characteristic dependence on the orientation of the external static magnetic field can be used as a fingerprint to distinguish acoustically driven FMR from conventional FMR." The present paper shows no angle dependence.

**Alternatives.** Electromagnetic FMR coupling between the transducers via the film; interference of a magnetically modulated electromagnetic path with the gated acoustic pulse (made likely if the gate is not on the acoustic arrival, A-05).

**Standard practice.** Field-angle dependence (P-23), time-domain evidence (P-24).

**Strongest reading.** A localized, FMR-coincident feature is evidence of coupling to the film's resonance; it does not tell the channel.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 2a, p. 8; C-001
- **Would settle it:** field-angle dependence of the peak (zero at θ = 0° and 90° if acoustic) plus the time-domain trace.
- **Summary:** The paper's own electromagnetic FMR (Fig. 2a) is equally localized at the same field.

### E-02: Bare-substrate control excludes artifacts and crosstalk

**Claim (verbatim).** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate."

**Internal evidence.** The reference device lacks the Co film, so it also lacks any electromagnetic channel that involves the film's own resonance. It therefore excludes substrate effects and field-dependent instrument drift (C-02, C-03), but it cannot exclude film-mediated electromagnetic coupling, which is the competing explanation. A control that would: the same film on a non-piezoelectric substrate, a device with the SAW path blocked, or a rotation of H to θ = 0° and 90°.

**Literature.** [C-001], as in E-01.

**Alternatives.** Film-mediated electromagnetic coupling; a film-induced change of the SAW path (mass loading, short-circuiting) that differs between devices but is field independent (not an issue, since it gives no field-dependent peak).

**Standard practice.** P-10, P-11, P-23.

**Strongest reading.** The substrate and a Co-free device are excluded as the source.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-05
- **Basis:** paper: p. 6–7, Fig. 3; C-001
- **Would settle it:** the angle dependence and a Co/non-piezoelectric-substrate control.
- **Summary:** A Co-free control cannot exclude electromagnetic coupling that runs through the Co film.

### E-03: SAW strain drives FMR

**Check.** That SAW strain excites FMR in a ferromagnetic film on LiNbO3 by magnetoelastic coupling is established in [1] (C-001, opened): the SAW transmission of a Ni/LiNbO3 device shows "field-symmetric absorption dips" at FMR. For this Co device the paper offers no direct test (no angle dependence, no phase), and "efficiently" is not quantified. The general mechanism is supported; its operation here is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: p. 7
- **Would settle it:** the angle dependence, which [C-001] states as the fingerprint.
- **Summary:** Established for Ni/LiNbO3 [1]; not tested for this Co device.

### E-04: Magnetization transfers energy back to the SAW

**Claim (verbatim).** "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave, producing a measurable enhancement of the transmitted phonon intensity."

**Internal evidence.** The only drive of the magnetization is the SAW itself (and any stray microwave field). The paper shows amplitude only, never the phase arg(S21), and does not show an energy balance. Fig. 3a shows the bilayer ridge rising from ≈10.5 dB off resonance to ≈12 ± 1 dB on resonance, while the bare device sits at 10.4 dB, so at resonance the bilayer transmits more than the same line without the film.

**Calculation (derivation, assumptions stated).** For a linear, passive magnetoelastic film with a single acoustic path, the power taken by the magnetization is P = ½ ω Im χ |h|² ≥ 0 because Im χ ≥ 0 under Gilbert damping, so the net SAW transmission at resonance cannot exceed its off-resonance value: T_res ≤ T_off. The reported T_res > T_off therefore needs either gain (an external drive of the magnetization, which the paper does not have), or a second path interfering with the acoustic one (electromagnetic feedthrough, triple transit, A-05), whose interference with a phase-shifted acoustic signal can raise or lower |S21|. The sensitivity: the argument holds if the system is linear and the film's response is the only change; in nonlinear regimes (parametric pumping) it would not, but no power dependence is shown.

**Literature.** [C-001]: "In resonance, the SAW transmission is attenuated" (Fig. 3 caption); it reports no transmission increase. [C-002] (opened again in Phase 7) reports both: strong absorption dips at FMR ("the phonons could be absorbed strongly") and, at θ = 60° only, transmission peaks near or above the FMR field ("peaks indicate that the SAW transmission intensity increases near the FMR field"), which it models with a phonon-generation term from magnon-phonon interconversion. So a transmission increase at FMR is not unprecedented, and the passivity argument above rests on assumptions that [C-002]'s model does not share; the review does not rest the verdict on the sign.

**Alternatives.** Interference with a second path (above); a change of the film's boundary conditions on the SAW with field (not shown); real gain.

**Standard practice.** Phase of S21 and power dependence (P-25); angle dependence (P-23).

**Strongest reading.** A positive field-dependent change of gated |S21| at the Kittel field is observed; a mechanism by which magnons return energy to the SAW is not shown, and [C-001] reports attenuation only, while [C-002] reports both dips and peaks, which the paper does not discuss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: p. 7, Fig. 3a, Fig. 4; C-001; C-002
- **Would settle it:** complex S21 (amplitude and phase) vs field, power dependence, angle dependence and time-domain trace.
- **Summary:** The data show a transmission rise at FMR with no phase or energy balance; [1] reports attenuation, [12] dips and peaks.

### E-05: Enhancement originates solely from phonon–magnetization interaction

**Claim (verbatim).** "demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession."

**Internal evidence.** What is shown: (i) a field-dependent peak in the gated S21 of the Co device and not of the bare device, at 220 Oe for 3.52 GHz (Figs. 3, 4), which matches the Kittel field to within 2 Oe (D-02). What is not shown or is inconsistent: (a) the acoustic nature of the signal. The gate (A-05) cannot contain the acoustic pulse of the stated line, no time trace is shown, the mode velocity is 5.1 km/s (A-04), and no angle dependence is given although θ is never specified (p. 3). (b) Width. The FMR line is about 130 ± 30 Oe wide (B-02), the peak about 12 ± 3 Oe, a ratio of about 10 (6–17). A magnetoelastically driven resonance of the same film should have the film's linewidth; [C-001] attributes its attenuation maxima to FMR with the same field behaviour, and [C-002] reports SAW-driven dips about 1.7 times broader than the conventional FMR linewidth of the same film (325 and 500 Oe against 185 and 291 Oe), not narrower. A feature ten times narrower than the film's own resonance is not explained. (c) Selectivity. D-03/D-04: the 7th and 9th harmonics, resonant by the paper's parameters, show nothing. (d) Sign. [C-001] reports attenuation only and [C-002] dips and peaks (E-04); the paper does not discuss either. (e) Alternatives. Electromagnetic FMR coupling is not excluded (E-01, E-02), and "solely" is therefore not supportable.

**Literature.** C-001, C-002 as above.

**Alternatives.** Film-mediated electromagnetic coupling or interference of such a path with the gated acoustic signal; a magnetically sensitive transducer or contact effect; a gate that selects a path other than the acoustic one.

**Standard practice.** Angle dependence, time-domain trace, phase, power dependence, repeat devices (P-19, P-23–P-25, P-27).

**Strongest reading.** In one Co/LiNbO3 device, the gated 3.52 GHz transmission shows a narrow positive peak at the film's Kittel field; its acoustic origin and mechanism are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05, D-04, E-04
- **Basis:** paper: Abstract, p. 3, 7, 9, Figs. 2a, 3, 4; C-001; C-002
- **Would settle it:** the time-domain trace with the acoustic pulse inside the gate together with the angle dependence at the 11th harmonic.
- **Summary:** A narrow peak at the Kittel field is shown; acoustic origin, width, sign and selectivity are unresolved.

### E-06: Efficient magnon-to-phonon energy transfer

**Claim (verbatim).** "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons"

**Internal evidence.** The paper contains no measurement of energy flowing from magnons to phonons and no conversion efficiency; "efficient" has no number. The only quantity is the 3.8 dB peak of ΔS21 (Fig. 4), which is a change in the transmitted SAW, not a measurement of magnon-originated power. Magnons are created only by the SAW (E-03, E-04); no magnon source (a microwave drive, spin current or thermal pumping) is applied, so there is no energy source for a net transfer from magnons to phonons. The title's "magnon pumping" has no pump in the experiment. The data support at most a field-dependent change of the transmitted SAW at FMR, whose acoustic origin is not shown (E-05) and whose sign is attenuation in [C-001] and both attenuation and increase in [C-002] (E-04). The narrower statement that stands is a positive peak in gated S21 at the Kittel field that may reflect back-conversion of magnetization dynamics into the SAW, as modelled in [C-002]; it is not an efficient energy transfer, which needs a power balance or an independent magnon source.

**Literature.** [C-001]: net absorption at FMR, i.e. energy flows from the SAW to the magnetization. [C-002] reports absorption dips and also transmission peaks that it attributes to phonon generation; neither source measures an efficiency.

**Alternatives.** As in E-05.

**Standard practice.** Pump the magnons independently (microwave drive or spin injection) and detect the SAW generated, or give a power balance (P-12, P-14).

**Strongest reading.** (Hence the narrower verdict.) A positive feature in gated S21 at the Kittel field, possibly a back-conversion of magnetization dynamics into the SAW as in [C-002]'s model, is shown; an efficient transfer of energy from magnons to phonons is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Abstract, p. 7, p. 10 (no power balance, no efficiency, no independent magnon pump); C-001; C-002
- **Would settle it:** independent excitation of FMR (microwave drive) with detection of the SAW generated at the receiving IDT and a power balance.
- **Summary:** No energy-transfer measurement, efficiency or magnon source is given; only a peak in gated S21 is shown.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
