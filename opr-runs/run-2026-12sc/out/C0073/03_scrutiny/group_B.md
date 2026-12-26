# Phase 3: Group B, Kerr nonlinearity

### B-01: Kerr coefficient

**Claim (verbatim).** "From the power-dependent resonance shift, we extract a Kerr nonlinearity of K/2π ≈ −2 kHz/photon." (Abstract; Sec. III A; Fig. 2)

**Internal evidence.** Fig. 2b slope is about -2.67 MHz over 2650 photons, -1.0 kHz per photon, so K/2π = -2.0 kHz. Check from Fig. 2a at -67 dBm: P = 2.0e-10 W gives a photon flux P/(h f) = 3.3e12 per s; κc/2π = f/Qc = 65 MHz; n = (κc/2) x flux / (κ/2)^2 = 15 000 on resonance; shift (K/2) n = -15 MHz, against about -16 MHz read from the dips (91.213 to 91.197 GHz). The -63 and -61 dBm traces give -38 and -61 MHz predicted against -45 and -60 MHz read.

**Literature.** The convention (shift of K/2 per photon) follows from Eq. (2), rederived here.

**Alternatives.** Power-dependent heating would also lower the frequency. The line shapes and the jump at -61 dBm follow the Kerr model, which supports a reactive nonlinearity; no separate thermal test is shown.

**Standard practice.** The calibration is stated as ±3 dB (P-3). The uncertainty on K is judged in B-02.

**Strongest reading.** K/2π is about -2 kHz per photon at the nominal calibration, with about a factor of 2 either way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Fig. 2b
- **Summary:** The slope of Fig. 2b and an independent recomputation from Fig. 2a agree with about -2 kHz per photon at the nominal power calibration.

### B-02: Quoted uncertainty range of K

**Claim (verbatim).** "giving an estimated range of |K|/2π ≃ 1–3 kHz/photon." (Sec. III A, p. 4)

**Internal evidence.** The photon number is proportional to the assumed power, and K = 2 x shift / n, so K scales as 1/P. ±3 dB is a factor 10^(±0.3) = 2.0 and 0.50 in P. So |K|/2π runs from 2/2.0 = 1.0 to 2/0.50 = 4.0 kHz per photon. The stated upper end of 3 does not follow.

**Literature.** Not applicable.

**Alternatives.** A range of 1 to 3 would correspond to +3/-1.8 dB, which the paper does not state.

**Standard practice.** Propagate the stated calibration uncertainty (P-2).

**Strongest reading.** |K|/2π is about 1 to 4 kHz per photon for the stated calibration uncertainty.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A
- **Would settle it:** Redo the propagation: |K| scales as 1/P at fixed measured shift.
- **Summary:** A ±3 dB power error gives a factor of 2 either way, 1 to 4 kHz per photon.

### B-03: Kerr line-shape evolution

**Check.** Dips move from 91.213 to 91.153 GHz with increasing power, steepen on the low side, and jump at -61 dBm, as described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Fig. 2a shows the downward shift, asymmetry and jump.

## Group B summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
