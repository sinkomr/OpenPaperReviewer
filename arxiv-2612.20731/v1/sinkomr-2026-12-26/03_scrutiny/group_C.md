# Group C: Magnetoresistance, IrMn3/Py

### C-01: low-field peaks

**Claim (verbatim).** "reveal low-field resistance peaks of approximately 0.8% for IrMn3/Py and 0.55% for IrMn3/Au" (Abstract)

**Internal evidence.** Figs. 3a and 4a show peaks of 0.80% and 0.54% above a flat baseline near zero. But ΔR/R0 is defined as [(R(H) − R0)/R0] with R0 "measured at zero applied magnetic field" (Sec. 2). By that definition the plotted value at H = 0 must be 0, apart from drift; it is 0.8% and 0.55%, while the ±240 Oe ends sit at 0. So the curves are referenced to something like the wing resistance, not to the stated R0. Field direction and temperature are not given. In Fig. 3b no trace starts from 0.8% at zero field.

A second difficulty for Fig. 3a: Fig. 2b (300 K) has a coercive half-width of 144 Oe. If the transport was at 300 K with the field in plane, anisotropic MR of Py would change at the switching fields, near +130 and −155 Oe, with hysteresis. Fig. 3a has one reversible peak of about 42 Oe FWHM centred on zero and is flat at those fields. Fig. 3a and Fig. 2b then do not describe the same magnetisation process (different direction, temperature or film would each need saying).

For Au: the feature (about 68 Oe FWHM) splits into two branches at negative field, that is, it is hysteretic, although the stack contains no ferromagnet.

**Literature.** Py films show AMR of 1–2% with higher resistance for magnetisation parallel to current [C-008].

**Alternatives.** Instrumental or thermal offset in R0; a different R0 than stated; contact or magnet artefact; for Au, ferromagnetic contamination or uncompensated moments. None is tested.

**Standard practice.** State the reference resistance, direction and temperature; repeat sweeps; bare-substrate or single-layer controls (P-3, P-5, P-10).

**Strongest reading.** Each stack shows a narrow resistance maximum of about 0.8% or 0.55% relative to its value at ±240 Oe, in the sweep plotted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 2 definition of ΔR/R0, Figs. 2b, 3a, 4a
- **Would settle it:** The raw R(H) in ohms for both sweep directions, with temperature, field direction and the R0 used, alongside M(H) on the same device.
- **Summary:** Peak heights are visible, but not relative to the stated zero-field R0, and their origin is unexplained.

### C-02: directional field sweeps (Py)

**Claim (verbatim).** "The [001] trace is negative and reaches approximately −0.8% at the upper end of the field range. The [010] trace is positive, with values around +0.7%, whereas the [011] response remains close to zero" (Sec. 3.3)

**Internal evidence.** Fig. 3b at 40 kOe: [010] +0.55, [011] −0.18, [001] −0.90 (± 0.05%); at 10 kOe +0.66, −0.06, −0.81. So "−0.8 at the upper end" is −0.9 there. [011] lies near the mean of the other two, as expected for an in-plane cos² law at 45°. The sign order (higher resistance for field along the current) matches Py AMR [C-008]. But Fig. 3c gives, at θ = 0 (field along [010]), −0.48% at 10 kOe and −0.80% at 40 kOe: the opposite sign.

**Literature.** [C-008] as above.

**Alternatives.** Legend for [010]/[001] exchanged, angle zero shifted by 90°, or different runs/devices.

**Standard practice.** Field sweeps and angle scans must agree where they share a geometry (P-9).

**Strongest reading.** The plotted sweeps differ by about 1.4% between two field directions; the figures as a whole do not fix which direction is which.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3c; C-008
- **Would settle it:** One raw dataset in ohms containing both the angle scan and the field sweeps, with the angle convention shown in a sketch.
- **Summary:** Direction dependence is plotted, but its sign assignment conflicts with the angle scan.

### C-03: angle positions (Py)

**Claim (verbatim).** "The curves exhibit a twofold pattern, with maxima near 90° and 270° and minima near 0°, 180°, and 360°." (Sec. 3.3)

**Internal evidence.** Fig. 3c indeed has period 180° with these extrema. The stated convention is θ = 0° along [010], parallel to the current (Sec. 2). Then θ = 0 should reproduce the [010] sweep of Fig. 3b: +0.66% (10 kOe) and +0.55% (40 kOe). Fig. 3c shows −0.48% and −0.80%. The difference, 1.1–1.35%, is many times the reading uncertainty (0.05%) and about as large as the whole effect. θ = 90° (+0.37, +0.60) is in turn far from the [001] sweep (−0.81, −0.90). This holds whatever the rotation plane, because θ = 0 is fixed. The values are close to exchanged between the two figures at 40 kOe, but not at 10 kOe (+0.37 against +0.66; −0.48 against −0.81). The same ordering (minimum for field along the current) is also opposite to the AMR of Py [C-008].

**Literature.** [C-008].

**Alternatives.** Angle offset of 90°; swapped legend; separate cool-downs with different R0 (which would not reverse the sign).

**Defence.** The sentence describes Fig. 3c accurately. But as a statement about the sample, with the stated θ, Fig. 3b gives R([010]) − R([001]) = +1.45% at 40 kOe against R(0°) − R(90°) = −1.40% in Fig. 3c, independent of R0, and Py AMR agrees with Fig. 3b [C-008].

**Standard practice.** P-9, P-10.

**Strongest reading.** A twofold angular modulation exists; the positions of its extrema relative to [010] are not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3c, Sec. 2 angle convention; C-008
- **Would settle it:** An angle scan and a field sweep taken on the same device in one run, with θ = 0 verified.
- **Summary:** With θ = 0 along [010] as stated, Fig. 3c has the opposite sign to the [010] sweep of Fig. 3b.

### C-04: amplitudes (Py)

**Claim (verbatim).** "The modulation amplitude increases with field. At 10 kOe, the extrema are approximately −0.55% and +0.4%; at 20 kOe, they approach −0.8% and +0.55%; and at 40 kOe, they reach approximately −0.9% and +0.6%." (Sec. 3.3)

**Internal evidence.** Read: −0.48/+0.37, −0.73/+0.57, −0.80/+0.60 (± 0.05%). The text overstates the minima by 0.05–0.1%. The rise from 10 to 20 kOe is clear; from 20 to 40 kOe it is within marker size. The quoted peak-to-peak of 1.5% at 40 kOe (Sec. 3.5) reads as about 1.4%.

**Literature.** None cited.

**Alternatives.** Incomplete saturation at 10 kOe if the rotation leaves the film plane.

**Standard practice.** Give values from the data with uncertainty (P-2).

**Strongest reading.** Amplitude grows from 10 to 20 kOe and then changes little.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Tabulated extrema from the raw data.
- **Summary:** Quoted minima are slightly larger than plotted and 20 to 40 kOe shows little increase.

## Group C summary
- Verdicts: 0 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
