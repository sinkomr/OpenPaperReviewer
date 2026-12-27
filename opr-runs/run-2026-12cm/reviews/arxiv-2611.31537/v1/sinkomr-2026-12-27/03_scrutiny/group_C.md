# Group C: density dependence and second-order analysis

Numbers marked "vector" come from the curve coordinates of the vector figures (see 00_extraction.md).

### C-01: density-dependent decay

**Claim (verbatim).** "The carrier decay exhibits a strong density dependence" (Abstract)

**Internal evidence.** The raw traces show it without any conversion: −ΔR/R0 falls from about 4.5 to 0.93 (10^-3) between 2 and 10 ps at 7.38 µJ cm^-2 (factor about 4.9) and from 1.45 to 0.88 at 0.77 µJ cm^-2 (factor about 1.65) (vector, Fig. 4a).

**Literature.** Zhong et al. found no fluence dependence after 6 ps in bulk InSe at another pump energy and probe band [C-002]; this does not conflict with an early-time dependence.

**Alternatives.** Heating or drift between runs could add to it; no repeat is shown.

**Standard practice.** Met for the observation.

**Strongest reading.** As written, for the measured signal.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** The raw traces decay faster at higher fluence.

### C-02: nonlinear recombination contributes

**Claim (verbatim).** "indicating a substantial contribution from nonlinear recombination" (Abstract)

**Internal evidence.** Faster early decay at higher fluence is what nonlinear loss would give. But the converted traces cross (C-03), which recombination depending only on the local density cannot produce, so at least one other density- or fluence-dependent process or signal contribution is present, of unknown size.

**Literature.** In bulk InSe, dynamics before about 6 ps were attributed to hot carriers, with a different mechanism later [C-002]. Photocarriers also shrink the band gap [C-004]; how that shift evolves over these picoseconds is not reported there, and its effect on the signal here is this review's inference.

**Alternatives.** Carrier cooling that slows or speeds with density, band-gap shift, lattice heating, diffusion with surface recombination. None is tested (P-5, P-15). Auger loss, which is nonlinear recombination of third order, is not considered; with C = 4×10^-25 cm^6 s^-1 fitted in [C-001], 2Cn^2 = 0.19 ps^-1 at 4.87×10^17 cm^-3.

**Standard practice.** A probe-energy or delay-dependent test separating population from spectral shifts.

**Strongest reading.** The early-time signal relaxes faster at higher excitation, which is compatible with nonlinear recombination; its share is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-002; C-004
- **Would settle it:** Transient spectra at several delays and fluences separating band filling from gap shift and heating.
- **Summary:** Nonlinear dynamics are seen, but the attribution to recombination is not isolated.

### C-03: second-order recombination dominates

**Claim (verbatim).** "At high carrier densities, the dynamics are dominated by a second-order recombination process" (Abstract)

**Internal evidence.** Against it, from Fig. 4c (vector). The traces starting at 3.05×10^17 cm^-3 and higher fall below the 2.03×10^17 trace between about 3.2 and 4.4 ps and stay there; the 2.54 trace follows by about 6 ps. At 9.7 ps the densities are 0.49, 0.37 and 0.31 (10^17) for N0 = 2.03, 3.56 and 4.87. The raw signal crosses too (Fig. 4a: at 20 ps, 0.38×10^-3 at 7.38 µJ cm^-2 against 0.80 at 1.54). In Eq. (1), and in any rate law in which the loss depends only on the present density, a larger starting density can never give a smaller later density. Depth and spot averaging, and linear diffusion, preserve that order, because every local density scales with fluence. Also, Eq. (1) with the paper's γ and τ = 7 ps, started at each trace's peak, gives 0.14×10^17 at 9.5 ps for all N0 above 1×10^17, against 0.31–0.51 measured (factor 2.2–3.7).

**Literature.** Eq. (2) is the pure second-order solution, as used in [24] [C-007]. Its use there does not show it applies here.

**Alternatives.** The crossing points to a second state variable (temperature, gap shift, traps), a signal not fixed by N, or changes of the sample between runs. Nothing excludes these.

**Standard practice.** Overlay the solution of Eq. (1) on the measured N(t) at all densities (P-13). Not done; Fig. 5a shows only early-time linear fits.

**Authors' best reply.** The claim concerns early times at high density, and Sec. IV (p.11) says the dynamics are consistent with an "effective" second-order process. But the traces already cross inside or just after the 2–4 ps fit window, and within that window slope/N0 doubles between 2.03 and 4.87×10^17 (C-04), which a second-order rate does not do.

**Strongest reading.** Over about 2–4 ps, N0/N−1 can be fitted by lines whose slopes rise with N0. That does not amount to second-order recombination dominating.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 4c, Eq. (1), Fig. 5b
- **Would settle it:** A global fit of one rate model to all twelve traces over 2–75 ps; repeated traces in random fluence order.
- **Summary:** Traces from higher density end below those from lower density, which Eq. (1) cannot produce.

### C-04: rate constant 3.8×10^-6 cm^3 s^-1

**Claim (verbatim).** "with a rate constant of 3.8 × 10−6 cm3 s−1" (Abstract)

