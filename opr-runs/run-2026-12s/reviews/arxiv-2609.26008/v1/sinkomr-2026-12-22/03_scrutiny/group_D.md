# Group D: Voltammetry and scan rate

### D-01: KCl voltammetry

**Check.** KCl currents are largest in all three panels. For FeHCF the KCl separation is about 0.13 V (0.31/0.18 V), LiCl about 0.10 V. For CoHCF and NiHCF the KCl peaks are weak or absent on the anodic side and lie on a rising current near 0.6 V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a–c, p. 16
- **Would settle it:** A table of peak potentials and currents.
- **Summary:** KCl gives the largest currents; it does not give the smallest peak separation in every case.

### D-02: LiCl peak separation

**Check.** Fig. 5a: LiCl peaks near 0.30 and 0.20 V (about 0.10 V, reading uncertainty ±0.03 V for these weak peaks); KCl near 0.31 and 0.18 V (0.13 V).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, p. 16
- **Would settle it:** Peak potentials for each curve.
- **Summary:** The LiCl FeHCF peak separation is no larger than that of KCl.

### D-03: the NiHCF b-value

**Claim (verbatim).** "NiHCF exhibits a markedly lower apparent exponent (b ≈ 0.29)" (§3.4.1, p. 9)

**Internal evidence.** Fig. 7 plots NiHCF log j = −2.23, −2.02, −2.05 at 10, 25, 50 mV/s, that is j = 0.0059, 0.0097, 0.0090 mA/cm². Fig. 6c shows anodic peaks of about 0.008, 0.016 and 0.032 mA/cm² (±0.002) at those rates, the last one marked by a dot. b = ln(0.032/0.008)/ln 5 = 0.86; the reading range gives about 0.7–1.1. The marked cathodic peak at 50 mV/s (0.037) is also about four times the plotted value, and reaches 0.132 at 100 mV/s, so that branch gives no low b either. Fig. 7 has no uncertainties; a fit of its NiHCF points gives 0.28 ± 0.18.

**Literature.** No outside source needed: Eq. (1) of the paper defines i as the peak current.

**Alternatives.** Heights above a local baseline could come near the plotted values, but §2.3 states that no baseline correction was applied, and such heights show no clear trend. A different trace, cycle or normalisation in Fig. 7 is not stated.

**Standard practice.** Peak currents, baseline treatment and cycle number should be tabulated (P-13, P-20).

**Strongest reading.** NiHCF has weak, broad peaks on a sloping current; its b is not 0.29 by the paper's stated procedure.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: §2.3, p. 3; paper: Fig. 6c, p. 16; paper: Fig. 7, p. 17
- **Would settle it:** The raw voltammograms with a table of the peak currents used, for anodic and cathodic branches.
- **Summary:** The NiHCF peaks in Fig. 6c grow about fourfold from 10 to 50 mV/s (b ≈ 0.9), not as Fig. 7 plots them.

### D-04: NiHCF peaks at high rate

**Claim (verbatim).** "broad, poorly defined redox peaks that progressively disappear at higher scan rates" (§3.4.1, p. 9)

**Internal evidence.** In Fig. 6c the cathodic peak at about 0.55 V goes from barely visible at 10 mV/s to 0.037 mA/cm² at 50 and 0.132 mA/cm² at 100 mV/s. At 100 mV/s the anodic feature is a shoulder near 0.40 V on the rising current.

**Literature.** None needed.

**Alternatives.** Only the anodic side loses definition, because of the rising upper-limit current.

**Standard practice.** The 100 mV/s NiHCF point is left out of Fig. 7 without a stated rule (P-8).

**Strongest reading.** The anodic NiHCF maximum turns into a shoulder at 100 mV/s (Fig. 6c), which leaves no anodic maximum for that rate; the cathodic peak does not disappear. The consequence for b is judged under D-03.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6c, p. 16
- **Would settle it:** State the rule for dropping the 100 mV/s point.
- **Summary:** The anodic peak fades to a shoulder at 100 mV/s; the cathodic peak grows and is strongest there.

### D-05: b and disorder

**Claim (verbatim).** "The progressive decrease in b from FeHCF to NiHCF therefore indicates increasing transport dispersion associated with structural disorder" (§3.4.1, p. 9)

**Internal evidence.** The premise fails (D-03). Even with correct b values, b < 0.5 has several causes (uncompensated resistance, moving peak potential, baseline, small electroactive fraction); currents differ by about 10 to 100 times or more between FeHCF and the others (Fig. 6), so the films do not contain comparable electroactive material.

**Literature.** Sweep-rate analysis is used to separate capacitive from diffusion-controlled charge [C-003, abstract], not to measure disorder.

**Alternatives.** iR drop, film degradation during repeated sweeps (which §3.4.1 reports), redox couples near the window edge, different metal redox chemistry.

**Standard practice.** Would need electroactive coverage, iR treatment and disorder varied at fixed metal (P-5, P-6).

**Strongest reading.** The three films behave very differently in voltammetry.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Fig. 6, p. 16; paper: Fig. 7, p. 17
- **Would settle it:** b-values for one metal deposited in different electrolytes, at measured loading and with iR correction.
- **Summary:** The decrease in b is not established, and b cannot be tied to disorder with metal, morphology and loading all changing.

### D-06: the FeHCF and CoHCF b-values

**Claim (verbatim).** "FeHCF exhibits the highest apparent exponent (b ≈ 0.71) ... CoHCF presents an intermediate response (b ≈ 0.55)" (§3.4.1, p. 9)

**Internal evidence.** FeHCF: Fig. 6a peaks give b ≈ 0.80 (anodic) and 0.72 (cathodic), with large scatter (±0.2). The 25 mV/s point of Fig. 7 (1.4 mA/cm²) exceeds the plotted anodic peak (0.82). CoHCF: the cathodic peaks of Fig. 6b (about 0.048, 0.080, 0.118, 0.173 mA/cm²) give b = 0.56. The anodic marker at 0.54 V lies on a rising current with no maximum, although Fig. 7 reproduces those anodic values. NiHCF, read the same way, is not below either (D-03), so "highest" and "intermediate" do not hold.

**Literature.** None needed.

**Alternatives.** Uncompensated resistance and film degradation (§3.4.1) can change b.

**Standard practice.** State which branch was fitted and give uncertainties (P-3, P-20).

**Strongest reading.** FeHCF has b ≈ 0.7–0.8 and CoHCF b ≈ 0.55 from its cathodic peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a,b, p. 16; paper: Fig. 7, p. 17
- **Would settle it:** A table of peak currents for both branches, stating the one fitted.
- **Summary:** Fig. 6 reproduces 0.71 and, from the cathodic branch, 0.55; the ranking against NiHCF does not hold.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
