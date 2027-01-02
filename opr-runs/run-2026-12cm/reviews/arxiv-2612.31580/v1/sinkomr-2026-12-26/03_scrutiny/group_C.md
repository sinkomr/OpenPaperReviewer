# Group C: Excitation and recovery

### C-01: peak suppression at +20 ps

**Claim (verbatim).** "After above-bandgap femtosecond photoexcitation suppresses their diffraction-peak intensity by >95% within 20 ps" (Abstract)

**Internal evidence.** Fig. 3c: peaks at 15 and 90 times noise vanish; SI Note 4: 95.9% and 98.6% peak-bin power, 96.8% and 98.5% sector-integrated, 95.0% and 98.9% unclamped real-space power. The matched-tile analysis gives 76% in amplitude (94% power), with −96.8% unclamped power. "Diffraction-peak" means the Fourier peak of the image. One pre/post pair.

**Literature.** None needed.

**Alternatives.** Bend-contour motion is addressed by I0 matching. Other causes of the loss concern what it means (C-02), not the measured number.

**Standard practice.** Delay series including negative control and late delay; repeat (P-3, P-9).

**Strongest reading.** As a measurement of the image peaks in this pair, as written; the delay is an upper bound, one point.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c; SI Note 4
- **Summary:** The image Fourier peaks fall by 95% or more between the two micrographs shown.

### C-02: the loss as intrinsic suppression of vortex order

**Claim (verbatim).** "Registered 10-nm fringes recover within 5 μs after this intrinsic ultrafast suppression." (p. 9)

**Internal evidence.** Fig. 3b,e show loss of fringes; I0 matching excludes a change of bend contour as the sole cause. Nothing shows that the microscope still resolves 10 nm detail at +20 ps under 0.75 mJ/cm². The flat high-frequency noise floor does not test this: shot noise is unchanged by optical blur.

**Literature.** Photoemitted electrons above a pumped surface act as a transient lens and distort and dim UEM images at picosecond delays [C-001]. That study used copper, 528 nm and about 33 mJ/cm², some 40 times the fluence here, so the size of the effect in this experiment is unknown; the photon energy here is higher. The paper itself set t = 0 by plasma lensing.

**Alternatives.** (a) Probe blur or deflection by pump-induced fields: not excluded. (b) Lattice heating or strain within 20 ps changing the diffraction condition locally: partly addressed by I0. (c) Suppression of the polarization modulation by carriers: consistent, not isolated.

**Standard practice.** A sharpness check at the same delay on a feature that should not change (particle edge, the fiducial of Fig. 4), a delay series and a fluence series (P-10).

**Strongest reading.** Fringe contrast in the image drops at +20 ps in a way not explained by bend-contour change.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** the line-spread of a static nanoscale feature at −65 ps and +20 ps at 0.75 mJ/cm².
- **Summary:** Probe blurring by pump-induced fields is not tested, so the loss is not shown to be intrinsic.

### C-03: no labyrinth or orientational scrambling

**Check.** Fig. 3c shows no rise between the peaks. The off-axis level is about 1.9 times the noise floor, so a weak diffuse ring would not be seen, and any loss of image sharpness (C-02) would remove such a ring too. Ref. 11 [C-005] reports labyrinthine fluctuations on pico-to-nanosecond times after fluences above 50 mJ/cm², a different regime. What is shown is that no strong ring appears in this image.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-005
- **Would settle it:** an upper limit on diffuse ring power, with the resolution check of C-02.
- **Summary:** A flat baseline bounds only a strong ring, and only if the image stays sharp.

### C-04: uniform 76% amplitude reduction

**Claim (verbatim).** "Comparing background-noise-subtracted42 fringe amplitude Atot(r) across spatially matched 32 × 32 nm2 sub-regions at identical I0 reveals a uniform 76% amplitude reduction" (p. 9)

**Internal evidence.** The pooled 76.1% is consistent with the means (85.8 / 359.4 = 0.239). SI Note 4 gives −68, −81, −50, −81, −79 and −72% across the six I0 strata.

**Literature.** The debiasing method (ref. 42) was not opened.

**Alternatives.** Clipping at zero after noise subtraction biases low-signal tiles; stated in Methods.

**Standard practice.** Quote the spread (P-2).

**Strongest reading.** A large reduction in every stratum, 50–81%, pooled 76%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Note 4
- **Would settle it:** quoting the range in place of "uniform".
- **Summary:** The pooled value holds, but the strata range from 50% to 81%.

### C-05: deterministic recovery at the same positions

**Claim (verbatim).** "vortex arrays deterministically recover at the same nanometer positions within 5 μs across >10^8 cycles" (Abstract)

**Internal evidence.** The evidence is that fringes are visible in a 10-min stroboscopic average taken 5 µs after each previous pulse (Fig. 3a). No fringe position or phase is compared with any other image: not with a laser-off image of the same area, not between delays (none are left at +20 ps), and not between fluences (Fig. 4d compares domain walls, which are ~14 nm blurred envelopes). Fig. 5's groups are aligned by "Bragg-carrier phase locking", which removes a common shift.

Calculation, with the time average written as a visibility factor V = A_observed / A0:
- if a fraction p of cycles returns to one phase and the rest to random phases, V = p;
- if positions jitter with Gaussian rms s at period L = 9.7 nm, V = exp(−2π²s²/L²).

| rms jitter s (nm) | 0.5 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| V | 0.95 | 0.81 | 0.43 | 0.15 | 0.035 |

A0, the unpumped amplitude of the same area, is not reported, so visible fringes do not bound p or s. They do exclude fully random re-nucleation on every cycle.

**Literature.** Ref. 23 [C-004] mapped domain boundaries in real space under multi-pulse 343 nm excitation and saw them move at 1.15–2.3 mJ/cm², so position retention is not automatic; its conditions differ.

**Alternatives.** (a) The order is never fully destroyed: the contrast at +20 ps is lost while pinned seeds or lattice strain keep the phase (positions then repeat, but not by recovery from melting). (b) Only part of the cycles or of the depth recovers in register. (c) The +20 ps loss is partly instrumental (C-02). (d) Regions that never switch off contribute the pre-pump fringes.

**Standard practice.** Unpumped image before and after, same area, same dose, with phase-difference map (P-3, P-13).

**Strongest reading.** At 200 kHz and 0.75 mJ/cm², a fringe pattern with a reproducible position survives in the time average, so the stripes are not placed at random on each cycle.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3; Methods p. 16
- **Would settle it:** GPA phase-difference maps and amplitude ratio between laser-off and −65 ps images of one area.
- **Summary:** Visible fringes show partial registry only; positions and recovered fraction are never measured.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
