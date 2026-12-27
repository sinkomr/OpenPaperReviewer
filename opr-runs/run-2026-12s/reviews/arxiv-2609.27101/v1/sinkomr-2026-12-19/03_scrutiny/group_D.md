# Group D: Interpretation and mechanism

Quantities used in this group (calculated; units shown):
- Kittel fields from the paper's own parameters, f = γ sqrt(H (H + 4πMeff)), γ = 2.8 GHz/kOe, 4πMeff = 6.9 kOe: H(f) = [−6.9 + sqrt(6.9² + 4 (f/2.8)²)] / 2 kOe. For f = 2.25 GHz: (f/2.8)² = 0.646, H = 0.0924 kOe = 92 Oe. For 2.88 GHz: 1.058, H = 0.150 kOe = 150 Oe. For 3.52 GHz: 1.580, H = 0.222 kOe = 222 Oe.
- Harmonic frequencies and window positions are read from Figs. 1b and 4 (A-03, C-05). The arrows drawn in Fig. 4 for the 7th, 9th and 11th harmonics stand at 92, 150 and 220 Oe (±3 Oe; re-measured in Phase 7 as 92.4, 150.0 and 220.9 Oe); they coincide with the three fields above, though the caption does not say what they mark.
- Linewidths in field at one frequency: Fig. 2a gives about 120 ± 15 Oe (FWHM, conventional FMR at 3.52 GHz); Fig. 4 gives about 8-12 Oe for the SAW feature at the same frequency. Ratio about 12 (range about 9-17), of order ten. Phase 7 re-measurement: FMR FWHM 121 Oe; SAW feature 9.6 Oe at half height (7.8-11.9 Oe depending on how the thick line edge is read).

### D-01: SAWs resonantly excite magnetization dynamics via magnetoelastic coupling

**Claim (verbatim).** "Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling." (Abstract)

**Internal evidence.** The paper shows no measurement of magnetization dynamics driven by the SAW. What it shows is a localised rise in gated S21 (C-05), centred within 3 Oe of the Kittel field at 3.52 GHz. Three checks in the data bear on whether that feature is SAW-driven FMR. (i) Angular dependence: the coupling is said to be maximised by the geometry (p. 3), yet θ is never given and no angle series is shown, whereas the magnetoelastic driving field has a definite angular dependence and vanishes at some angles. (ii) Width: a SAW-driven FMR signal follows the magnon resonance; the SAW feature is about 10 times narrower than the FMR of the same film (ratio above). (iii) Gate: A-05.

**Literature.** C-002 measures SAW-driven FMR in LiNbO3/Ni at three frequencies with the field rotated through three planes and finds quantitative agreement with the magnetoelastic theory with one parameter set; C-001 shows that its dips and peaks in Ni/LiNbO3 vanish at θ = 90°, where the driving field is zero ("fingerprint for the Rayleigh SAW driven FMR"), and that the SAW-transmission linewidths (325 and 500 Oe at 2.24 and 3.56 GHz) are about 1.7 times the waveguide-FMR widths. Magnetoelastic excitation of FMR by SAWs in a metal film on LiNbO3 is therefore established; for this device none of those fingerprints is shown.

**Alternatives.** (a) Direct electromagnetic coupling: the IDT's fringe field can drive FMR in the Co film and the film's response changes the electromagnetic transmission between IDTs; this is mediated by the Co and is absent for the bare substrate; the gate (A-05) is the paper's only defence and does not sit on the acoustic arrival as stated. (b) Field-dependent magnetisation state (switching, domain effects) changing the film's mechanical or electrical loading, non-resonantly; C-001 observes such dips near zero field, and C-003 notes magnetoresistance-induced attenuation changes. (c) Instrument drift in a single sweep. The paper excludes none of these by measurement.

**Standard practice.** Angular dependence with a null angle, both field signs, un-gated time trace (P-24, P-26, P-8).

**Strongest reading.** A feature of gated S21 appears at the Kittel field of the film at 3.52 GHz and not on a bare reference, which is compatible with SAW-driven FMR. That the SAW excites magnetization dynamics is not demonstrated: the data do not distinguish it from the alternatives.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: pp. 3, 7-9, Figs. 2a, 3, 4; C-001; C-002
- **Would settle it:** S21 versus field at several angles θ including the null angle of the driving field, and an un-gated time trace showing that the feature sits in the acoustic arrival.
- **Summary:** The feature is compatible with SAW-driven FMR at one frequency, but no direct sign of magnetoelastic driving is shown and it is 10 times narrower than the film's FMR.

### D-02: Enhancement occurs exclusively at the Kittel condition

**Claim (verbatim).** "The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion" (Abstract)

