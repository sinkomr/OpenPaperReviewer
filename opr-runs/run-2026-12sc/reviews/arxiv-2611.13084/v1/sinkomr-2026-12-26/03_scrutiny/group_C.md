# Group C: Alternative explanations

### C-01: Second-harmonic generation excluded by an 18 GHz cut-off

**Claim (verbatim).** "the experimental broadband measurements show that the cut-off frequency is located around 18 GHz at zero magnetic field, thus, disallowing the SHG of the pump mode from the very beginning." (Sect. III)

**Internal evidence.** No broadband trace is shown anywhere. The Fig. 6 caption says the high-frequency setup used a room-temperature amplifier with range 6–18 GHz, so a transmission edge near 18 GHz is at the edge of the measurement chain and could be the amplifier's, not the device's. The text gives the probed range as 6–20 GHz. The three-mode model's own parameters give a SNAIL plasma frequency of 40 GHz at zero flux and 27.6 GHz at its minimum, and a line frequency 1/(2π√(LCg)) of 27 GHz at zero flux (calculation: L = 0.346 nH, CS = 45.3 fF, Cg = 100 fF), so under that model a 24 GHz second harmonic would propagate at zero field. The multi-mode model instead assumes an 18 GHz minimum plasma frequency.

**Literature.** Second-harmonic and up-conversion losses in SNAIL 3WM lines are established and are usually suppressed by dispersion engineering [C-005], [C-006].

**Alternatives.** The observed edge may be the amplifier band limit, or the SHG may be present and reduce gain at low flux. Nothing shown excludes either.

**Standard practice.** Show the broadband transmission with a through-line reference, or measure the 2fp output directly (P-5, P-7).

**Strongest reading.** Not established from what is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sect. III p.4; Fig. 6 caption p.11; App. B p.13; C-005
- **Would settle it:** referenced S21 from 6 to beyond 24 GHz with a chain flat past 20 GHz, or a measurement of power at 2fp.
- **Summary:** No data shown, and the stated 18 GHz coincides with the amplifier's upper limit.

### C-02: Photonic gap near the pump excluded

**Check.** The claimed absence of flux-tunable resonances rests on broadband measurements that are not shown. Fig. 4a shows transmission only to 13 GHz, as a pumped-to-unpumped ratio, which would cancel an unpumped stop band.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sect. III p.4, Fig. 4a
- **Would settle it:** unpumped S21 and S11 near 10–12 GHz against flux.
- **Summary:** The measurements cited are not presented.

## Group C summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
