# Phase 3, group B: separation and low-frequency response

### B-01: Dual electrodes separate the two currents

**Claim (verbatim).** "Dual output electrodes enable separation of the pyroelectric and piezoelectric signals." (Abstract)

**Internal evidence.** The reference strip has no pad, so the two electrodes are not matched. Fig. 4b plots "Piezoelectric × 1.45"; the text corrects the 1 Hz value by 1.0 nA (≈ 0.45 × 2.1 nA). Eq. (1) omits this factor, Fig. 4c does not apply it, and its derivation is not stated. It evidently matches the heater-off point: at 0.5 K (heater off) in Fig. 4b the pad current, about 11.5 nA, equals 1.45 times a reference of about 7.9 nA. So it has support at 5 Hz only (a fit to the Fig. 4a traces gives 11.0/8.2 = 1.34, so the ratio also depends on how amplitude is taken). Amplitudes are subtracted, which equals Eq. (1) only when the two currents are in phase; at 5 Hz the fitted red and blue fundamentals differ by 25°.

**Literature.** Separating pyroelectric from non-pyroelectric current by phase relative to the temperature wave is an established method (Garn and Sharp, abstract) [C-013].

**Alternatives.** Pad piezoelectric current (partly measured by heater-off), and pyroelectric current out of phase with the piezoelectric current.

**Standard practice.** Needs a heater-off (or zero-ΔT) reference at each frequency and complex (amplitude and phase) subtraction (P-6, P-7, P-12).

**Strongest reading.** At 1–5 Hz a heating-dependent current much larger than the piezoelectric baseline is resolved on the pad electrode, with an empirical scale factor set, apparently, by the heater-off point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 4a–c; C-013
- **Would settle it:** Record both electrodes and the drive with a common time base, heater off and on, at every frequency, and subtract the waveforms.
- **Summary:** Separation needs a scale factor supported only at 5 Hz, not applied in the frequency sweep, and ignores phase.

### B-02: Excess current at 5 Hz is mainly pyroelectric

**Claim (verbatim).** "indicating that the additional current observed in the red curve originates mainly from the pyroelectric response induced by periodic thermal contact." (p.3, Fig. 4a)

**Internal evidence.** Fitted fundamentals: heater on 30.5 nA, heater off 11.0 nA, reference 8.2 nA. The excess over heater-off (about 21 nA as a phasor difference) is large compared with the pad/reference mismatch. The reference amplitude is nearly unchanged with ΔT (Fig. 4b). The text says the heater-off and reference curves "nearly overlap"; their amplitudes differ by 34%, which does not affect "mainly".

**Literature.** No outside source needed.

**Alternatives.** Electrostatic or contact-charge current from the powered heater, and heating-induced change of contact mechanics, are both absent with the heater off, so that control does not exclude them. The unchanged reference current argues against a change in stroke. The excess has the right order for Π·A·dT/dt.

**Standard practice.** Swapping which plate is hot should invert the pyroelectric phase; not done (optional here).

**Strongest reading.** At 5 Hz and 30 K, most of the added current follows heating and has the size expected of pyroelectricity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Summary:** Heater-off control and size estimate support it; a sign-reversal test would strengthen it.

### B-03: Two causes of the heater-off mismatch

**Claim (verbatim).** "Two possible contributions can account for this difference." (p.3)

**Internal evidence.** The stated causes are a 0.5 K residual ΔT and pad piezoelectricity. The unscaled heater-off and reference amplitudes differ by about 2.8 nA (fit to Fig. 4a) or 3.6 nA (0.5 K point of Fig. 4b). At the largest slope of the excess in Fig. 4b, 0.8 nA/K, 0.5 K gives at most about 0.4 nA. So the residual ΔT supplies only a small part.

**Literature.** No outside source needed.

**Alternatives.** Electrode area or position mismatch (which is the second cause).

**Standard practice.** Quantifying each contribution (P-5).

**Strongest reading.** The pad piezoelectric current accounts for most of the mismatch; 0.5 K adds little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Would settle it:** Measure the pad/reference ratio with the cantilever not touching and with both plates isothermal.
- **Summary:** The 0.5 K term is far too small to share the explanation equally.

### B-04: Signal increases with ΔT as expected

**Claim (verbatim).** "The pyroelectric signal increases with ΔT, as expected." (p.3, Fig. 4b)

**Internal evidence.** Red minus 1.45 × blue is about 2.0, 6.0, 13.6, 24.6 nA at 5, 11, 20, 30 K: monotonic, but 0.40, 0.55, 0.68, 0.82 nA/K. Eqs. (2)–(3) predict proportionality. Adding two currents with a phase difference gives curvature in this sense, though the 25–40° fitted at 30 K does not remove all of it.

**Literature.** No outside source needed.

**Alternatives.** Phase mixing; ΔT-dependent contact (thermal bending).

**Standard practice.** Show the phase or the subtracted waveform against ΔT (P-10).

**Strongest reading.** The excess rises monotonically with ΔT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Eqs. (2)-(3)
- **Would settle it:** Phase-resolved subtraction at each ΔT.
- **Summary:** Monotonic, but not proportional as the paper's equations imply.

### B-05: Operation detected at 5 K

**Claim (verbatim).** "allowing pyroelectric operation to be verified at temperature differences down to 5 K" (Introduction, p.1)

**Internal evidence.** At 5 K and 5 Hz the pad current is about 13.3 nA against a baseline of 11.3 nA (1.45 × reference). The pad current itself rises from about 11.5 nA with the heater off (0.5 K) to 13.3 nA at 5 K, while the unscaled reference stays near 7.8 nA; the trend to 30 K is smooth. A single sweep with no error bars and no 5 K time trace is shown.

**Literature.** No outside source needed.

**Alternatives.** Baseline error: the 1.8 nA rise of the pad current over its heater-off value does not depend on the scale factor.

**Standard practice.** Repeats and an uncertainty would be expected (P-2, P-11).

**Strongest reading.** A pyroelectric-like excess is detected at 5 K reservoir difference at 5 Hz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Summary:** Pad current rises about 2 nA from heater-off to 5 K; one sweep, 5 Hz only.

### B-06: 1 Hz value agrees with calculation

**Claim (verbatim).** "This value is in reasonable agreement with the calculated amplitude of 12.75 nA" (p.3, Eq. (2))

**Internal evidence.** 10.25/12.75 = 0.80. A is not stated; back-calculation from 12.75 nA, Π = 115 µC m⁻² K⁻¹ and dT/dt = 2π·1·15 = 94 K/s gives A = 1.18 mm². The model assumes a sinusoidal full 30 K excursion, while the 5 Hz trace has a second harmonic 31% of the fundamental. The PZT temperature is not measured. No uncertainty.

**Literature.** No outside source needed.

**Alternatives.** Agreement could arise from partly cancelling errors in A, ΔT at the pad and waveform.

**Standard practice.** State A and uncertainties; bound the film temperature (P-2, P-14).

**Strongest reading.** The 1 Hz current is within about 20% of an idealised estimate, i.e. the right order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3, Eqs. (2)-(3)
- **Would settle it:** State A and measure or model the pad temperature amplitude.
- **Summary:** One point, 80% of an idealised estimate with no uncertainties.

### B-07: Device works as designed at 1 Hz

**Check.** Follows from B-06 and B-02: heat is exchanged and current generated with the expected order of size. It is a qualitative statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order-of-magnitude agreement is enough for this qualitative statement.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-06
- Registry changes made in this phase: none
