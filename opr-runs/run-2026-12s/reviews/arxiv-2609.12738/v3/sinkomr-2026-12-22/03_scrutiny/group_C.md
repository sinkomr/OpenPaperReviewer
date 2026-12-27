# Group C: Angular dependence and harmonics

### C-01: Departure from sinusoid, strong third harmonic

**Claim (verbatim).** "Angle-dependent Hall measurements reveal a clear departure from conventional sinusoidal behavior, revealing a strong sin(3θ) component" (Abstract)

**Internal evidence.** ρxy(θ) is visibly non-sinusoidal. Digitizing Fig. 3 gives A3 of 0.10-0.22 Ω cm at 5 K, A3/A1 ≥ 0.4, well above the fit residual (about 0.03 Ω cm). Note that A3 is already this large at 1 T, so "at elevated fields" should not be read as A3 growing with field (C-03).

**Literature.** Non-sinusoidal angular Hall responses in magnets are not by themselves evidence of a particular mechanism (E-01).

**Alternatives.** Origin of the harmonic is judged under E-01; here only its presence.

**Standard practice.** Uncertainties on A3 and antisymmetrization procedure would be expected (P-5).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 8, 9
- **Summary:** A large third harmonic is visible in the raw angular data.

### C-02: Third harmonic grows as anisotropy is reduced

**Claim (verbatim).** "which increases as the magnetic anisotropy is reduced" (Abstract)

**Internal evidence.** A3 at 5 K is 0.18-0.22 Ω cm (1-3 T) in MSTS30 against 0.10-0.11 in MSTS8 (digitized Fig. 3, ±0.02). Flake dimensions are not given, so a two-device amplitude comparison in Ω cm has an unstated geometry uncertainty. The anisotropy ordering is the reverse of what is claimed (A-05).

**Literature.** See A-05.

**Alternatives.** Se changes carrier density, resistivity and T_C [C-001] as well as anisotropy; none is separated.

**Standard practice.** More compositions and devices (P-9).

**Strongest reading.** The third harmonic is larger in the x = 0.30 device than in the x = 0.08 device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-05
- **Basis:** paper: Figs. 3, 1(b)
- **Would settle it:** Several devices per composition with dimensions, ρxx and a measured anisotropy constant.
- **Summary:** A3 is larger in MSTS30 than in MSTS8, but the anisotropy is not shown to be reduced.

### C-03: A3 rises rapidly with field

**Claim (verbatim).** "MSTS30 develops a rapidly increasing third-harmonic component A3 with increasing field" (Results, p. 4, Fig. 4)

**Internal evidence.** Digitized Fig. 3(e): A3 = 0.18, 0.22, 0.17, 0.13, 0.14 Ω cm at 1, 3, 5, 7, 9 T. The fits drawn in Figs. 8(b) and 9(b) agree (about 0.15 and 0.135; for MSTS8 about 0.105 and 0.08). The whole signal shrinks from about ±0.7 to ±0.15 Ω cm, which leaves no room for a rapid rise. Fig. 4(d) (10 K) shows the first harmonic vanishing above 5 T, while Fig. 3(f) has A1 = 0.40, 0.37, 0.17 Ω cm at 5, 7, 9 T, larger than A3.

**Literature.** Not needed.

**Alternatives.** A different dataset or a normalization in the colour maps could explain Fig. 4; neither is stated.

**Standard practice.** Line plots of A1 and A3 in Ω cm against field (P-12).

**Strongest reading.** The relative weight of the third harmonic rises at high field because the first harmonic falls.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(e),(f), Fig. 8(b), Fig. 9(b)
- **Would settle it:** Publish A1(B), A3(B) in Ω cm with the raw angle sweeps.
- **Summary:** The angular curves show A3 of MSTS30 at 5 K flat or falling from 1 to 9 T.

### C-04: Third harmonic exceeds first in MSTS30

**Check.** A3/A1 at 9 T is about 6 at 5 K and 1.8 at 20 K from Fig. 3 (A1 is near the noise at 5 K, so the ratio there is uncertain by a large factor). At 10 K the first harmonic stays larger. The inequality holds; the values in Fig. 5 are judged under D-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9(b), Fig. 3(e),(g)
- **Summary:** At 9 T and 5 K or 20 K the third harmonic dominates.

### C-05: First plus third harmonic reconstruction

**Check.** Fig. 8(c),(d) show small residuals near the extrema that the fifth harmonic removes. This is a property of a truncated Fourier series and carries no information on mechanism.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8(c),(d)
- **Summary:** The two-term sum follows the 1 T data closely.

### C-06: sin 3θ alone for MSTS30 at 9 T

**Check.** Fig. 9(d) shows y3 close to y1+y3 and to the data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9(d)
- **Summary:** Visible in the figure.

### C-07: Sinusoid recovers at 30 K

**Check.** At 30 K signals are about ten times smaller. Fig. 3(h) still shows visible third-harmonic structure at 7-9 T (A3/A1 about 0.9), and Fig. 3(d) differs between 0° and 360° by about 0.08 Ω cm, indicating drift. Coincidence with the loss of the nonlinearity is broadly shown; 'nearly sinusoidal' holds only for some panels and fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d),(h)
- **Would settle it:** Repeat 30 K sweeps with both-field antisymmetrization and noise estimate.
- **Summary:** The third harmonic is weaker at 30 K, but the data are small and noisy and one panel is not periodic.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
