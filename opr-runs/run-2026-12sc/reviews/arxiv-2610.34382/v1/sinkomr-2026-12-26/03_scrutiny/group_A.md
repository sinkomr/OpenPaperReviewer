# Group A: Junction and tunnelling regime

### A-01: full gap with a normal tip

**Claim (verbatim).** "Tunnelling spectra acquired with a normal-metal tip reveal a fully gapped superconducting state, with characteristic gap energies of ∼ 10 and ∼ 15 meV" (Results)

**Internal evidence.** The spectra are in Supplementary Fig. 1, which was not available. Nothing in the main text shows them.

**Literature.** Fan et al. report a fully gapped spectrum with double peaks at ±10 and ±15 mV on the same system [C-001].

**Alternatives.** Not an interpretive claim.

**Standard practice.** Showing the spectrum from the films used would be normal (P-16).

**Strongest reading.** The statement agrees with published measurements on this material; this paper's own spectrum was not seen.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Matches published gap structure of this material; the paper's own spectrum is in unavailable supplementary material.

### A-02: tip gap

**Claim (verbatim).** "The superconducting Nb tip was characterized independently on a Nb single crystal and exhibits a gap of 𝛥𝑡𝑖𝑝 ∼ 1.4 meV" (Results; Methods)

**Internal evidence.** The characterization is in Supplementary Fig. 2, not available. The outer peaks near ±1.5 mV in Fig. 1c are compatible with a tip gap of that size.

**Literature.** No source cited for the value.

**Alternatives.** Not applicable.

**Standard practice.** The tip spectrum is normally shown (P-5).

**Strongest reading.** A tip gap near 1.5 meV is consistent with Fig. 1c; the independent characterization cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; Supplementary Fig. 2 not supplied
- **Would settle it:** the SIS spectrum of the tip on Nb(100).
- **Summary:** The tip characterization is only in unavailable supplementary material.

### A-03: zero-bias peak with dips

**Check.** Fig. 1c shows the zero-bias peak and symmetric negative dips, extrema near ±0.3–0.4 mV, growing with 1/RN. This is the usual STM Josephson line shape [C-008].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 1c.

### A-04: Andreev assignment

**Check.** The outer peaks sit at about ±1.5 mV, near the tip gap, and their height scales as 1/RN² (Fig. 1d), as a two-charge process should. The cited work reports multiple Andreev reflection in asymmetric junctions [C-007]; only its abstract was read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Bias position and junction-resistance scaling fit a second-order Andreev process.

### A-05: scaling with 1/RN²

**Check.** Fig. 1d shows about 20 points for each quantity on straight lines through the origin region; the highest gA point falls a few per cent below its line (about 1.47 against 1.52 µS), which does not affect the statement. No uncertainties or number of repeats are given (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear scaling is visible over a factor of about 30 in 1/RN².

### A-06: phase-diffusive Josephson and lowest-order Andreev

**Claim (verbatim).** "This behaviour is consistent with phase-diffusive Josephson tunnelling and the lowest-order Andreev process, respectively" (Results)

**Internal evidence.** g0 ∝ 1/RN² follows from g0 ∝ IC² with IC ∝ 1/RN. The setpoints recompute: 80 nA / 30 mV = 2.67 µS (Fig. 2) and 10 nA / 5 mV = 2 µS (NbSe2). The Fig. 1d slope, 0.95 µS / 53.7 µS² ≈ 0.018 µS⁻¹, predicts about 0.13 µS at 2.67 µS, within a factor of about two of the larger bond values in Fig. 2 (45–70 nS; the weakest, 25 nS, is about five times lower; different positions).

**Literature.** The thermally fluctuating junction has I(V) = (IC² Z/2) V/(V² + Vp²) [C-008], so g0 ∝ IC².

**Alternatives.** Andreev current also scales as 1/RN², so the scaling alone does not separate the two; the bias position and the current kinks do. Calculation: the simple line shape g(V) = g0 (1 − x²)/(1 + x²)², x = V/Vp, has its minimum at −g0/8, whereas Figs. 1c and 2e show dips of about 0.22–0.28 of g0. No fit is shown, so lock-in broadening or environment effects are untested. Size check: the asymmetric Ambegaokar–Baratoff value for Δ = 1.4 and 10 meV is IC·RN ≈ 4.7 mV, so IC ≈ 34 nA at 7.33 µS. The observed current peak, g0·Vp/2 ≈ 0.99 µS × 0.2 mV / 2 ≈ 0.1 nA, is far below that, as phase diffusion allows; with an assumed noise energy kT = 0.1 meV the form implies IC ≈ 4 nA. The signal is therefore not above what the mechanism permits, but IC is not determined.

**Standard practice.** P-20: scaling is shown; a line-shape fit, an IC value and IC·RN are not.

**Strongest reading.** The claim as written: the behaviour is consistent with these processes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The 1/RN² scaling and line shape fit phase-diffusive Josephson tunnelling; no quantitative line-shape fit is shown.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
