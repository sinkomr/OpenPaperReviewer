# Group C scrutiny

### C-01: AC fields decouple walls from Cu diffusion

**Claim (verbatim).** "the application of alternating (AC) electric fields allows us to decouple ferroelectric domain wall dynamics from out-of-plane Cu+ ion diffusion" (p.6)

**Internal evidence.** No decomposition, fit or model is given that separates wall motion from ion diffusion; the loops are single measured currents integrated in time.

**Literature.** None cited.

**Alternatives.** Both processes, plus leakage and capacitance, add to the same current.

**Standard practice.** P-6.

**Strongest reading.** Frequency-dependent loops were recorded.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p.6
- **Would settle it:** An equivalent-circuit or temperature-dependent analysis separating the channels.
- **Summary:** No separation is carried out.

### C-02: Flake thicknesses

**Check.** Fig. 2c shows steps of about 21 nm and 15 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from the profile.

### C-03: Loops widen with field

**Check.** Fig. 2d shows nested loops widening with drive. The legend values (70–150 MV/m) do not match the loop half-widths or the Fig. 2f field positions (43–142 MV/m); see C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The widening is plainly visible.

### C-04: Widening as ferroelectric hysteresis

**Claim (verbatim).** "indicating the gradual development of ferroelectric hysteresis response" (p.6)

**Internal evidence.** Fig. 2d loops are smooth rounded ellipses with no saturation; at high field the charge at maximum field is smaller than at zero field (C-08). This is the shape of a capacitor with a parallel conductance whose current rises with field.

**Literature.** CIPS is an ionic conductor and leakage complicates its loops [C-003]. A diode study reads hysteretic leakage current in CIPS as modulated by polarization switching [C-010], so conduction hysteresis need not be unrelated to ferroelectricity; it is still not switched charge and cannot be read as P(E).

**Alternatives.** Field-activated leakage, ionic conduction, dielectric loss; none excluded.

**Standard practice.** Leakage and capacitance compensation, saturation, switching peaks (P-19).

**Strongest reading.** Loop area grows with drive; its origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d,f; C-003
- **Would settle it:** Compensated loops with saturation on the same device.
- **Summary:** The loops have the form of a lossy capacitor.

### C-05: Frequency drop as ferroelectric hallmark

**Claim (verbatim).** "This frequency-dependent drop in polarization is a hallmark of ferroelectric behavior" (p.7)

**Internal evidence.** Calculation from digitized Fig. 2g: Pr × f is 1275–1400 µC cm⁻² Hz at 400–750 Hz and 775–1920 over the rest; a power-law fit gives Pr ∝ f^-0.98. For a conductance σ under a triangular drive of amplitude E0, Pr = σE0/(8f). So ordinary leakage gives this dependence; with E0 = 100 MV/m the data need σ of order 1×10⁻⁸ S/cm. The waveform is not stated; a sine changes only the numerical factor.

**Literature.** CIPS is a known ionic conductor [C-003].

**Alternatives.** Ohmic or ionic leakage predicts 1/f; dielectric loss also disperses. Neither is excluded.

**Standard practice.** Leakage-current measurement or compensation (P-19).

**Strongest reading.** Pr as extracted falls with frequency; this does not indicate ferroelectricity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2g (calculation)
- **Would settle it:** Pr(f) after leakage compensation, compared with a paraelectric control.
- **Summary:** A 1/f dependence is what leakage gives.

### C-06: Unsaturated loop includes leakage

