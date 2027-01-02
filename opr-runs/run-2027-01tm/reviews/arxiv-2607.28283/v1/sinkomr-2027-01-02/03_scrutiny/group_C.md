# Group C: Magnetoresistance

### C-01: XMR magnitude

**Claim (verbatim).** "reaching maximum values of 17258% at 3 K under 14 T for H // c and 21881% at 2 K under 14 T for H // a, respectively." (§4, p. 6; Fig. 4d,f)

**Internal evidence.** Fig. 4d,f read about 1.7×10⁴ % and 2.2×10⁴ %, matching. Fig. 4a,b show the corresponding large low-temperature upturn. The values depend on a zero-field resistivity near 10⁻⁷ Ω cm that is barely resolvable on Fig. 4a–c and is not tabulated; no uncertainty or sample count is given.

**Literature.** Not needed for a measured value.

**Alternatives.** Contact geometry or inhomogeneous current can inflate MR in low-resistivity plates; the size and smooth field dependence make a qualitative artefact unlikely.

**Standard practice.** Quote ρ0, RRR and repeat crystals; these are optional for the existence of the effect.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4 shows these transverse MR values.

### C-02: XMR criterion

**Check.** The review cited as [9] sets 10³ % as the XMR threshold [C-005] (the '103%' is a lost superscript); Fig. 4d shows no saturation to 14 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Above the 10^3 % threshold used in the cited review.

### C-03: Orbital origin of positive MR

**Claim (verbatim).** "The always-positive MR indicates that the orbital motion of charge carriers under the Lorentz force is dominant" (§4, p. 6)

**Internal evidence.** The transverse MR is positive and grows steeply with field at low temperature.

**Literature.** [C-005] treats XMR as an orbital effect.

**Alternatives.** The sign alone does not exclude spin scattering: field-induced disorder in an antiferromagnet can also give positive MR.

**Standard practice.** A Kohler analysis would support it.

**Strongest reading.** The very large low-temperature transverse MR is most naturally orbital.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Kohler scaling across temperatures.
- **Summary:** Sound for the large low-temperature MR, not from its sign alone.

### C-04: Where negative MR appears

**Claim (verbatim).** "The NMR features emerge under high magnetic fields below TN and persist over the full magnetic field range slightly above TN" (§4, p. 7; Fig. 4d–g)

**Internal evidence.** At 25 K the longitudinal MR is negative at all fields (about −7 % for H∥I∥b, Fig. 4e). Below TN the longitudinal MR stays positive relative to zero field: for H∥I∥b at 3 K it rises to about 160 % near 7 T and ends about 140–150 % (Fig. 4d, plotted ×100). For H∥I∥c at 5 K it peaks near 220 % at 5.3 T, drops to about 130 % by 7 T and is then nearly flat (Fig. 4g). Fig. 4f 'recal.' subtracts the maximum, which turns these positive values into negative ones.

**Literature.** None needed.

**Alternatives.** A step down at the metamagnetic transitions (A-01) is an ordinary spin-scattering effect.

**Reply from the paper.** The Fig. 4f caption says that the below-TN values are recalculated by setting the maximum to zero, and the claim speaks of 'NMR features' emerging at high field, which Fig. 4d,g show. The reader can therefore see what is meant; whether the fall is an anomaly effect is judged under C-05.

**Standard practice.** State that below TN this is a decrease from a maximum, not negative MR.

**Strongest reading.** Negative longitudinal MR above TN; below TN a positive MR with a partial fall above a peak field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e,f,g
- **Would settle it:** Plot unmodified ρ(B)/ρ(0) for both longitudinal geometries at several temperatures.
- **Summary:** Below TN the longitudinal MR is positive; only its fall from a peak is negative-going.

### C-05: Chiral-anomaly origin

**Claim (verbatim).** "This strongly supports the interpretation that the NMR is associated with magnetic-field-induced Weyl points through the chiral anomaly effect." (§4, p. 7; abstract)