**Internal evidence.** The positive part is shown once: at 3.52 GHz the peak is at 220 ± 3 Oe against a computed 222 Oe (C-05). The universal part ("exclusively") rests on Fig. 3c (3.4-3.7 GHz, about 150-320 Oe on one device) and Fig. 4 (three narrow windows, each centred on the predicted field). The window of the 11th trace is 170-290 Oe wide, so a chance feature would fall within ±3 Oe of the predicted field with probability about 6/120 = 5% (assuming a uniformly random position; this is the only coincidence in the data). The 7th and 9th windows each contain the Kittel field the paper's own curve gives (92 and 150 Oe, above) and show nothing, so the converse does not hold: two of the three harmonics satisfy the paper's own condition without an enhancement (D-05, D-06). Fig. 3c's frequency axis spans 0.3 GHz, within which the Kittel curve moves only from 207 to 244 Oe (df/dH = 8.2 MHz/Oe); dispersion-following cannot be tested there.

**Literature.** C-001 reports transmission peaks and dips at the Kittel field of Ni, at several harmonics, with angular dependence; "exclusively" there is also not claimed.

**Alternatives.** See D-01.

**Standard practice.** A map of S21 over field and frequency (or angle) large enough to show where the feature is not, with repeats (P-13, P-22).

**Strongest reading.** At 3.52 GHz, in one device and one sweep, a 3.8 dB gated-S21 peak occurs at the Kittel field; at 2.25 and 2.88 GHz no peak is seen at the Kittel fields.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Figs. 1b, 3c, 4, p. 5 (parameters)
- **Would settle it:** S21 over an extended field-frequency range, several devices, and both field signs.
- **Summary:** The peak is at the Kittel field at one frequency only; the two other harmonics show none, and "exclusively" is untested.

### D-03: "Direct experimental fingerprint" of resonant magnon-phonon coupling

**Claim (verbatim).** "providing a direct experimental fingerprint of resonant magnon–phonon coupling" (Abstract)

**Internal evidence.** The only fingerprint offered is the coincidence in position at one frequency (C-05; chance level about 5%, D-02). Against it, the width: the same film's FMR at 3.52 GHz has a FWHM of about 120 ± 15 Oe (Fig. 2a), the SAW feature about 8-12 Oe (Fig. 4), a ratio of about 10. A field-swept resonance of the magnon system at fixed frequency has the width of that resonance (broadened, not narrowed, by the coupling). No angular dependence (D-01) and no frequency series are shown. The conventional FMR was run on "the 60-nm-thick Co film" without saying that it is the film on the SAW device.

**Literature.** C-001: widths of the SAW-transmission features are 1.7 times the waveguide-FMR widths (500 against about 291 Oe at 3.56 GHz), a broadening attributed to the magnon-phonon interaction; C-002 fits SAW-FMR absorption with one set of parameters across frequencies. Neither reports a feature narrower than the FMR line.

**Alternatives.** A narrow field feature at one harmonic can come from instrument or crosstalk interference: electromagnetic or triple-transit signals modulated by a small field-dependent change of the film, with period or width set by phase, not by the magnon linewidth. Nothing in the paper excludes this.

**Standard practice.** A frequency series on the dispersion, angular dependence, and linewidth comparison (P-24, P-28).

**Strongest reading.** The gated-S21 feature coincides in position with the independently measured FMR field of the film at one frequency (to ±3 Oe, chance level about 5%). That is a position coincidence, not a direct fingerprint: its width is incompatible with a feature that follows the film's FMR line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 2a, Fig. 4; C-001
- **Would settle it:** the SAW-feature and FMR linewidths measured on the same device at several frequencies, and the angular dependence.
- **Summary:** Only a one-frequency position coincidence (about 5% chance level) holds; the feature is 10 times narrower than the FMR line.

### D-04: Bilayer-versus-bare comparison shows origin "solely" in phonon-magnetization interaction

**Claim (verbatim).** "A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession." (Abstract)

**Internal evidence.** Fig. 3b shows the substrate alone is flat. That excludes the substrate, the IDTs and the instrument as the origin; it cannot separate magnetization precession driven by the SAW from any other effect that needs the Co film: direct electromagnetic coupling to the film (D-01, alternative a), magnetostatic or magnetoresistive loading changes, or magnetoelastic effects not tied to precession. Whether the reference is a second device or the same device before deposition is not stated (Q-13), so nothing says how large a device-to-device difference would be. The comparison is a single pair, not "systematic". Off resonance, the bilayer and bare maps coincide on the same plateau (Fig. 3a-b), so the Co film adds no visible loss over 4 mm; a 60 nm Co overlayer on LiNbO3 is expected to add some acoustic loss, which is another unexplained point (Q-9).

