# Group C: Two-photon dissipation dynamics

### C-01: Reference single-photon decay

**Check.** Eleven points over 5 µs follow one exponential. Evidence: Fig. 3c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Eleven points over 5 µs follow one exponential.

### C-02: Reference bias is off resonance

**Claim (verbatim).** "measurement for 2eV = h × 0.77 GHz, away from any resonant process" (Fig. 3 caption)

**Internal evidence.** S VII D includes direct driving of a mode at 766 MHz (the Fig. 4 caption says 758 MHz; the mode's width is not given). EJ is at its minimum, about 0.21 GHz with ε = 0.016, so the Stark shift is small and the measured decay is exponential with the expected lifetime.

**The paper's reply.** The main text (p. 3) says the bias was chosen away from any matching condition that would activate a swap, which holds. The caption's wider wording, 'any resonant process', does not.

**Alternatives.** The mode may be too weakly driven to matter at minimal EJ.

**Strongest reading.** The control decay is unaffected within its precision, but the bias is not away from all resonances.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. VII D, mode at 766 MHz; paper: Fig. 4 caption, 758 MHz
- **Would settle it:** Repeat the reference decay away from 0.76 GHz or show the residual EJ is too small for the mode to matter.
- **Summary:** The bias matches no swap, but it lies at the 758-766 MHz bias-line resonance that the paper itself models.

### C-03: Collapse to the 0/1 manifold in 50 ns

**Claim (verbatim).** "collapsing the coherent state toward the manifold spanned by |0⟩ and |1⟩ within about 50 ns" (p. 3)

**Internal evidence.** Eq. (4) with |α|² = 4.1, κ2/2π = 0.48 MHz, κa = (1.1 µs)⁻¹ gives n̄(50 ns) ≈ 1.8; a rate-equation integration (review) gives n̄ = 1.87 and P0+P1 = 0.40 at 50 ns. Fig. 3c agrees. n̄ reaches about 1 near 0.12 to 0.15 µs.

**Alternatives.** None.

**Strongest reading.** The photon number roughly halves in 50 ns and approaches the 0/1 manifold on a scale of 0.1 µs or more. The wording 'toward ... about 50 ns' is loose rather than opposite to the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; paper: Eq. (4)
- **Would settle it:** State the 1/e or half-life time instead.
- **Summary:** The collapse is fast, but at 50 ns the mean photon number is still about 2; it takes 0.1-0.15 µs to reach about 1.

### C-04: Semiclassical fit gives κ2

**Claim (verbatim).** "which fits the measured decay with an effective two-photon loss rate κ2 /2π = 0.48 MHz." (p. 4; Fig. 3c)

**Internal evidence.** In Fig. 3c the curve passes below the late diamonds (about 0.05 against 0.1 at 1.6 µs). Semiclassical Eq. (4) ignores that |1⟩ has no two-photon loss. Review simulation: fitting Eq. (4) to exact populations with true κ2/2π = 0.48 MHz returns 0.42 MHz, a 13 % bias.

**Alternatives.** Dephasing also slows the conversion and lowers the effective κ2; the paper calls the rate 'effective'.

**Strongest reading.** An effective early-time two-photon rate of about 0.5 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Eq. (4)
- **Would settle it:** Fit with the full population rate equations and give an uncertainty.
- **Summary:** The fit follows the early decay but lies below the data by about a factor 2 after 1 µs; no uncertainty is given.

### C-05: Single-photon loss under two-photon drive

**Claim (verbatim).** "The single photon loss rate κa /2π = (1.1 µs)−1 is independently extracted from the evolution of the photon number parity" (p. 4; S VII B; Fig. 4b)

**Internal evidence.** S VII B fits W(0,τ) = (2/π) exp(−2n0 e^{−κaτ}), the result for a coherent state under one-photon loss. Two-photon loss conserves parity but removes photons, so afterwards parity relaxes from about 0 as roughly 1 − e^{−κaτ}, not as exp(−8.2 e^{−κaτ}). Review simulation (population rate equations, true κ2/2π and κa/2π as in the paper, n0 = 4.1, window 16 ns to 1.6 µs): with n0 fixed the formula returns κa/2π = 0.38, 0.75, 1.54 MHz for true 0.144, 0.34, 0.815; with n0 free, 0.24, 0.49, 1.11 MHz. The main text also writes κa/2π = (1.1 µs)⁻¹, but 0.144 MHz × 2π is (1.1 µs)⁻¹ without the 2π. No parity data or fits are shown.

**The strongest reply.** The population tail agrees with the quoted value at the Fig. 3 flux. After the fast pair loss, n̄ decays at κa alone. A review master-equation calculation (κ2/2π = 0.48 MHz) gives n̄ = 0.15 at 1.6 µs for κa/2π = 0.144 MHz and 0.33 for 0.05 MHz; Fig. 3c shows about 0.1. So a κa 1.4 to 2.7 times smaller than quoted is disfavoured there, and the fit actually performed may differ from the one S VII B describes (for example in window or in free n0). The late points are small and depend on the photon-axis calibration, and the check covers one flux only.

**Alternatives.** If the authors actually fitted a model with two-photon loss, the values could be right; the text says otherwise.

**Standard practice.** Show the raw parity traces and fit (P-5).

**Strongest reading.** The parity lifetime under the drive shortens as EJ grows; the described method does not establish its value as a one-photon rate. Extra loss at the Fig. 3 flux is nevertheless indicated by the population decay.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII B
- **Would settle it:** Refit W(0,τ) with a model that includes κ2 (population rate equations) and show data with residuals.
- **Summary:** The stated formula assumes one-photon loss only and fails under two-photon loss; the size of any error in the quoted values is unknown.

### C-06: Why no Wigner negativity appears

**Claim (verbatim).** "they do not appear because strong dephasing induced by the coupling to a spurious mode discussed below prevents their appearance." (p. 4)

**Internal evidence.** Fig. S15b (|cos| = 0.243) shows model and data rings without negativity, with κφ fitted freely.

**Alternatives.** Tomography decay (420 ns sequence against µs lifetime) and axis miscalibration also wash out negativities.

**Strongest reading.** Strong dephasing is a sufficient explanation within the fitted model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S15; paper: Table S3
- **Would settle it:** Simulate the working point with and without κφ, and with the calibrated spurious mode.
- **Summary:** Dephasing comparable to κ2 can do this and the fitted model reproduces the rings, but its link to one spurious mode is not tested.

### C-07: Maximum two-to-one coupling rate

**Claim (verbatim).** "the fitting gives a maximum swap rate g2 max /2π = 18.2 ± 0.5 MHz." (p. 5; Fig. 4a; S VIII B)

**Internal evidence.** Fixing the axis factor A = 1 moves g2max/2π up by 2.6 MHz (χ²ν 1.99 to 2.44). The fitted A = 1.131 is a free parameter with no independent measurement; only five of the ten flux points are plotted; χ²ν = 2.0 with a flux-dependent residual drift. The value is also an extrapolation from |cos| ≤ 0.439. Design estimate 22.1 MHz.

**Alternatives.** Calibration drift over three months (S V).

**Strongest reading.** g2max/2π between about 18 and 21 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. VIII B; paper: Sec. VIII E
- **Would settle it:** Quote the systematic with the value; calibrate the photon axis at the operating point.
- **Summary:** The ±0.5 MHz omits a one-sided +2.6 MHz calibration systematic stated in the supplement, and the fixed κa inputs rest on a fit whose stated model is not valid.

### C-08: Rates coincide and match 4g2²/κb

**Claim (verbatim).** "In this regime, the two amplitudes coincide and match the prediction computed from g2 max ." (p. 5; Fig. 4b)

**Internal evidence.** Read from Fig. 4b (±0.03 MHz): at cos² ≈ 0.02 about 0.24 and 0.17 MHz against a prediction of 0.31; at 0.037 about 0.42 and 0.33 against 0.57; at 0.06 about 0.58 and 0.49 against 0.92. The line is computed from a g2max fitted to the same traces, so the comparison is not independent.

**The paper's reply.** The sentence is limited to the regime κb ≫ 8|α|g2 (p. 5). That holds well only at the lowest fluxes (|cos| ≤ 0.09, cos² ≤ 0.008, where 8|α|g2/2π ≤ 26 MHz against 85 MHz), and there the points do agree with the line, though at rates near 0.1 MHz. The paper fits the larger couplings with a two-mode model, so no conclusion rests on the simple formula there. The text does, however, place the departure only 'at the largest EJ', while it is visible from cos² ≈ 0.02.

**Alternatives.** Dephasing lowers the effective rate (κφ is not in Eq. (4)); the κb ≫ 8|α|g2 condition holds only marginally (56 against 85 MHz at the working point).

**Strongest reading.** Agreement at the two or three weakest couplings; at cos² ≈ 0.02 to 0.06 the rate is about 55-85 % of 4g2²/κb, and it departs strongly above that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A table of κ2 for both amplitudes with uncertainties against 4g2²/κb, and a stated agreement criterion.
- **Summary:** The rates agree with 4g2²/κb only at the weakest couplings; from cos² ≈ 0.02 they fall 15-45 % below it.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