**Check.** The statement matches the loop shapes in Fig. 2d,e. The later conclusions do not carry this limitation through (E-02, C-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Correct and important limitation.

### C-07: Pmax and Pr rise with field

**Check.** Fig. 2f shows both rising; the lowest Pr points (about −0.15, 0.22, 0.15) are not monotonic but differ by less than the noise. A negative Pr and the mismatch of field values with the Fig. 2d legend should be explained (Minor).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The overall rise is clear in the plot.

### C-08: Retention of switchable polarization

**Claim (verbatim).** "indicating progressive polarization and enhanced retention of switchable polarization" (p.7)

**Internal evidence.** At the top field Fig. 2f gives Pr about 6.7 and Pmax about 3.9 µC/cm²; in Fig. 2g Pr exceeds Pmax at 400 and 500 Hz (3.2 and 1.9). For ferroelectric switching the remanent value does not exceed the value at maximum field; it does when conduction continues to add charge after the voltage peak. Pr is not a retention measurement.

**Literature.** The measured spontaneous polarization of CIPS is about 2.5–4 µC/cm² [C-003].

**Alternatives.** Leakage (C-05).

**Standard practice.** P-10, P-19.

**Strongest reading.** The integrated charge at zero field rises with drive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f,g; C-003
- **Would settle it:** PUND or compensated remanent polarization with a delay-time (retention) series.
- **Summary:** Pr above Pmax shows the quantity is not remanent polarization.

### C-09: Pmax nearly independent of frequency

**Claim (verbatim).** "for a fixed sweep range of 100 MV/m, Pmax does not change significantly with increasing frequency (up to 5000 Hz)" (p.7; Fig. 2g)

**Internal evidence.** Fig. 2g: Pmax goes from about 1.9 (400 Hz) to 3.1 (2 kHz), a rise of about 60%; it is roughly constant (2.5–3.1) from 600 Hz.

**Literature.** None needed.

**Alternatives.** Phase lag from loss.

**Standard practice.** P-13.

**Strongest reading.** Pmax is roughly constant above 600 Hz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2g
- **Would settle it:** Restrict the statement to the range.
- **Summary:** Holds only above about 600 Hz.

### C-10: Pr falls with frequency

**Check.** Fig. 2g shows Pr falling from 3.2 to about 0.3 µC/cm², with small non-monotonic points above 2.5 kHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Plain in the data.

### C-11: Better domain-wall motion at low frequency

**Claim (verbatim).** "The enhanced Pr at lower frequencies (<1000 Hz) reflects more efficient domain-wall motion and switching" (p.7)

**Internal evidence.** No domain-wall measurement is made under these drives. The 1/f form (C-05) accounts for the rise without wall motion.

**Literature.** Refs 39 and 40 concern CuCrP2S6 and switching pathways; ref 40 was not read [C-012].

**Alternatives.** Leakage charge accumulating over a longer period.

**Standard practice.** P-19.

**Strongest reading.** Nothing beyond C-10.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-05
- **Basis:** paper: Fig. 2g
- **Would settle it:** Time-resolved domain imaging or compensated switching kinetics.
- **Summary:** Leakage explains the trend and no domain data exist.

### C-12: Kinetics governed by Cu+ migration

**Claim (verbatim).** "the switching kinetics in CIPS largely depend on the field-driven migration of Cu+ ions among multiple energetically accessible sites" (p.7; abstract; conclusion p.10)

**Internal evidence.** The account of intralayer and interlayer sites is inferred from loop widths alone. No kinetic fit, activation energy, temperature series, Cu-content series or structural probe is given.

**Literature.** Cu+ migration between wells with field- and time-dependent conduction is established by tip-based work on CIPS [C-006] and reviews [C-003]. That supports its possibility, not its role in these devices or in domain switching kinetics.

**Alternatives.** Electronic leakage (Schottky or Poole–Frenkel) through a 21 nm film, interface trapping, contact heating, dipolar switching; none excluded.

**Standard practice.** Temperature dependence, blocking-electrode or h-BN control, transient current analysis (P-6, P-8).

**Strongest reading.** Cu+ migration is a plausible contributor to the frequency- and field-dependent current.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 2, p.7; C-006
- **Would settle it:** Temperature- and time-resolved transport with an ion-blocking control.
- **Summary:** The mechanism is assigned from hysteresis that leakage can produce.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-05, C-12
- Registry changes made in this phase: none
