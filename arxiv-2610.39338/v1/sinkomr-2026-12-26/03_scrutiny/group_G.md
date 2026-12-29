# Phase 3: Group G, Implications and estimates

### G-01: Low coverage makes the detector loss-sensitive

**Claim (verbatim).** "the low surface coverage causes the detector to be particularly susceptible to loss mechanisms in the substrate and surface" (Sec. VI)

**Internal evidence.** Follows from Eq. B11 and Fig. 12: with area fraction of order 10⁻³, losses of order 10⁻³ per encounter compete directly with absorption.

**Literature.** Ref. [9] reaches the same design direction [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Model-based, as stated.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B, Fig. 12; C-002
- **Summary:** Follows from the paper's absorption-loss estimate.

### G-02: Thicker absorber needed

**Check.** Eqs. B1–B3 give p_abs ≈ 0.1 f_abs for 30 nm Al, rising with thickness. The design advice follows; it is a recommendation, not a tested result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. B
- **Summary:** Follows from the absorption estimate.

### G-03: Resolution gain at higher temperature

**Claim (verbatim).** "it seems likely that operating these at elevated substrate temperature would provide resolution enhancements" (App. F.5)

**Internal evidence.** No noise spectrum or resolution is measured at any temperature. The paper says further study of baseline resolution and GR noise is needed.

**Literature.** None.

**Alternatives.** Noise may rise with temperature as fast as or faster than responsivity.

**Standard practice.** Noise-equivalent energy against temperature.

**Strongest reading.** Response and bandwidth increase with temperature; the effect on resolution is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. F.5
- **Would settle it:** Noise spectra and pulse resolution against temperature.
- **Summary:** No noise data support a resolution statement; the paper flags further study.

### G-04: Appendix B prompt fraction

**Claim (verbatim).** "we find that fprompt ∼ 3% in conjunction with the 0.2% loss from above" (App. B.3)

**Internal evidence.** With f_abs = 1: η0 = 3.2e-3, p_abs,∞ = 5.0e-5, p_loss = 2e-3, so η_prompt = 3.2/(3.2+2) = 0.615 and η_ph = 0.0244. ε = 1/(1 + f (η_prompt/η_ph − 1)) = 0.34 gives f = 1.94/24.2 = 8%. In the limit of small f_abs the same equations give about 3.1%, and about 3.6% at f_abs = 0.1. So the quoted value follows only for f_abs of about 0.1 or less, which the text allows (0 < f_abs < 1) but does not state.

**Literature.** None.

**Alternatives.** An unstated f_abs.

**Standard practice.** State inputs.

**Strongest reading.** The toy model can reproduce 0.34 with a prompt fraction of a few to 8% depending on f_abs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. B7, B10, B11, B13, B15
- **Would settle it:** Stating f_abs.
- **Summary:** 3% follows only for f_abs of about 0.1 or less; f_abs = 1 gives 8%.

## Group G summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
