# Phase 3, Group C: SAW transmission maps and differential signal

Passages re-read: p. 6–8 and Fig. 3 with caption (p. 7); Fig. 4 (p. 9) for the quantitative values; Fig. 2(a) for the linewidth comparison. Fig. 3 panels were enlarged from the embedded image; the 3D perspective limits readings to about ± 20 Oe and ± 0.05 GHz.

### C-01: Construction of ΔS21

**Claim (verbatim).** "the measured transmission coefficients were first converted from logarithmic (dB) units into linear transmission coefficients before calculating the differential transmission. The resulting differential signal was subsequently represented in logarithmic units exclusively for visualization purposes." (p. 6)

**Internal evidence.** (i) If ΔT = T_Co − T_ref is formed in linear units and then shown as 10 log₁₀ ΔT, a zero difference maps to −∞ dB and a negative difference has no logarithm. Yet Fig. 4 shows the off-resonance ΔS21 of all three harmonics flat at 0 dB, which under this procedure means ΔT = 1 in whatever units T has, not "no difference". The plotted quantity is therefore not what the sentence describes, or the sentence omits a step. (ii) The S21 values themselves are positive dB: Fig. 1(b) reaches +16 dB, Fig. 3(a) +12 dB and Fig. 3(b) +10 dB. For a passive delay line |S21| ≤ 1, i.e. S21 ≤ 0 dB, so these are relative to an unstated reference (P-5, P-15). (iii) Fig. 3(a) suggests ≈ 8–10 dB off resonance against ≈ 10 dB for the bare device, so T_Co − T_ref may be negative there.

**Literature.** The standard in SAW-FMR is a same-device normalization, S21(H)/S21(H_off) [C-002]: "normalizing the scattering parameter S21norm = S21(µ0H)/S21(µ0Hoff)".

**Alternatives.** ΔS21 may be a dB difference (a ratio), making 0 dB "no change"; that is a different procedure from the one stated.

**Standard practice.** State the reference level, the exact formula and show the unprocessed traces (P-9, P-10). The qualitative field-localized increase is visible in the unprocessed-looking Fig. 3(a) as well, so the definition affects magnitudes (the ≈ 3.8 dB peak) rather than the existence of the feature.

**Strongest reading.** Some differential quantity between the two devices is plotted; its zero and its sign convention are not defined.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; Fig. 4 baseline; Fig. 1(b); Fig. 3
- **Would settle it:** The exact formula for ΔS21 and the reference level of S21, with the raw S21(H) traces of both devices.
- **Summary:** A log of a linear difference cannot give a 0 dB "no change" baseline; S21 is in positive dB with no stated reference.

### C-02: Field-dependent modulation in the Co device

**Check.** Fig. 3(a) shows a passband near 3.45–3.62 GHz whose height varies with field, with a maximum of ≈ 12 dB at one field against ≈ 8–10 dB elsewhere; Fig. 3(b) has no such variation. The modulation is visible in the gated S21 of the Co device; whether that gated signal is the acoustic transit is taken up in A-05 and C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3(a) shows a field-dependent maximum in the Co device's gated S21 that the bare device lacks.

### C-03: Kittel agreement shows association with resonant magnetization dynamics

**Claim (verbatim).** "The close agreement between the experimental transmission maximum and the calculated resonance curve demonstrates that the observed modulation is directly associated with resonant magnetization dynamics." (p. 6)

**Internal evidence.** In Fig. 3(a) the Kittel curve is drawn as a line climbing the 3D surface; the perspective does not allow the field of the maximum to be read against it at different frequencies. Fig. 4 gives the one quantitative test: the 11th-harmonic peak is at 220.7 ± 1 Oe, and the paper's Kittel parameters give 221.9 Oe at 3.52 GHz. That coincidence holds. Tracking of the curve across frequency (207.5–244.4 Oe over 3.4–3.7 GHz) is not demonstrated. Two observations weaken "directly": the ΔS21 peak (FWHM 11.4 ± 2 Oe, Fig. 4) is about ten times narrower than the FMR line of the same film at the same frequency (≈ 120 ± 15 Oe, Fig. 2(a)); and the 7th and 9th harmonics, whose Kittel fields lie inside their scanned windows, show no feature (D-02).

**Literature.** Zhao et al. [C-001]: "the linewidth of the transmission power obtained from phonon driven FMR is much larger than that in cavity FMR"; in their device it was "very similar to those from waveguide FMR". A response set by the film's susceptibility should be at least as wide as its FMR line.

**Alternatives.** A coincidence at one frequency, or a narrow feature of another origin near the FMR field; not excluded.

**Standard practice.** Show the field of the feature versus frequency across the passband, and compare its width with ΔH_FMR (P-27).

