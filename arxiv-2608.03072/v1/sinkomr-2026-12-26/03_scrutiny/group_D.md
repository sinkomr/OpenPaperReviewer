# Phase 3: Group D, Temperature and field

### D-01: asymmetric peaks

**Check.** Fig. 3A: peaks near +3.77 and −3.38 mA at the lowest temperature, taller on the positive side.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3A
- **Summary:** Visible in Fig. 3A.

### D-02: BCS temperature dependence

**Check.** The fitted function is not stated, and the points at 5.5 and 6.2 K lie off the curve. Ref 52 [C-005] gives an empirical Ic(T) law for Ta2Pd3Te5 (preprint), not a BCS critical-current law.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B; C-005
- **Would settle it:** The fit formula, parameters and a reference for critical-current depairing.
- **Summary:** Fit unspecified and the cited work does not supply it.

### D-03: all vanish at Tc

**Check.** In Fig. 3B ΔIc and η reach zero by 5.5 K, where the mean Ic is still 1.92 mA; the last point, 6.2 K, has Ic = 1.60 mA, and Tc is not stated. Only the decrease of Ic is shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3B
- **Would settle it:** Data up to Tc.
- **Summary:** ΔIc and η vanish; Ic is not followed to zero.

### D-04: values at 7.6 GPa

**Claim (verbatim).** "Temperature dependence of the critical current Ic, the asymmetric critical current ΔIc (ΔIc=Ic+-|Ic-|) and SDE efficiency η at 7.6 GPa." (Fig. 3B caption, p. 4)

**Internal evidence.** Fig. 3B gives η ≈ 5.2 % (ΔIc ≈ 0.375 mA) at 1.6 K and 4.5 % (0.32 mA) at 2.2 K. Fig. 2A at 7.6 GPa and 1.8 K gives Ic+ 3.67, |Ic−| 3.46 mA: ΔIc ≈ 0.21 mA, η ≈ 3.0 %. The difference of about 0.13 mA is several times the reading uncertainty (about 0.02 mA). The mean Ic agrees (3.57 mA).

**Literature.** None.

**Alternatives.** The two may be different cooldowns or Ic criteria (dV/dI peak versus V-I step); the paper does not say.

**Standard practice.** P-3, P-9, P-11.

**Strongest reading.** A zero-field η of a few per cent at 7.6 GPa that falls with temperature; its value is reproducible only to a factor of about 1.7.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2A, 3A, 3B
- **Would settle it:** Both data sets with cooldown labels, and repeated sweeps.
- **Summary:** Two figures give different η at the same pressure and nearly the same temperature.

### D-05: Ic falls with field

**Check.** The colour map of Fig. 3C shows the dV/dI ridge moving inward with |B| for both polarities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3C
- **Summary:** Trend visible in the map.

### D-06: polarity robust across fields

**Check.** Fig. 3D has ΔIc ≈ −0.009 mA at +1000 and −1000 Oe, and the same paragraph states that ΔIc reverses sign there. The narrower statement, positive at all fields up to 400 Oe, is what the points show.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 3D
- **Would settle it:** Points between 400 and 1000 Oe with scatter.
- **Summary:** The paper's own figure and next sentences show reversal at ±1000 Oe.

### D-07: peak at zero field

**Check.** Fig. 3D: 0.225 mA at 0 Oe against at most 0.105 mA elsewhere. The zero-field point is single and the drop occurs within 50 Oe.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Summary:** As plotted.

### D-08: even in B

**Claim (verbatim).** "upon applying an out-of-plane magnetic field (B), the SDE exhibits even-in-B behavior" (abstract, p. 2)

**Internal evidence.** Fig. 3D, ΔIc in mA at +B and −B (reading ±0.003): 50 Oe 0.105 / 0.055; 100 Oe 0.050 / 0.016; 150 Oe 0.030 / 0.016; 200 Oe 0.019 / 0.017; 250 Oe 0.039 / 0.021; 300 Oe 0.030 / 0.035; 350 Oe 0.036 / 0.029; 400 Oe 0.023 / 0.014; 1000 Oe −0.009 / −0.009. The odd part, (ΔIc(+B) − ΔIc(−B))/2, is 0.025 mA at 50 Oe against an even part of 0.080 mA. The plot has no field points between 0 and ±50 Oe.

**Literature.** Ref 10 reports a field-odd diode in ambient NbSe2 [C-002].

**Alternatives.** A field offset (remanence of the magnet) of some Oe would shift a sharp peak and produce this asymmetry; an intrinsic odd component would also. Neither is examined.

**Standard practice.** P-3: no error bars or repeats; P-13: no decomposition into even and odd parts.

**Strongest reading.** ΔIc is dominated by a part that does not change sign with B; at 50-100 Oe it also has an unequal part of 30-50 % of the even part.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Would settle it:** Fine field steps near zero, both sweep directions, repeated, with the field zero calibrated in situ and the even and odd parts plotted.
- **Summary:** At ±50 and ±100 Oe the two signs differ by factors of 2 and 3.

### D-09: contrasts with ambient film

**Check.** Ref 10 [C-002] reports a diode that is odd in the out-of-plane field and zero at zero field; Fig. 3D is mainly even. The devices and temperatures differ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3D; C-002
- **Summary:** The contrast in symmetry is real.

### D-10: vanishes above 1000 Oe

**Check.** Fig. 3D has no points above 1000 Oe or between 400 and 1000 Oe, and at 1000 Oe the plotted ΔIc is not zero. No upper critical field is reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3D
- **Would settle it:** ΔIc beyond 1000 Oe and Hc2 at 9.2 GPa.
- **Summary:** No data in the range described.

### D-11: reversal and finite momentum

**Check.** The reversal is two points of −0.009 mA, smaller than the point-to-point variation (about 0.02 mA) between neighbouring fields, with no error bars. No calculation links it to finite-momentum pairing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D
- **Would settle it:** Repeated measurements at and above 1000 Oe.
- **Summary:** The sign change is not resolved from scatter.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
