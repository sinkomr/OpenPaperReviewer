# Phase 3: Group D, Nonreciprocal transport

### D-01: Nonreciprocal transport observed

**Claim (verbatim).** "Hall measurements reveal a high hole carrier concentration and nonreciprocal transport behavior." (Abstract (nonreciprocal part))

**Internal evidence.** Fig. 3e shows a second-harmonic resistance of order 1 µΩ that reverses with B = ±9 T, the expected behaviour of a nonreciprocal (or thermoelectric) nonlinear voltage. Fig. 2e (D-02) and the first-harmonic angle scans (D-06, D-07) do not establish it. Only one device is shown.

**Literature.** The standard demonstration shows R_2ω linear in current and field with a fixed angular form [C-009].

**Alternatives.** Thermoelectric voltages from Joule heating appear at 2ω with the same parity in B [C-008].

**Standard practice.** Current and field linearity, replicate device, thermal control (P-16, P-12).

**Strongest reading.** A second-harmonic longitudinal voltage odd in in-plane field exists in this flake. Its origin as intrinsic nonreciprocal transport is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2e, 3e, 3f, S6f
- **Would settle it:** R_2ω shown linear in I and in B, vanishing for B ∥ I, on more than one device, with the thermal contribution quantified.
- **Summary:** A field-odd second-harmonic signal is shown on one device; the other evidence offered does not hold.

### D-02: ±1 mA AC magnetoresistance splitting

**Claim (verbatim).** "The signal separation between positive and negative current polarities substantially exceeds the experimental noise floor across the entire field range, confirming the intrinsic nonreciprocal response." (Fig. 2 caption; pp. 10, 23)

**Internal evidence.** The current is a 13 Hz sinusoid, which has both polarities in every period. The first-harmonic in-phase voltage averages over them; a term in R proportional to I·B contributes at 2ω, not at 1ω. Reversing the lock-in phase by 180° only changes the sign of the output, so it cannot “isolate” forward and backward current. Yet Fig. 2e shows two different MR curves, ≈3.2 % and ≈2.4 % at +9 T. Fig. 2d, in the same H ⊥ ab geometry under DC current, is symmetric in B with no such B-odd term (its I_dc is not stated). And Fig. S6f gives ΔMR = MR(+I) − MR(−I) ≈ 0.8×10⁻³ % at 9 T, against ≈0.8 % from Fig. 2e: a factor of 1000.

**Literature.** The 2ω appearance of a current-linear resistance term is the basis of the method in He et al. [C-009].

**Alternatives.** The two traces may be DC measurements described wrongly, or constructed from V_1ω ± V_2ω, or differ through drift between sweeps. The paper does not allow these to be told apart.

**Standard practice.** Current-reversal with DC, or 2ω detection (P-16).

**Strongest reading.** Two MR traces that differ; what distinguishes them is not what the paper says.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 23 measurement description; paper: Fig. 2d; paper: Fig. 2e; paper: Fig. S6f
- **Would settle it:** DC R(B) at +I and −I in the same sweep conditions, or the second harmonic in the same geometry, with the lock-in settings and any symmetrisation stated.
- **Summary:** An AC lock-in measurement has no current polarity, and the splitting disagrees with Figs. 2d and S6f.

### D-03: ΔMR linear in field

**Claim (verbatim).** "the observed nonreciprocal MR, defined as ΔMR = MR(+I)–MR(−I), displays a linear increase under the magnitude of an applied magnetic field" (p. 10, Fig. S6f (cited as S5(f)))

**Internal evidence.** Fig. S6f shows a straight line through zero, odd in B, reaching about 0.8×10⁻³ % at 9 T. The traces of Fig. 2e differ by about 0.7–0.8 % at 9 T. One of the two, or a unit, is wrong. Fig. S6f also does not say at which temperature, current or geometry it was taken.

**Literature.** Not needed.

**Alternatives.** A mislabelled power of ten.

**Standard practice.** Define ΔMR once and show it with uncertainties (P-2, P-9).

**Strongest reading.** A B-linear, B-odd difference exists in the plotted ΔMR; its size is undetermined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S6f; paper: Fig. 2e
- **Would settle it:** ΔMR computed from the traces of Fig. 2e, shown with them.
- **Summary:** Fig. S6f is linear in B but 1000 times smaller than the difference between the traces in Fig. 2e.

### D-04: Temperature dependence of the angular signal

**Check.** Fig. 3b shows the angular modulation falling from 3 K to 50 K and keeping its sinusoidal shape. The y tick labels (6.0, 5.0, 0.0, −5.0, −6.0 at equal spacing) are not a linear scale, so amplitudes cannot be read from this panel; the ordering of the curves can.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Amplitude order with temperature is visible, though the axis cannot be read quantitatively.

### D-05: Two-fold anisotropy

**Claim (verbatim).** "The results indicated that the MR shows asymmetric behavior of directional dependent transport with the two-fold anisotropy of the device." (p. 12, Fig. 3b)

**Internal evidence.** Each curve has one maximum near 90° and one minimum near 270°. The text itself says the lowest resistivity is at 0° and 180°, which contradicts a minimum at 270°, and writes the form as a sine. A two-fold pattern would repeat every 180°.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Fourier decomposition (P-5).

