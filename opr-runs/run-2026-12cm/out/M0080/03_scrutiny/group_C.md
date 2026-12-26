# Phase 3: Group C

### C-01: atom-scale systematic

**Check.** 0.05/1.74 = 2.9 %, and 10 log10(1.029) = 0.12–0.13 dB. Var/N scales linearly with the scale factor. Only this term is quoted; see C-07 for the noise-subtraction term.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic of the scale-factor uncertainty is correct.

### C-02: detection noise

**Check.** Fig. M1: at N ≈ 400 the raw horizontal ξ² is about +3.3 dB (2.1), against 1 + 480/400 = 2.2 expected; the raw vertical values differ from the corrected ones by σ_V²/N at both ends of the range (1.29 at N = 400, 0.124 at N = 4,150). Consistent with the stated σ. Whether σ is a held-out residual of the background regression is not stated; an in-sample value would be too small, which makes the subtraction conservative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Raw and corrected values in Fig. M1 are consistent with the stated noise.

### C-03: thermal mode populations

**Claim (verbatim).** "The population of each recoil mode follows a broad thermal distribution, characteristic of vacuum-triggered parametric amplification [35]." (p.2)

**Internal evidence.** Only the distribution of the total N is shown (Fig. 4d, χs/χ = 0.3), and σ_N/N̄ ≈ 0.94–0.97 (Fig. 4g). No histogram of a single recoil mode is shown.

**Literature.** [C-001] shows Bose–Einstein pair statistics in the earlier experiment; it is support by analogy, not data from this run.

**Alternatives.** Thermal total number is expected if the two z-modes are perfectly correlated thermal modes, so the shown data are compatible with the claim.

**Standard practice.** P-10: show the per-mode distributions.

**Strongest reading.** The total diffracted number has a broad, near-thermal distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 4g; C-001
- **Would settle it:** Histograms of each of the four recoil populations from the existing shots.
- **Summary:** Only the total-number distribution is shown, not that of each mode.

### C-04: vertical fluctuations below shot noise

