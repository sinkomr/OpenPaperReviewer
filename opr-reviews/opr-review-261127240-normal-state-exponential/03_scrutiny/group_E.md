# Group E: Longitudinal field

Re-read before this group: Sec. III.D, Fig. 6 (re-rendered at 200 dpi), Sec. IV.B.1 (LF paragraph), Sec. V, Fig. 3(b).

### E-01: LF of order 1 mT strongly reduces the 2 K relaxation

**Check.** Fig. 6(b), sample B at 2 K: ΛLF ≈ 0.036 µs^-1 at 0.075 mT, ≈0.027 at 0.2 mT, ≈0.011 at 0.5 mT, ≈0.007 at 1 mT, ≈0.006 at 5 mT, ≈0-0.004 at 45-200 mT. As described. The 0.075 mT value agrees with ΛZF at 2 K in Fig. 3(b) (≈0.037 µs^-1).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Normal-state LF data show static or quasistatic fields

**Claim (verbatim).** "To summarize, the normal-state LF-µSR measurements provide strong evidence that the exponential relaxation originates from static or quasistatic local fields." (Sec. III.D, p. 7)

**Internal evidence.** A relaxation of Λ ≈ 0.036 µs^-1 corresponds to a field width of order Λ/γµ ≈ 0.036/(0.8516 µs^-1 per mT) ≈ 0.04 mT. Decoupling of a static distribution is expected once the LF is several times that width; Fig. 6(b) shows most of the relaxation gone by 0.5-1 mT, about 10-25 times the width. A fast-fluctuating source with this Λ would not be decoupled by such small fields. The reasoning is standard.

**Literature.** Refs. [36], [37] were not opened in this run; the argument above does not depend on them.

**Alternatives.** Static nuclear dipolar fields also decouple at ~1 mT; LF alone does not separate nuclear from electronic static fields (P-24). This does not affect the claim, which is only about static vs dynamic.

**Standard practice.** P-24: LF scan to classify static vs dynamic fields is the standard test, done here in the normal state.

**Strongest reading.** As stated, for the relaxation present at 2 K (above TΛ).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(b), Fig. 3(b)

### E-03: Fields are static once the low-temperature relaxation has developed

**Claim (verbatim).** "The observed LF decoupling therefore indicates that, once the low-temperature relaxation has developed, the fields sensed by the muons are predominantly static or quasistatic on the µSR time scale." (Sec. IV.B.1, p. 8)

**Internal evidence.** The sentence cites the 2 K data ("the relaxation is rapidly suppressed by small longitudinal fields at 2 K"). At 2 K sample B is above both Tc and TΛ (≈1.04 K): the low-temperature relaxation has not developed there. Below TΛ, the only LF data are at 50 mK and 1.0 K in the superconducting state (Fig. 6(a)), where ΛLF rises from ≈0.085 µs^-1 at 0.075 mT to ≈0.27 µs^-1 at 2 mT before falling to ≈0 at 45 mT. The paper itself says these data cannot be cleanly separated from vortex and geometrical-barrier effects (Sec. III.D). The low-field values also do not match ZF: at 50 mK, ΛLF(0.075 mT) ≈ 0.085 µs^-1 vs ΛZF ≈ 0.06 µs^-1 (Fig. 3(b)); at 1.0 K, ≈0.055 vs ≈0.035 µs^-1, so even the smallest LF already changes the relaxation below Tc. The only fact the data give for the low-temperature state is that 45 mT and above suppress the relaxation, which a static distribution of ≈0.1 mT width would also show but which does not exclude slow dynamics. No LF data exist at 80 mT TF conditions or in the normal state below TΛ.

**Literature.** Not needed.

**Alternatives.** Slowly fluctuating moments that freeze progressively (which the paper itself raises in Sec. V); dynamics on the scale that LF of 1-50 mT would reveal.

**Standard practice.** P-24, P-31: static vs dynamic must be shown for the component claimed, in the state claimed.

**Strongest reading.** The normal-state relaxation above TΛ is static (E-02); the enhanced component below TΛ is suppressed by LF ≥ 45 mT, which is compatible with static fields but not a demonstration.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), Fig. 6(b), Fig. 3(b), Sec. III.D
- **Would settle it:** a ZF and low-LF scan below TΛ in a crystal whose superconductivity is suppressed without a field (for example a La-substituted or disordered crystal with Tc below TΛ), so that decoupling of the developed low-temperature component can be measured without vortices.

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03
- Registry changes made in this phase: none
