# Group D: Mixed ω_m±ω_c signals in TDBG

### D-01: Sign pattern of ω_m+ω_c

**Claim (verbatim).** "the sign of Vxyωm +ωc remains positive for fillings just below full-band occupation (ν ⪅ −4, 0, +4) and negative for fillings just above (ν ⪆ −4, 0, +4), independent of D/ϵ0" (p.13, Fig. 4a)

**Internal evidence.** At |D|>0.25 V/nm, ν = 0, the D>0 side shows both lobes; the D<0 side shows mainly the negative lobe. At ν = ±4 the lobes are near the noise of the ±0.7 µV scale but have the stated order.

**Literature.** None needed.

**Alternatives.** Noise; the pattern is also that of a derivative with respect to density.

**Standard practice.** Line cuts in ν at several D with repeat scatter (P-9).

**Strongest reading.** The stated pattern is visible at ν = 0, D>0, and weakly at ν = ±4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Would settle it:** Averaged line cuts across ν = -4, 0, +4 for both signs of D.
- **Summary:** Pattern holds where signal is visible; one lobe missing or weak elsewhere.

### D-02: ω_m+ω_c linear in drive and current

**Check.** Both cuts reach about -0.7 to -1 µV with scatter of ±0.15-0.2 µV and are compatible with straight lines through the origin; Ext. Fig. 3 (frequency) is compatible with linear too, with larger scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Noisy but compatible with linearity.

### D-03: Band-velocity and pseudo-field origin

**Claim (verbatim).** "These components are not captured within the conventional BCD framework but emerge naturally from the interplay between a strain-induced pseudo-electric field and the applied current." (p.11; Fig. 4 caption)

**Internal evidence.** Relative size: the applied field is of order 1 mV over a few µm, about 10² V/m; the pseudo-field estimate of C-02 is at most 8×10^-6 V/m, a ratio below 10^-7. A mixed second-order term is smaller than the pseudo-field's own linear voltage, about 10^-10 V over 10 µm, against about 1 µV observed.

**Literature.** Effective fields from time-dependent strain are established [C-001]. AC strain with AC current produces ω_c±ω_s voltages through ordinary elastoresistance [C-003].

**Alternatives.** Resistance modulated at ω_m and read with the current at ω_c. Through strain: Fig. 2f (0.5 Ω/V, 5 V amplitude) gives 2.5 Ω, about 0.1 µV at 98 nA, the order of the signals at ν = ±4; this route should not grow with ω_m, though the signal does (Ext. Fig. 3). Through pickup on a gate line, which does grow with ω_m: δV proportional to dR/dn, which changes sign across each resistance peak and is even in D, the pattern of Fig. 4a. Neither is tested.

**Standard practice.** Elastoresistance and pickup controls (P-11, P-10).

**Strongest reading.** A voltage linear in current and drive appears at ω_m±ω_c, even in D.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, Fig. 4a, Ext. Fig. 3, eq. (4); C-001; C-003
- **Would settle it:** Compare V^(ω_m±ω_c) with maps of dR_xy/dn and dR_xy/dV_piezo, and repeat with no strain reaching the device.
- **Summary:** Ordinary resistance modulation and mixing are not excluded; pseudo-field too small.

### D-04: Vanishing under a real field

**Claim (verbatim).** "These signals vanish identically in a time-reversal symmetric system when subjected to a real in-plane electric field" (p.13)

**Internal evidence.** 'These signals' are the zero-current ω_m Hall voltage and the 'band velocity-driven' ω_m±ω_c voltage. For two real fields, SI Table 2 has no band-velocity term at sum or difference frequencies, so that contribution does vanish. It does list Ω×E (dipole) terms there, and eq. (1) with E = E1 sin ω_m t + E2 sin ω_c t gives the same. So a Hall voltage at ω_m±ω_c as such does not vanish for real fields.

**Literature.** Second-order response to two frequencies is standard sum and difference frequency generation.

**Alternatives.** None needed.

**Standard practice.** Not applicable.

**Strongest reading.** The linear anomalous Hall and band-velocity contributions vanish for real fields in a time-reversal symmetric system; measured voltages at ω_m±ω_c can still arise from a real field at ω_m.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: eq. (1), p.7; SI section V.2, Table 2
- **Would settle it:** Wording limited to the band-velocity term, and a control that puts a real voltage at ω_m on the device.
- **Summary:** True for the band-velocity term; dipole terms from two real fields still appear at ω_m±ω_c.

### D-05: Pseudo-field expression

**Check.** Eq. (4) is the time derivative of the strain gauge potential with magnitude β/2a, as reviewed by Vozmediano et al. [C-001]. SI eqs. (42)-(44) and (62)-(63) give the same form, also without the factor ħ/e, and no strain per volt appears in the recovered pages.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard form up to constants.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