**Internal evidence.** Reproduced as a number: slopes of N0/N−1 fitted to my digitization over 2–4 ps and then against N0 ≥ 2.03×10^17 give 4.0×10^-6. As a rate constant it fails three tests. Slope/N0, from the plotted points of Fig. 5b, runs from 1.4 to 2.8×10^-6 cm^3 s^-1 across the fitted densities. The fitted line extrapolates to −0.5 to −0.6 ps^-1 at N0 = 0, where Eq. (1) requires +1/τ = +0.14 ps^-1. The result moves with the window: about 3.7, 4.1, 4.8 and 5.9×10^-6 for 1.5–3, 2–4, 3–6 and 5–9.8 ps (the later windows lie beyond the early delays the paper fits). It also scales with the unverified density scale (B-05), and no uncertainty is given.

**Literature.** It is far above the radiative coefficient of [3] [C-001]; no independent InSe value for the same quantity was found.

**Alternatives.** As C-03.

**Standard practice.** Uncertainty, window test and density-scale error (P-2, P-7).

**Strongest reading.** An empirical slope coefficient of order 10^-6 cm^3 s^-1 for one time window and one density convention; not a second-order rate constant.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 5, Fig. 4c
- **Would settle it:** The global fit of C-03 with a calibrated density scale.
- **Summary:** The slope line has a large negative intercept and the value depends on window and density scale.

### C-05: early linearity

**Check.** Fig. 5a shows N0/N−1 close to linear from about 2 to 4 ps, with upward curvature visible by 5 ps in the higher traces. The claim is limited to early delays.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Approximately linear over the fitted window.

### C-06: slopes linear in N0 at high density

**Check.** The six points from 2.03 to 4.87×10^17 in Fig. 5b lie close to the drawn line. The line's negative intercept is taken up under C-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The high-density points follow a straight line.

### C-07: consistency with the second-order model

**Claim (verbatim).** "consistent with the second-order recombination model" (Sec. III, p.8)

**Internal evidence.** Eq. (2) requires slope = γN0, or γN0 + 1/τ with the first-order term, so a line through the origin or above it. The drawn line passes through about (2.03, 0.27) and (4.87, 1.35), giving slope 0.38 ps^-1 per 10^17 and intercept −0.50 ps^-1. The measured slope is proportional to N0 − 1.3×10^17, not to N0.

**Literature.** In [24] the slope is proportional to N0 [C-007].

**Alternatives.** A density-dependent process with a threshold, or an artefact of the conversion.

**Standard practice.** Report the intercept (P-13).

**Strongest reading.** The high-density slopes are linear in N0, but not as the model predicts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Eqs. (1) and (2)
- **Would settle it:** A fit of the slopes with intercept fixed at 1/τ, shown with residuals.
- **Summary:** The fitted line has a large negative intercept that the model does not allow.

### C-08: comparison with the radiative coefficient

**Check.** [3] uses B = 4.2×10^-9 cm^3 s^-1, calculated from a previously reported 8 ns radiative lifetime and 3×10^16 cm^-3 carrier concentration [C-001]; 3.8×10^-6 / 4.2×10^-9 = 905. The paper says only that the value was "used", which is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited value and the ratio check out.

### C-09: radiative share of 0.1%

**Claim (verbatim).** "bimolecular radiative recombination accounts for only about 0.1% of the observed second-order photocarrier decay rate" (Sec. III, p.9)

**Internal evidence.** 4.2×10^-9 / 3.8×10^-6 = 0.11%. The condition "If this estimate applies" is stated just before. The denominator is not an established second-order rate (C-03, C-04).

**Literature.** B as in [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Arithmetic only.

**Strongest reading.** Radiative loss with that B is far too slow to account for the early decay.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p.9; C-001
- **Would settle it:** An established rate law (C-03).
- **Summary:** Radiative loss is negligible, but not as a share of an established second-order rate.

### C-10: low-density departure explained by 1/τ

**Claim (verbatim).** "This is expected because, at sufficiently low densities, the first-order recombination term in Eq. (1) can no longer be neglected." (Sec. III, p.9)

**Internal evidence.** Adding −N/τ adds the same 1/τ to every initial slope. It shifts the line of slope against N0 up and cannot bend it. The observed bend, from a high-density line with a negative intercept to flat low-density points, is not produced by Eq. (1). Also, at N0 = 0.51×10^17, γN = 0.20 ps^-1 exceeds 1/τ = 0.14 ps^-1 and the measured initial rate of about 0.10 ps^-1 (from the drawn fit in Fig. 6).

**Literature.** Not applicable.

**Alternatives.** As C-03.

**Authors' best reply.** The low-density slopes level off near 0.08–0.14 ps^-1, about 1/τ, as a first-order floor would. But Eq. (1) requires 1/τ + γN0 at every density (0.53 ps^-1 at 1.02×10^17, against 0.14 in Fig. 5b), so the reply does not hold.

**Standard practice.** Evaluate the full solution (P-13).

**Strongest reading.** The low-density points depart from the line; Eq. (1) does not explain why.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 5b, Fig. 6
- **Would settle it:** The full Eq. (1) solution fitted globally.
- **Summary:** A first-order term shifts the slopes uniformly and cannot produce the observed bend.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04
- Registry changes made in this phase: none