**Literature.** C-001's control logic is angular (θ = 90°) and the θ-dependence is its evidence of magnetoelastic origin; C-002 likewise rotates the field.

**Alternatives.** As above.

**Standard practice.** A control in which the Co is present but the proposed mechanism is switched off (angle, saturation field, thickness series, a non-magnetic metal film of the same thickness) (P-6, P-8).

**Strongest reading.** The feature requires the Co-covered device; the substrate alone does not produce it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3a-b, p. 6-7
- **Would settle it:** a Co device measured at the null angle and a device with a non-magnetic metal film of equal thickness.
- **Summary:** The bare control shows the feature needs the Co-covered device; "solely" needs a Co-present control.

### D-05: Only the harmonic satisfying the FMR condition produces an enhancement

**Claim (verbatim).** "measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon." (Abstract)

**Internal evidence.** Fig. 4 shows an enhancement for the 11th harmonic and none for the 7th and 9th. That is not the same as "only the harmonic satisfying the FMR condition". By the paper's own Kittel formula (p. 5) the 7th (2.25 GHz) and 9th (2.88 GHz) harmonics are resonant at 92 and 150 Oe; each of these fields lies inside the scanned window (30-120 and 120-200 Oe), and the arrows in Fig. 4 mark 92 and 150 Oe. All three harmonics thus meet the paper's FMR condition in the scanned range, and one of three shows an effect. The comparison therefore does not show that the enhancement tracks the FMR condition, since the null at the other two harmonics occurs at their Kittel fields. The paper's text (p. 9) says the lower harmonics "remain outside the resonance condition" (D-06). If the Kittel curve is not valid below 3.5 GHz (it is extrapolated, B-05), the 7th and 9th are then not tests at all, and the selectivity is uninformative either way. The paper itself says (p. 8) that the three harmonics "span the frequency range over which the conventional FMR dispersion shown in Fig. 2(b) predicts distinct resonance conditions", and the curve drawn in Fig. 2b runs down to zero field, passing 2.25 GHz at 92 Oe and 2.89 GHz at 150 Oe (measured on the bitmap).

**Literature.** C-001 shows attenuation near the Kittel field in colour maps at the 5th, 7th and 11th harmonics (its Fig. 2; strong absorption at 2.24 and 3.56 GHz in the annealed device) and discusses transmission peaks near or above that field from its Fig. 3 (the harmonic is not stated in the text).

**Alternatives.** The 11th harmonic may differ by passband, by crosstalk (the electromagnetic transmission rises with frequency), or by coupling strength (strain amplitude and magnetoelastic driving scale with frequency); the data do not decide.

**Standard practice.** Report each harmonic on the dispersion with its predicted field marked and explain nulls (P-13, P-17).

**Strongest reading.** Of three harmonics scanned over windows that contain their Kittel fields, only the 11th (3.52 GHz) shows an enhancement; the others show none. That is an observation about three harmonics (C-04, C-05). The step to "only the harmonic satisfying the FMR condition" is what the data contradict, and no narrower form of that selectivity claim is left standing.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4 (windows, arrows), Fig. 1b, p. 5 (parameters), p. 9
- **Would settle it:** a measurement of the 7th and 9th harmonics at fields beyond the windows with saturation shown, or FMR data at 2-3 GHz.
- **Summary:** The 7th and 9th harmonics also meet the paper's Kittel condition inside the scanned window and show no peak.
- **Phase 7 defence pass (no change).** The authors' strongest reply is that the claim says only that no harmonic off the measured dispersion enhances, which Fig. 4 shows; the Kittel curve was measured from 3.5 GHz, so the 7th and 9th lie outside it, and the film may be unsaturated at 92-150 Oe. The paper answers against this: p. 8 says the harmonics were chosen because Fig. 2b predicts their resonance conditions; Fig. 2b draws the curve at 92 and 150 Oe; Fig. 4 scans those fields and marks them with arrows; and p. 9 says that within the accessible field window they "remain outside the resonance condition", which Fig. 4's own axes and arrows show is not so. The unsaturated-film reply is not made in the paper and would remove the control rather than confirm the claim. A narrower form (the 11th, the one harmonic with a measured resonance, is the only one with a peak) is the observation of C-04 and C-05, already Supported, and says nothing about selectivity. Severity stays Critical.

### D-06: Only the 11th harmonic intersects the resonance curve

**Claim (verbatim).** "Within the experimentally accessible magnetic-field window, only the eleventh harmonic intersects the resonance curve, whereas the lower-order harmonics remain outside the resonance condition." (p. 9)