**Strongest reading.** A dominant first-harmonic (360°) angular dependence.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: p. 12
- **Would settle it:** A statement of the fitted harmonic content of ΔRxx(θ).
- **Summary:** The curves have a 360° period (sin θ), which is one-fold, not two-fold.

### D-06: Sign reversal with field shows unidirectional MR

**Claim (verbatim).** "Interestingly, ΔRxx flips when the magnetic field direction is changed, which corroborates the unidirectional magnetoresistance [22, 26, 27, 33, 34]." (p. 12, Fig. 3c)

**Internal evidence.** Unidirectional MR is proportional to I·B, so it must vanish as I → 0. In Fig. 3d the modulation is still ≈ +1.2/−5.5 % at 0.5 mA, as large on the negative side as at 5 mA. Size: with R0 ≈ 515 µΩ and R_2ω ≈ 1 µΩ at 1 mA, 9 T (Fig. 3e), the corresponding DC change for a sinusoidal-drive convention is ΔR/R0 ≈ 2R_2ω/R0 ≈ 0.4 % at 1 mA, about 1.2 % at 3 mA. Fig. 3c shows 6–8 % at 3 mA. Also, Figs. 3c and 3d give +5.6/−8.2 % and +2.9/−3.5 % for the same 9 T, 5 K, 3 mA.

**Literature.** Ref. 22–27-type demonstrations isolate the current-linear part; He et al. do so at 2ω and quote a field misalignment below 1° [C-009].

**Alternatives.** A Hall voltage picked up from a field component normal to the flake (sample tilt) or from misaligned voltage probes is odd in B, follows sin θ and does not depend on I in V/I. Nothing excludes it.

**Standard practice.** Current reversal, tilt calibration (P-3, P-4).

**Strongest reading.** A field-odd contribution is present in the DC longitudinal voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Fig. 3d; paper: Fig. 3e; C-009
- **Would settle it:** The same angle scans at +I and −I: a unidirectional term reverses, a Hall or tilt term in V/I does not.
- **Summary:** The field-odd DC signal is several times too large and too weakly current-dependent to be unidirectional MR.

### D-07: Monotonic current dependence

**Claim (verbatim).** "With increasing applied current, the ΔRxx is monotonically increasing." (p. 12, Fig. 3d)

**Internal evidence.** Fig. 3d maxima rise from 1.2 to 4.3 % between 0.5 and 5 mA. The minima read −5.5, −5.9, −5.3, −3.5, −5.1, −5.4 % for 0.5, 1, 2, 3, 4, 5 mA: no monotonic trend. Peak-to-peak amplitude is 6.7, 7.3, 7.1, 6.4, 8.5, 9.7 % (±0.4).

**Literature.** Not needed.

**Alternatives.** An offset that differs between runs would move both lobes together.

**Standard practice.** Report the fitted amplitude against I (P-10).

**Strongest reading.** The positive maximum increases with current.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Would settle it:** Amplitude of the sin θ term against current, both signs of current.
- **Summary:** Only the positive lobe grows; the negative lobe is smallest at 3 mA.

### D-08: Parity of the second-harmonic resistance

**Claim (verbatim).** "These results follow the relation of R2ω(I, B) = - R2ω(-I, B) = -R2ω (I, -B) = R2ω (-I, -B)" (p. 14, Fig. 3e,f)

**Internal evidence.** Fig. 3e shows reversal with B at ±9 T (the two curves are not exact mirror images: extrema +0.8/−1.3 against +0.85/−1.2 µΩ). For Fig. 3f, I_ac = −1 mA is the same waveform shifted by half a period; V_2ω, proportional to I0², is unchanged, and R_2ω = V_2ω/I0 changes sign because I0 does. The panel does not test current reversal independently. Panel 3f is labelled “T = 8T”.

**Literature.** He et al. test linearity in the current amplitude [C-009].

**Alternatives.** Same parity for a thermoelectric voltage [C-008].

**Standard practice.** Current-amplitude dependence (P-16).

**Strongest reading.** R_2ω is odd in B.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e; paper: Fig. 3f; paper: p. 23
- **Would settle it:** R_2ω against current amplitude at fixed field and angle.
- **Summary:** Odd parity in B is shown; the parity in I is set by how an AC current of negative amplitude is defined.

### D-09: Signal as a signature of spin–orbit and Rashba physics

**Claim (verbatim).** "the magneto-transport study of Ta3GeTe6 shows the nonreciprocal charge transport characteristics, which are the signatures of the spin-orbit coupling and spin-polarized Rashba-type effect in such thin flake anisotropic systems." (p. 14)

**Internal evidence.** No temperature-gradient control, contact swap, thickness series, gate sweep or frequency dependence is reported.

**Literature.** Joule-heating gradients produce second-harmonic longitudinal voltages [C-008].

**Alternatives.** Nernst voltage from an out-of-plane temperature gradient (substrate below, free surface above) is ∝ I² B sin θ, the same dependence as Fig. 3e; contact asymmetry and tilt add others.

**Standard practice.** P-16.

**Strongest reading.** The signal has the angular form a polar (surface-normal) nonreciprocity would have.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-008
- **Would settle it:** Gate or thickness dependence of χ together with a measured thermal background.
- **Summary:** No measurement separates a spin–orbit origin from thermoelectric or geometric signals.

## Group D summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-06, D-08, D-09
- Registry changes made in this phase: none
