# Group C: Zero-current signal and Berry-curvature coupling

### C-01: Finite V(ω_m) at zero current

**Check.** The zero-current voltage is about -15 µV in TDBG (Fig. 3h), mapped over (n, D) in Ext. Fig. 2b, and about -7.5 µV in BLG. The observation itself is clear.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in maps and line cuts in both devices.

### C-02: Evidence for pseudo-field coupling to Berry curvature

**Claim (verbatim).** "We also present direct experimental and theoretical evidence for coupling between pseudo-electric field and quantum geometry that results in an unusual dynamic strain-induced Hall response." (Abstract)

**Internal evidence.** The evidence is a zero-current voltage at ω_m. Size estimate: A = (ħ/e)(β/2a)u with β = 3 (generous; [C-001] gives about 2), a = 0.142 nm gives 7×10^-6 V s/m per unit strain; at ω = 2π×177 s^-1 and a generous strain amplitude of 10^-3, E = 8×10^-6 V/m, or 8×10^-11 V across 10 µm. An anomalous Hall response with σ_v up to 8e²/h (3×10^-4 S) and resistance up to 100 kΩ multiplies this by at most about 30, giving 2×10^-9 V against 5-15 µV observed. At ν = ±4, where R is about 10 kΩ (Fig. 2e), the gap is larger still. The recovered SI pages (sections IV-VI) give the same expression and no numerical estimate. Strain amplitude, width and σ_v are assumptions; the shortfall stays above 10^3 unless they are changed by that much.

**Literature.** Time-dependent strain induces valley-odd effective fields [C-001]; a current from this through the valley Hall response was predicted [C-011]. Neither work measured it.

**Alternatives.** Electrical coupling from the drive, also proportional to ω_m V_piezo; not excluded. Near neutrality the voltage is odd in D, as the proposed coupling predicts and simple pickup need not be. At ν = ±4 it keeps one sign from D>0 through D = 0 to D<0 (Ext. Fig. 2b), where a Berry-curvature Hall response should reverse unless static strain strongly breaks the symmetry relating ±D.

**Standard practice.** A magnitude estimate and an electrical-pickup control (P-13, P-10).

**Strongest reading.** A voltage at the drive frequency exists without applied current, odd in D near neutrality; its origin is not identified.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Ext. Fig. 2b, Fig. 2e, eq. (4); C-001
- **Would settle it:** A measured strain amplitude with the predicted voltage computed from it, and the same drive with no strain reaching the sample.
- **Summary:** The estimated pseudo-field is orders of magnitude too small and pickup is not excluded.

### C-03: Offset entirely pseudo-field

**Claim (verbatim).** "This offset reflects the intrinsic Hall voltage originating completely from the pseudo-electric field." (p.10)

**Internal evidence.** No calculation or measurement apportions the offset; 'completely' is asserted.

**Literature.** No source measures it.

**Alternatives.** As for C-02.

**Standard practice.** Needs exclusion of pickup (P-4).

**Strongest reading.** An offset exists.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p.10, Fig. 3h; C-001
- **Would settle it:** As for C-02.
- **Summary:** Attribution asserted without a test.

### C-04: Anomalous velocity from pseudo-field

**Check.** With Ω and the effective field both odd between valleys, the product is even, so the valley currents add. This matches the prediction of Vaezi et al. [C-011]. It is a statement about the model, not about the size of the effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Symmetry argument is correct.

### C-05: Distinct from pseudo-field coupling in prior work

**Check.** Zhao et al. describe a Hall voltage from the product of pseudo-electric and pseudo-magnetic fields of a surface acoustic wave [C-010], so the description of [33] is right. Whether the present signal originates from Berry curvature is judged under C-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cited work is described correctly; the contrast is one of proposed mechanism.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-10, C-02
- Registry changes made in this phase: none
