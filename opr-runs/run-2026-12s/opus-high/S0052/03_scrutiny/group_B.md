# Phase 3, Group B: Conventional FMR of the Co film

Passages re-read: p. 4–5 and Fig. 2 with caption. Fig. 2(a) was cropped from the 300 dpi render of p. 5 (x-calibration from the 0 and 540 Oe tick labels, 0.909 px/Oe); Fig. 2(b) values read from the embedded image.

### B-01: Single FMR line

**Check.** Fig. 2(a) shows one absorption dip at 217 ± 5 Oe (3.52 GHz) with small ripples (near ≈ 70 Oe and ≈ 330 Oe) of a size comparable to the scatter of the data. No second line is resolved. "Representative" is not explained (P-22), but the statement concerns the spectrum shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** One dip, no resolved secondary mode, in the single spectrum shown.

### B-02: Resonance field from a Lorentzian fit

**Claim (verbatim).** "The resonance field was determined from a Lorentzian fit to the experimental spectrum, providing an accurate reference for comparison with the SAW transmission measurements" (p. 4)

**Internal evidence.** The caption says "The solid curve corresponds to a Lorentzian fit used to determine the resonance field and linewidth", but Fig. 2(a) shows only data symbols; no fit curve is visible in the embedded image or at 300 dpi. No fitted resonance field, linewidth or uncertainty is given anywhere. Read directly, the dip minimum is at 217 ± 5 Oe, consistent with the 220 Oe point boxed in Fig. 2(b).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Report fitted H_res and ΔH with uncertainties (P-3) and show the fit the caption describes (P-18).

**Strongest reading.** The resonance at 3.52 GHz lies at about 217–220 Oe, to within about ± 5 Oe, which is precise enough for the comparison in Fig. 4.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(a) and caption, p. 5
- **Would settle it:** The fit curve and fitted H_res and ΔH with uncertainties.
- **Summary:** The fit the caption describes is not shown and no fit values are given; the dip itself fixes H_res to ±5 Oe.

### B-03: Narrow linewidth confirms film quality

**Claim (verbatim).** "The relatively narrow linewidth further confirms the good structural and magnetic quality of the sputtered Co film, which is essential for achieving efficient resonant magnetoelastic coupling." (p. 4)

**Internal evidence.** No linewidth value and no reference value are given. Read from Fig. 2(a), the full width at half depth is ≈ 120 ± 15 Oe at 3.52 GHz. No structural data are shown (see A-02). The text later says a damping analysis "is beyond the scope of this study" (p. 5).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** Quantify ΔH (and ideally α from ΔH vs f) and compare with values for comparable films (P-3). The paper states the damping limitation itself, so this is at most Minor.

**Strongest reading.** The film shows a single FMR line of width ≈ 120 Oe at 3.52 GHz. To be testable the claim needs a number and a benchmark for "narrow".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4–5; Fig. 2(a)
- **Would settle it:** The fitted linewidth with uncertainty, compared with published values for sputtered Co films of similar thickness.
- **Summary:** "Narrow" is given no value or benchmark and no structural data are shown.

### B-04: Kittel equation describes the data

**Check.** Recomputed with the stated γ = 2.8 GHz/kOe and 4πM_eff = 6.9 kOe, f = γ√(H(H+4πM_eff)) gives 3.50, 5.09, 6.10, 7.04 and 8.05 GHz at 220, 450, 630, 820 and 1040 Oe; the five points of Fig. 2(b) read 3.5, 5.0, 6.0, 7.0 and 8.0 (± 0.1). They agree within the reading uncertainty. γ is fixed rather than fitted (P-29), which affects 4πM_eff (B-05) but not whether the curve describes these points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The five plotted points fall on the stated Kittel curve within ±0.1 GHz.

### B-05: 4πM_eff = 6900 G

**Claim (verbatim).** "yielding an effective magnetization of 4πM eff = 6900 G [27-30]." (p. 5)

**Internal evidence.** The value follows from the fit with γ fixed. No uncertainty is quoted (P-3). It depends strongly on the fixed γ: solving the Kittel equation for the 220 Oe / 3.52 GHz point gives 4πM_eff = (f/γ)²/H − H = 6.96 kOe for γ = 2.8 GHz/kOe, 6.48 kOe for 2.9, 6.04 kOe for 3.0 and 5.64 kOe for 3.1. So a 10 % change in γ moves 4πM_eff by about 20 % (P-4). With five points, γ and 4πM_eff could both be fitted. The choice of γ = 2.8 GHz/kOe (g ≈ 2.0) is not justified for Co.

**Literature.** Refs. [27–30] are cited for a value measured on this film. [28] Mosendz et al. [C-008] concerns "permalloy/normal metal (N) bilayers" (abstract), not Co, so it cannot supply or confirm this value. [29] duplicates [23]. [27] (Pt–Co permanent-magnet alloys, 1967) and [30] (spin Hall review) were checked as records only; their titles do not suggest Co thin-film M_eff values, but they were not opened.

**Alternatives.** A low 4πM_eff can come from perpendicular surface anisotropy, a reduced magnetization or field calibration; none is discussed.

**Standard practice.** Fit γ (or g) together with M_eff and quote both with uncertainties (P-29).

**Strongest reading.** With γ fixed at 2.8 GHz/kOe the data give 4πM_eff ≈ 6.9 kOe; the uncertainty from the choice of γ alone is of order ± 1 kOe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4–5; Fig. 2(b); C-008
- **Would settle it:** A two-parameter Kittel fit giving g and 4πM_eff with uncertainties.
- **Summary:** The value follows from a fit with γ fixed; it has no uncertainty, and the cited [28] concerns permalloy, not this Co film.

### B-06: Uniform precessional mode

**Check.** A single line whose field–frequency dependence follows the in-plane Kittel relation (B-04) is the usual identification of the uniform mode. Higher-order standing spin waves would appear as additional lines at lower field; none is seen (B-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Single line following the in-plane Kittel relation: the standard identification of the uniform mode.

### B-07: Fig. 2(b) labelling

**Claim (verbatim).** "(b) Frequency dependence of the resonance field obtained from conventional FMR measurements." (Fig. 2 caption, p. 5)

**Internal evidence.** The panel's vertical axis is labelled "FMR Signal (a.u.)", running 0–9, although the plotted values are the excitation frequencies in GHz (they match the Kittel values computed in B-04). The panel does show what the caption says; the axis label is wrong.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Axes labelled with quantity and unit (P-18).

**Strongest reading.** Fig. 2(b) shows resonance frequency (GHz) against resonance field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2(b), p. 5
- **Would settle it:** Relabel the vertical axis "Frequency (GHz)".
- **Summary:** The panel shows f vs H_res as captioned, but its vertical axis is mislabelled "FMR Signal (a.u.)".

## Group B summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04 (Kittel curve used for Figs. 3–4)
- Registry changes made in this phase: none