**Strongest reading.** At 3.52 GHz the localized feature lies at the FMR field of the Co film, so it is plausibly connected with the film's FMR. That it is the FMR response itself is not shown, given the tenfold width mismatch.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a); Fig. 4; Fig. 2(a); C-001
- **Would settle it:** The field of the ΔS21 maximum and its width at several frequencies across the passband, against H_res(f) and ΔH(f) from conventional FMR.
- **Summary:** One coincidence at 3.52 GHz holds; tracking across frequency is not shown and the peak is ten times narrower than the FMR line.

### C-04: No field dependence in the bare substrate

**Check.** Fig. 3(b) shows the bare-substrate passband at ≈ 10 dB with no visible field dependence over ≈ 140–320 Oe, as expected for non-magnetic LiNbO3. A single device and sweep are shown (P-20).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(b) shows no field dependence, the expected null for the bare substrate.

### C-05: The effect requires the ferromagnetic layer

**Check.** The field-dependent feature appears in the device with Co and not in the one without (C-02, C-04), so it requires the magnetic film. The two devices may differ in other ways (IDTs, mounting), but none of those would produce a field dependence. This is all the sentence claims; which physical route through the Co film is responsible is C-08 and E-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Field dependence present with Co and absent without, so the Co film is required.

### C-06: Localized enhancement at the FMR condition

**Claim (verbatim).** "A highly localized enhancement of the transmitted acoustic signal appears only within a narrow magnetic-field and frequency window centered at the ferromagnetic resonance condition." (p. 7)

**Internal evidence.** Fig. 3(c) shows a raised region of ≈ 3–4 dB near 3.5 GHz and mid-field; Fig. 4 shows a single peak at 220.7 ± 1 Oe, height ≈ 3.8 dB, FWHM 11.4 ± 2 Oe, on a flat baseline (± 0.05 dB). Fig. 3(a) shows the corresponding maximum in the Co device alone. The localization in field and frequency is shown. Three things limit "of the transmitted acoustic signal": the stated gate (145 ns) cannot contain the ≈ 1 µs acoustic transit of a 4.2 mm delay line (A-05); the plotted ΔS21 has no defined zero or reference (C-01); and the wavelength stated is inconsistent with the harmonic frequencies (A-03). One device and one sweep per harmonic are shown, with no repeat or uncertainty (P-20, P-21).

**Literature.** A transmission increase near FMR in SAW delay lines has been reported before: Zhao et al. [C-001], Ni/LiNbO3: "peaks for transmission power near the FMR field are also observed … These peaks indicate that the SAW transmission intensity increases near the FMR field."

**Alternatives.** If the gated signal is not the acoustic transit, the feature could be a field-dependent change in electromagnetic coupling through the Co film near its FMR (see C-09). Nothing in the paper excludes this, because no time-domain trace and no gate variation is shown.

**Standard practice.** Show the time-domain response and the gate (P-24), repeat sweeps, and give the noise level and an uncertainty on the peak (P-21, P-23).

**Strongest reading.** The gated S21 of the Co device shows a localized increase at ≈ 221 Oe and ≈ 3.5 GHz, coinciding with the film's FMR field at that frequency. That this is an increase of the transmitted acoustic wave is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Fig. 3(a), 3(c); Fig. 4; p. 3; C-001
- **Would settle it:** The time-domain S21 showing the acoustic pulse inside the gate, with ΔS21 recomputed under a same-device normalization.
- **Summary:** A localized increase in gated S21 at the FMR field is shown; that it is the transmitted acoustic signal is not, given the gate.

### C-07: Precessing magnetization returns energy to the SAW

**Claim (verbatim).** "The precessing magnetization subsequently transfers energy back to the propagating acoustic wave, producing a measurable enhancement of the transmitted phonon intensity." (p. 7)

**Internal evidence.** No model, equation or estimate is given. In the SAW measurement the only drive is the SAW itself; the paper describes no separate microwave excitation of the magnetization during the SAW sweeps. In a passive, linear system the precession takes its energy from the SAW and loses part of it to damping, so it can return at most what it took; resonance adds an absorption channel. A net increase over the off-resonance transmission then needs another ingredient (a loss channel removed at resonance, an interference or phase effect within the gate, mode conversion), and none is identified. The narrow width (11 Oe vs ≈ 120 Oe FMR line, C-03) is not explained by the mechanism described either.

**Literature.** SAW-FMR is established as resonant absorption: Weiler et al. [C-003] report "two absorption maxima … as pronounced dips" and that "the maximal SAW attenuation increases with frequency … to approximately 16 dB at 2.24 GHz"; Dreher et al. [C-002] model the "resonantly absorbed power". Gowtham et al. [C-004] treat the back-action of the spin-wave resonance on the SAW as "SAW velocity shifts and attenuation". Zhao et al. [C-001] observed transmission peaks as well as dips and modelled them with a theory of "phonon attenuation and generation", fitted to their line shapes. So a transmission increase is not excluded by the literature, but it requires a quantitative model, which the present paper does not give.

