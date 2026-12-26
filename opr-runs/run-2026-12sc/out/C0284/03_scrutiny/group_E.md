# Phase 3: Group E, Scan rate

### E-01: ideal hardware speed-up

**Claim (verbatim).** "this combination yields an ideal hardware scan-rate enhancement of 20.0-fold over copper" (Results, p. 12; Table 4)

**Internal evidence.** 0.868 × 1.794 × 1.778 × 4.602 × 0.991 × 1.748 = 22.1; × 0.905 = 20.0. Every factor recomputes.

**Literature.** Copper inputs agree with [C-001] (1.12 L, C = 0.45, 7.2 T). Its two runs had Tsys of 220 and 260 mK, the latter from poor thermal contact, so the 234 mK average includes a fault.

**Alternatives.** Using 220 mK lowers the noise factor from 1.75 to 1.55.

**Standard practice.** Quote an uncertainty and say that the ratio compares two set-ups, not two materials (P-2, P-17).

**Strongest reading.** The two set-ups differ by about 20 in the figure of merit before baseline losses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 4; C-001
- **Summary:** The product of the tabulated factors is 20.0.

### E-02: 8.3-fold analysis-adjusted scan rate

**Claim (verbatim).** "corresponding to an estimated 8.3-fold improvement in the analysis-adjusted scan-rate figure of merit" (Abstract)

**Internal evidence.** The abstract sentence gives a 180 mK noise temperature and fivefold QL, 'corresponding to' 8.3-fold; Table 4 and Results p. 12 list every factor, and they recompute. Quality factor, coupling and linewidth give 4.602 × 0.991 × 0.905 = 4.1. Volume (1.79), form factor (1.78), field (0.87) and noise temperature (1.75) give 4.8. The baseline penalty is 0.417. No uncertainty is given. The listing abstract says ∼8.4.

**Literature.** The copper set-up was a different split cavity, with a degraded Q and one run with poor thermal contact (260 mK) [C-001].

**Alternatives.** The volume and form-factor gains come from cavity design, and the noise gain from receiver and thermal conditions; none is shown to need a superconductor. The heavier filter loss (0.517 against 0.80) may follow from the narrower cavity, which the paper does not test; charging all of it to Q leaves a Q-related factor of 1.7, charging none leaves 4.1. The better copper run alone (220 mK) lowers the total to about 7.3.

**Standard practice.** Compare at matched geometry, field and noise, or list the material and design factors separately (P-17).

**Strongest reading.** As a comparison of this system with the 2020 copper set-up, about 8-fold; the quality factor accounts for 1.7 to 4.1. It is not a ratio against conventional copper haloscopes in general (Fig. 5 legend).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 4; Abstract; C-001
- **Would settle it:** A copper cavity of the Architecture B geometry and tuner run in the same receiver.
- **Summary:** The arithmetic holds for two different set-ups, one a degraded copper reference; non-quality factors contribute as much as quality factor or more.

### E-03: HTS cavities dramatically accelerate the search

**Claim (verbatim).** "This combined hardware and operational speedup confirms that strain-controlled conductive-backed HTS cavities dramatically accelerate the search for QCD axion dark matter." (Results, p. 12)

**Internal evidence.** Same numbers as E-02. The quality-factor terms supply about 4 before baseline losses, and 1.7 if the whole filter penalty is charged to them; other factors supply 4.8.

**Literature.** See E-02 [C-001].

**Alternatives.** Volume, form factor and noise temperature differ for reasons independent of the surface material.

**Standard practice.** Factor separation (P-8, P-17).

**Strongest reading.** The HTS walls raise the loaded Q fivefold, a useful but moderate scan-rate gain with the present analysis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 4; C-001
- **Would settle it:** The matched comparison of E-02.
- **Summary:** The speed-up over the old set-up is large, but about half or more of it does not come from the superconductor.

### E-04: linear scan-rate gain at ultra-high Q

**Claim (verbatim).** "Crucially, in the ultra-high-QL regime (x ≫ 1), F(x) remains strictly linear in QL, confirming that cavity quality factor enhancements continue to yield an unsuppressed linear scan-rate advantage" (Methods, p. 19)

**Internal evidence.** F(x) = x(1 + x²)^0.5/(1 + x) does tend to x for large x, as algebra.

**Literature.** Cervantes et al. obtain a rate proportional to QL also beyond the halo linewidth [C-005]. Kim et al., cited by the paper, obtain a rate proportional to QL Qa/(QL + Qa), which saturates [C-006].

**Alternatives.** The difference lies in how noise bandwidth and tuning step are treated; the effective-width product rule (Eq. 15) is a near-resonance approximation.

**Standard practice.** State the assumptions behind 'strictly linear'.

**Strongest reading.** The linear advantage holds under the assumptions of [C-005]. At x = 0.15, this work's case, the two treatments differ by about 1% (0.879 against 0.870).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 19; C-005; C-006
- **Would settle it:** A Monte Carlo of an injected signal through the analysis at QL above Qa.
- **Summary:** Linearity at high QL depends on the noise and tuning assumptions; another cited treatment saturates.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