**Internal evidence.** The support is that negative-going MR appears only for H∥I. No fit of the field dependence, no angle dependence in the main text and no Weyl-point calculation for in-plane magnetization are given. For H∥b the paper's own account is that the field up to 14 T leaves the antiferromagnetic state almost unaffected apart from removing quadrupole order (§2), and that CAFM preserves PT and has no Weyl points (§3). The negative MR is also seen at 25 K, above TN, and below TN is a step near the transition fields followed by a plateau (Fig. 4g), not a growing B² conductivity.

**Reply from the paper.** Negative MR appears only for H∥I, for two current directions (Fig. 4e,g), and for H∥c∥I the field direction is the one for which Weyl points are computed (Fig. 3c); the abstract calls the effect only 'chiral-anomaly-like'. This keeps the anomaly as a possible reading, which is plausibility and not support. It does not establish the attribution, which §7 carries into the conclusions as the origin of the effect: at 5 K the H∥c curve is flat, not falling, in the saturated state above about 7 T (Fig. 4g), and for H⊥I a large positive orbital MR would hide any isotropic spin-disorder term. For H∥b, §4 (p. 7) ascribes PT breaking to suppression of the NCAFM state, while §2–§3 say the antiferromagnetic state survives to 14 T and that CAFM preserves PT.

**Literature.** Shon et al. [C-001] fit a B² magnetoconductivity term in GdB4; no analogous test is made here. Liang et al. [C-003] set out the spine/edge test for current jetting, which the paper says it did.

**Alternatives.** (1) Suppression of spin-disorder scattering: the zero-field resistivity falls from about 5.6×10⁻⁶ Ω cm at 25 K to about 2×10⁻⁷ Ω cm at 2 K (Fig. 4c), so magnetic scattering is large, and field alignment lowers it above TN. (2) Loss of domain or transition-region scattering at the metamagnetic steps. (3) Current jetting, addressed only in the supplement. Nothing shown excludes (1) or (2).

**Standard practice.** A chiral-anomaly claim normally shows sharp angle dependence, a B² magnetoconductivity over a field range, jetting tests and Weyl points in the actual magnetic state (P-11).

**Strongest reading.** Negative-going longitudinal MR, seen only for H∥I and compatible with a chiral anomaly, is observed in DyB4; its origin is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: §2–§4; Fig. 4d,e,g; C-003
- **Would settle it:** Longitudinal ρ(B,θ) in the fully polarized state compared with spin-disorder expectations (temperature and M² scaling), plus a Weyl calculation for each field direction.
- **Summary:** Spin-disorder and transition effects are not excluded, and no Weyl points are shown for the in-plane case.

### C-06: Current jetting excluded

**Claim (verbatim).** "The current-jetting effects can be excluded based on the angular-dependent MR measurements (Figure S15) and the observation of NMR in both spine and edge contact geometries (Figure S17)." (§4, p. 7)

**Internal evidence.** Only the statement is in the main text.

**Literature.** The spine/edge comparison is the test of Liang et al. [C-003]: both voltages should fall.

**Alternatives.** Current jetting.

**Standard practice.** The right test is named.

**Strongest reading.** Not judgeable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §4 (figures not supplied); C-003
- **Would settle it:** Figures S15 and S17.
- **Summary:** The evidence is in the missing supplement.

### C-07: GdB4 precedent

**Check.** Shon et al. (read as arXiv:1911.02754v1) report large MR and chiral-anomaly-induced negative MR for H∥[001] in GdB4 [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shon et al. report both.

### C-08: Coexistence is intrinsic

**Claim (verbatim).** "These results indicate that the coexistence of XMR and chiral-anomaly-like NMR is an intrinsic magneto-transport response of DyB4." (§4, p. 7)

**Internal evidence.** Large transverse MR and a longitudinal negative-going MR are both measured on the same compound.

**Literature.** None.

**Alternatives.** See C-04 and C-05.

**Standard practice.** As for C-05 and C-06.

**Strongest reading.** XMR (transverse) and negative MR (longitudinal, above TN) both occur in DyB4; the chiral-anomaly character is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 4
- **Would settle it:** The tests listed under C-05.
- **Summary:** Coexistence of the two signals stands; their chiral-anomaly character does not.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