**Alternatives.** Phase shift at resonance interfering with another signal inside the gate; a velocity change shifting the passband; electromagnetic coupling via the film. None tested.

**Standard practice.** Fit the line shape with a SAW-FMR model ([C-001], [C-002]) and show that the sign and magnitude follow (P-8, P-12).

**Strongest reading.** A localized increase is observed near FMR (C-06); its mechanism is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 4; Fig. 2(a); C-003; C-002; C-001
- **Would settle it:** A line-shape fit with a SAW-FMR model of attenuation and generation, giving the predicted sign, height and width of the feature.
- **Summary:** No model or estimate; in a SAW-driven passive system FMR is an absorption channel, so a net gain needs an explanation not given.

### C-08: Comparison of Figs. 3(a) and 3(b) excludes artifacts and crosstalk

**Claim (verbatim).** "The comparison between Figs. 3(a) and 3(b) therefore demonstrates that the observed transmission enhancement cannot be attributed to instrumental artifacts, electromagnetic crosstalk, or intrinsic properties of the LiNbO₃ substrate." (p. 7)

**Internal evidence.** The bare device excludes a field dependence of the substrate (C-04). It cannot exclude crosstalk or artifacts that involve the Co film, because the bare device has no film: electromagnetic fields from the IDTs reaching the Co film can drive its FMR directly, and the film's FMR can modulate the crosstalk. Only the time gate separates these, and the stated gate does not match the acoustic transit (A-05).

**Literature.** Weiler et al. [C-003] use the field-orientation dependence as the test: it "can be used as a fingerprint to distinguish acoustically driven FMR from conventional FMR", and their modelling "demonstrates that the SAW absorption is indeed caused by acoustically driven ferromagnetic resonance … and not by conventional FMR". No angle dependence is reported here (A-07).

**Alternatives.** Direct electromagnetic FMR of the Co film; crosstalk modulated by the film. Not excluded by any measurement.

**Standard practice.** Angle dependence of the feature (P-26), the time-domain trace (P-24), a same-device normalization (P-25).

**Strongest reading.** The substrate's own properties are excluded as the cause.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, 6–7; Fig. 3; C-003
- **Would settle it:** The θ dependence of the feature, compared with the magnetoelastic prediction, which vanishes at θ = 0° and 90°.
- **Summary:** The bare device excludes the substrate, not crosstalk or direct FMR involving the Co film; no angle test is shown.

### C-09: Localization would not be expected from electromagnetic coupling

**Claim (verbatim).** "Such localization is a characteristic signature of resonant energy transfer and would not be expected from purely electromagnetic coupling or instrumental artifacts." (p. 8)

**Internal evidence.** The paper's own Fig. 2(a) shows that purely electromagnetic (microwave) excitation of the same Co film at 3.52 GHz produces a resonance localized at ≈ 217 Oe, the same frequency and field as the SAW feature in Fig. 4. Electromagnetic coupling to the Co film is therefore expected to give a field-localized feature exactly at the Kittel condition. Localization cannot distinguish the acoustic route from the electromagnetic one.

**Literature.** Weiler et al. [C-003]: the field-orientation dependence, not localization, is what distinguishes "acoustically driven FMR from conventional FMR".

**Alternatives.** As in C-08.

**Standard practice.** As in C-08 (P-8, P-26).

**Strongest reading.** Localization rules out smooth, non-resonant artifacts, not resonant electromagnetic coupling to the film.

**Phase 7 defence pass (verdict Contradicted → Partially Supported, confidence High → Medium).** The paper pairs "purely electromagnetic coupling" with "instrumental artifacts" (p. 8), as it lists "electromagnetic crosstalk" with artifacts on p. 7, so the phrase most naturally means direct IDT-to-IDT crosstalk, which has no field resonance. Read so, the sentence holds: localization excludes non-resonant crosstalk and artifacts. It does not exclude electromagnetic driving of the Co film's FMR, which Fig. 2(a) shows to be localized at the same field, so the inference to an acoustic origin drawn from it (p. 8) still needs the test it lacks.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), p. 4–5; Fig. 4; C-003
- **Would settle it:** The angle dependence of the feature, or a gate scan showing it moves with the acoustic delay.
- **Summary:** Localization excludes non-resonant crosstalk, but Fig. 2(a) shows electromagnetically driven FMR of this film localized at the same field and frequency.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate (after Phase 7: C-09 changed from Contradicted)
- Claims that other groups depend on: C-06, C-07, C-08, C-09
- Registry changes made in this phase: C-02 trimmed to its observation (the interpretation it carried is judged in C-03)