**Check.** All 16 bins of Fig. 3f are between −4.6 and −8.2 dB with error bars well below 0 dB, and the raw values (Fig. M1a) are below 0 dB above N ≈ 700. At low N the raw scatter is set by detection noise, so there the statement rests on the subtraction (C-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in every bin, and without subtraction above about 700 atoms.

### C-05: horizontal at shot noise

**Check.** Fig. 3f points lie between −1.3 and +0.5 dB and agree with 0 dB within about two error bars; ζ_H² = 1.02(11). It is the expected partition noise, and doubles as a check of the atom scale and noise model (P-9).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with shot noise across the range.

### C-06: raw-window squeezing

**Check.** 0.56 × 1385 = 776 atoms² = (0.18 × 1385 = 249) + 515 (rounding): consistent with ζ_V² = 0.18(5). ξ² is below 1 by many standard errors.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes, and needs no noise subtraction.

### C-07: 8.2 dB

**Check.** 10^(−0.82) = 0.151; adding 515/1,600–1,650 gives ξ² ≈ 0.47 = −3.3 dB, matching C-08. Read from Fig. 3f, the value is the lowest of 16 bins (N ≈ 1,650); the neighbouring bins give 7.3–8.1 dB and the 1,200–1,600 window 0.18(5) = 7.4 dB, all within one error bar, so selection raises the quoted figure by less than 1 dB. About half to two thirds of the measured variance in this bin is subtracted noise: σ_V² ±18 atoms² alone moves ζ² by ±0.011 (about ±0.3 dB). The bootstrap error is not said to include this or the 0.13 dB scale term (P-2, P-7). Notes for the authors, not grounds to lower the verdict: the body says it is the maximum.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reproducible from the figure; it is the best bin and its error bar is statistical.

### C-08: 3.3 dB without subtraction

**Check.** Consistent with C-07 and Fig. M1a (raw ≈ −3.3 dB at N ≈ 1,650). 'Without technical-noise subtraction' still includes the regression removal of imaging background (Sec. II A), which the abstract does not say.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Raw variance is clearly below shot noise; background regression is still applied.

### C-09: secondary diffraction

**Claim (verbatim).** "At higher N, secondary pair diffraction from the already populated recoil modes redistributes correlations among momentum modes, reducing squeezing." (p.3)

**Internal evidence.** Fig. M2 shows 2k populations rising with N. Eq. M21 gives ζ² = ζ0² + 4 Var(D)/N; at N ≈ 4,100, 4×190/4,100 = 0.19, plus ζ0² = 0.15, gives −4.7 dB, against measured −5 to −6 dB. The band is wide (several dB), uses the smallest measured ζ² as ζ0², and neglects the correlation between ΔN_V0 and D = N+2k − N−2k.

**Literature.** No external source needed.

**Alternatives.** Imaging distortion by strong recoil peaks, which the paper says appears at large N, or growth of residual noise with N would also raise ζ².

**Standard practice.** P-4. The model predicts Cov(ΔN_V, D) = −2 Var(D) shot by shot; this is not reported.

**Strongest reading.** The data are compatible with secondary pair diffraction accounting for the loss; other causes are not excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.3; Sec. II A; Fig. M2; Fig. 3f
- **Would settle it:** Shot-by-shot covariance of ΔN_V with N+2k − N−2k.
- **Summary:** Consistency with a wide model band is shown; the predicted covariance is not tested.

### C-10: nonclassical grating

**Claim (verbatim).** "The observed squeezing establishes the nonclassical character of the diffraction grating, distinguishing it from a classically fluctuating one [40]." (p.4)

**Internal evidence.** Sub-shot-noise ΔN_V shows a nonclassical atomic state. A prescribed classical potential, however random, moves each atom independently and cannot reduce ΔN_V below the partition noise of a coherent condensate. This excludes an external classical grating. It does not by itself identify the mediator as nonclassical: in the far-detuned limit the model is a static atom–atom interaction (Eq. M10), and pairs with number-difference squeezing also arise from contact collisions, with no optical grating [C-006, C-007]. No observable of the light field's quantum state is measured beyond its low photon number.

**Literature.** [C-002] shows single-particle Bragg scattering from a static random potential. It does not treat number statistics, pairs or any quantum–classical criterion, so it supports only the example of a classical random grating.

**Alternatives.** A dynamical mediator described classically, with vacuum noise on the atomic modes only (a truncated Wigner treatment; such a semiclassical treatment accounts for the pair dynamics of a related spinor experiment [C-008]), would in the reviewer's judgement also give two-mode correlations for this Gaussian dynamics. In the paper's eliminated-cavity description (Eqs. M12, M14) the field follows the atomic recoil operators, and its own input noise enters through dissipation.

**Defence.** The sentence itself names the comparison, 'a classically fluctuating one' (p.4), and an external random potential is indeed excluded; the vacuum covariance is the interaction kernel in Sec. I C. Neither passage shows that the field's state is nonclassical, which the first half of the sentence asserts.

**Standard practice.** A claim about the field's nonclassicality would use a field observable.

**Strongest reading.** The squeezing rules out a classical external fluctuating potential acting independently on the atoms; the quantum character of the grating rests on the cavity being near vacuum and on the model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.4; Sec. I C–D, Eqs. M10, M14; C-002; C-006; C-007; C-008
- **Would settle it:** Restate as excluding an external classical grating, or measure a field observable such as the output quadratures or their correlation with the atomic pairs.
- **Summary:** Squeezing shows a nonclassical atomic state and excludes an external classical grating, not every classical mediator; [40] does not address the distinction.

## Group C summary

- Verdicts: 7 Supported, 3 Partially Supported
- Claims that other groups depend on: C-02, C-04, C-05, C-07
- Registry changes made in this phase: none
