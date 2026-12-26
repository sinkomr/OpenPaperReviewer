# Scrutiny, group B: low-frequency magnetics and deflection

### B-01: stripe domains

**Check.** The Kerr images show stripes a few um wide. The out-of-plane component is inferred from in-plane contrast and from the established behaviour of thick films with weak perpendicular anisotropy (textbook [21], not opened in this run); no OOP-sensitive image is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Summary:** Stripe contrast is visible in the Kerr images and is expected for 800 nm permalloy.

### B-02: three reversal regions

**Check.** Fig. 2(a) shows the three regimes described. The text gives the region (i) boundary as 13.5 mT while the figure draws it near 12.5 mT; this does not affect the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The loop saturates near 15 mT, has coercivity of order 1-2 mT and a distinct steep section.

### B-03: hysteresis-free

**Claim (verbatim).** "exhibit an almost linear, hysteresis-free switching behavior at low frequencies" (Sec. III)

**Internal evidence.** Read from Fig. 2(a) (about +/-0.05 in M, +/-0.5 mT): at zero field the decreasing branch is near +0.5 and the increasing branch near -0.45 in normalized units; the branches stay separated from about -5 to +4.5 mT; the slope changes by a large factor between the central jump and the approach to saturation. That is neither hysteresis-free nor linear. The text of Sec. II B itself describes different field ranges for increasing and decreasing sweeps. Appendix S1 reports 'an almost perfect harmonic motion' of the beam at 1 MHz, fitted with a slightly anharmonic oscillator (Fig. S1). That speaks for a near-linear response at that drive amplitude, but a phase lag or minor loop cannot be seen without the current recorded as a reference, so it does not show the absence of hysteresis.

**Literature.** Not a literature question.

**Alternatives.** The device under current drive might follow a narrower minor loop, or the yoke-averaged Kerr signal may differ from the pole gap. Neither is measured: no deflection-versus-current curve is shown.

**Standard practice.** Linearity and hysteresis of a deflector are shown as deflection against drive (P-8).

**Strongest reading.** Not counted as headline: neither title nor abstract rests on it. The pole pieces are magnetically soft, with coercivity of only a few mT or less, and the 1 MHz beam motion is close to sinusoidal at the drive used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a)
- **Would settle it:** Deflection angle versus instantaneous drive current over one low-frequency cycle, up and down, at the operating amplitude.
- **Summary:** Fig. 2(a) shows an open pole-piece loop with remanence about half of saturation; the near-harmonic 1 MHz beam motion does not test hysteresis.

### B-04: deflection angle

**Claim (verbatim).** "The deflectors provide beam deflection angles of 300 µrad at 80 keV" (Sec. III; Fig. 2(b))

**Internal evidence.** Fig. 2(b): 300, 305, 311, 319, 306 urad at 10, 25, 50, 75, 100 MHz. The angle is the full (peak-to-peak) extent of the trace, per the arrow in the first inset. One device, nominal current 125 mA. No uncertainty or camera-length calibration is stated. Order of magnitude: theta = e*B*L/p with p = 1.59e-22 kg m/s at 80 keV gives B*L = 3e-7 T m, for example 0.4 T over 0.8 um, below the 1 T saturation of permalloy.

**Literature.** Not needed.

**Alternatives.** An error in camera length would rescale all angles; none is indicated.

**Standard practice.** State calibration and uncertainty (P-9); not required to establish the order of magnitude.

**Strongest reading.** The claim as written, as a peak-to-peak angle at low frequency and stated drive.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Summary:** Fig. 2(b) shows 300-320 urad peak-to-peak from 10 to 100 MHz at nominal 125 mA.

### B-05: flat response below 1 GHz

**Claim (verbatim).** "The ED measurements (Fig. 2 (b)) show a constant deflection power below 1 GHz" (Sec. II B; Fig. 2(b))

**Internal evidence.** Fig. 2(b): 300-320 urad up to 100 MHz, then 247, 253, 259 urad at 250, 500, 750 MHz.

**Literature.** None.

**Alternatives.** The dip may come from the RF path (A-04).

**Standard practice.** Normalize to measured current (P-5).

**Strongest reading.** The deflection stays within about 25% of its low-frequency value up to 750 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(b)
- **Would settle it:** Deflection per measured ampere versus frequency with repeatability error bars.
- **Summary:** Below 1 GHz the angle varies between about 247 and 319 urad, a drop of some 20%, so it is roughly flat rather than constant.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