**Internal evidence.** Computed from the paper's formula: 92, 150 and 222 Oe for 2.25, 2.88 and 3.52 GHz (above). Fig. 4's windows span about 30-290 Oe and contain all three. The arrows at 92, 150 and 220 Oe sit on the three values. The "resonance fields ... were compared with the Kittel dispersion" (p. 9), but no figure shows the three harmonics on the curve. The statement is false by the paper's own formula and plotted windows, unless the Kittel curve is not applied below 3.5 GHz, in which case the paper has no resonance field for them at all.

**Literature.** None needed.

**Alternatives.** The "accessible window" may be narrower than the scanned one, but Fig. 4 plots data across the whole range.

**Standard practice.** A dispersion figure with the harmonics marked (P-17, P-18).

**Strongest reading.** The paper's own formula places all three harmonics inside the scanned field range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 5 (formula and parameters), Fig. 1b, Fig. 2b (curve), Fig. 4
- **Would settle it:** the Kittel dispersion with the three harmonics marked, and FMR data below 3.5 GHz.
- **Summary:** The formula on p. 5 gives 92, 150 and 222 Oe, all inside the plotted windows.
- **Phase 7 note (severity raised from Major).** D-06 is the premise of D-05. If it is wrong, as the paper's own formula, its Fig. 2b curve (92 Oe at 2.25 GHz, 150 Oe at 2.89 GHz) and the Fig. 4 windows show, the headline selectivity claim has no narrower form that stands. The rubric's Critical test asks what the finding does to a headline claim if it is right, so D-06 belongs with D-05. The authors' reply (the lower harmonics lie in an unmeasured, possibly unsaturated range) is answered by the p. 8 sentence quoted in D-05.

### D-07: An efficient mechanism for energy transfer from magnons to phonons

**Claim (verbatim).** "These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons" (Abstract)

**Internal evidence.** The only measurement is a gated S21 difference. There is no efficiency, no power or energy balance, no estimate of the magnon energy density, and no model calculation of the size of the effect. "Magnon pumping" implies a source of magnons; here the SAW is the only drive and no other excitation is applied (microwave drive, spin injection, thermal), so the paper does not say what pumps the magnons or where the extra energy comes from. The size of the effect is 3.8 dB, a factor 10^(3.8/10) = 2.4 in power relative to the reference (if ΔS21 is a power ratio, A-06), with zero loss off resonance, which would need an explanation (A-06, D-04).

**Literature.** C-002 (full text) models the SAW-driven FMR response and obtains absorption and phase shift: the real and imaginary parts of the change in transmitted power are "the dispersion and absorption signals". C-003 states that by energy conservation the SAW power dissipation equals the power absorbed by the magnet. C-001 reports peaks (increases) as well as dips and models both with a theory with phonon attenuation and generation, with the increases tied to the line shape of a magnon-phonon-coupled response; it does not claim a net energy gain from magnons. A transmitted increase relative to the film's own off-resonance level is therefore possible; an increase relative to a film-free device, as here, with no accounting, is not explained.

**Alternatives.** The rise is a line-shape effect (dispersive part), an interference with crosstalk, or a loading change; the paper tests none.

**Standard practice.** A model of the expected ΔS21 with measured parameters (magnetoelastic constants, damping) and a comparison with the measured size (P-12, P-25).

**Strongest reading.** A 3.8 dB rise of gated S21 relative to a bare reference is shown at one field and one frequency; no energy transfer from magnons, and no efficiency, is shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Abstract versus pp. 6-9 (only ΔS21 is measured); C-002; C-003
- **Would settle it:** a calculation of ΔS21 from measured magnetoelastic constants and damping, plus a power balance (SAW power in, transmitted, absorbed) for the device.
- **Summary:** Only an S21 difference is measured; no energy-transfer or efficiency measurement or model supports "an efficient mechanism for transferring energy".

### D-08: The comparison excludes artifacts, electromagnetic crosstalk and the substrate

**Claim (verbatim).** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate." (p. 7)

**Internal evidence.** The comparison excludes the substrate and, for instrument artifacts that do not need the Co, the instrument (Fig. 3b is flat). It cannot exclude crosstalk that passes through or is modified by the Co film (D-01, alternative a), because the reference has no film. The gate, the paper's tool against crosstalk, is stated at a time that does not match the acoustic delay (A-05). The reference may be a different device (Q-13).

**Literature.** C-002 notes that crosstalk is separated by time-domain techniques; C-001 uses the same type of gate and adds angular dependence.

**Alternatives.** As in D-01.

**Standard practice.** Un-gated and gated traces; null-angle control (P-8, P-26).

**Strongest reading.** The substrate and instrument alone do not produce the feature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3, p. 3, 7; C-002
- **Would settle it:** the ungated time-domain trace with the gate marked, and a null-angle measurement of the same device.
- **Summary:** A film-free control cannot exclude crosstalk or direct coupling mediated by the Co.

## Group D summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-07
- Registry changes made in this phase: none
