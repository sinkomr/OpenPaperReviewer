# Group C: Residual loss

### C-01: distinct and systematic anisotropy

**Claim (verbatim).** "we find a distinct and systematic anisotropy of the residual loss" (Abstract)

**Internal evidence.** Fig. 3 colours each mode by R0/ω². Modes with w_c below about 0.2 are nearly all low (below about 5 Ω ps²); the high values (about 10-26) occur where w_c is 0.35 or more, so a broad trend with c-axis weight is visible. Against "systematic": only of order ten modes exceed about 10 Ω ps²; CVT circles (B39) at w ≈ (0.33-0.47, -, 0.47-0.63) read low next to sample-28 and B40 points several times higher; no R0 error bars are given; no statistic is computed. Sample maxima differ strongly (Table I: B39 5.41, B40 22.39, 28a 26.34).

**Literature.** Ref. [31] reported anisotropic residual loss in the two CVT crystals, peaking between the b and c axes, and a small one-mode peak near a in B39 [C-001]. Bae et al. found Rs(0) ≈ 14 mΩ at 11.26 GHz [C-005], about 2.8 Ω ps².

**Alternatives.** (1) G is fitted per mode together with w_i (A-04), and R0 = G/Q0, so errors in G and w_i are correlated. (2) Damaged or oxidised surfaces: CVT crystals were polished and MSF crystals scraped, and different faces are exposed to different modes. (3) Sample-to-sample disorder or inclusions. (4) Imperfect background subtraction for low-participation modes. (5) Frequency dependence other than ω². None is excluded by a measurement; TLS is addressed for one mode (A-08).

**Standard practice.** R0 uncertainty including G and background; repeat mounting or a reference crystal; a quantitative test of dependence on w_i against dependence on sample and mode (P-3, P-4, P-5, P-14).

**Strongest reading.** Residual loss varies by orders of magnitude between modes, and tends to be higher for modes assigned substantial c-axis weight, not identically in all samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Table I; C-001
- **Would settle it:** R0 with full uncertainty for every mode, and the same map for each sample separately.
- **Summary:** A trend toward higher loss with c-axis weight is visible, but it is sample dependent and G-fit errors are not excluded.

### C-02: arc of large loss

**Claim (verbatim).** "peaks for an arc of current flow directions indicated by the large, gray arrow with endpoints having no current in the b-direction" (Sec. II B)

**Internal evidence.** The arrow is drawn by hand over contours of scattered points. The highest modes are isolated: about 26 near (w_a, w_c) = (0.28, 0.72) and about 22 near (0.21, 0.51), the second a CVT B40 square also reported in Ref. [31]. Error bars in w_a reach ±0.2, comparable with the width of the arc. The drawn end near (0.47, 0.45) still has w_b ≈ 0.08.

**Literature.** Ref. [31] described the maximum as between the b and c axes, with no arc [C-001].

**Alternatives.** Under the composite model of Eq. A1, extended to a linear sum of axis losses, R0 = Σ w_i R0_i is largest at a corner of the triangle and cannot have a ridge in the interior. An interior ridge therefore needs a non-linear mixing, a surface-orientation effect or fit error; none is analysed. Contour interpolation across sparse points can also create ridges.

**Standard practice.** A stated criterion for the ridge and a test against a linear model (P-14).

**Strongest reading.** Several of the highest-loss modes fall at mixed a-c weights with w_b up to about 0.4.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Eq. A1; C-001
- **Would settle it:** a fit of R0/ω² on the triangle with uncertainties, compared with a linear (tensor) model.
- **Summary:** The arc is drawn through a few scattered high points with no quantitative test.

### C-03: no frequency dependence of R0/ω²

**Check.** No plot or number of R0/ω² against frequency is shown; Fig. 3 has no frequency inset, unlike Figs. 2, 5 and 6.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B; paper: Fig. 3
- **Would settle it:** R0/ω² against f0.
- **Summary:** The data behind the statement are not shown.

### C-04: R0 relies almost directly on raw data

**Check.** R0 is extrapolated from Rs = G/Q, where G comes from the multi-parameter normal-state fit of Eq. A1 with a resistivity model [C-001]. It needs fewer steps than σ1 but is not almost raw.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A2; C-001
- **Would settle it:** the fitted G and its uncertainty per mode.
- **Summary:** R0 carries the fitted geometry factor.

### C-05: universal line-nodal value

**Claim (verbatim).** "we estimate R0line−nodal ≈ 8.4 mΩ at 10 GHz" (Sec. II B)

**Internal evidence.** The paper's formula µ0 ω λL ħω/(2Δ), with λL = 1.5 µm and Δ = 0.29 meV, gives 8.44 mΩ and 2.14 Ω ps², so the arithmetic is right. The formula itself is not.

**Literature.** For a d-wave superconductor the bare universal conductivity is e² v_F/(π² v_Δ) per layer in units of ħ [C-002, Eq. 3.11]. With v_Δ = 2Δ/(ħ k_F) and n = k_F²/2π this is σ00 = n e² ħ/(π m Δ) = ħ/(π Δ µ0 λ²). Then R0 = µ0² ω² λ³ σ00/2 = µ0 ω² λ ħ/(2πΔ). The paper's expression is π times this. Corrected values: σ00 ≈ 0.26 µΩ⁻¹ m⁻¹ (the paper's Fig. 6b line is at about 0.8), R0 ≈ 2.7 mΩ at 10 GHz, R0/ω² ≈ 0.68 Ω ps². Vertex and Fermi-liquid corrections can rescale the measured value [C-002], but the paper invokes neither. The same expression without π appears in Ref. [31] [C-001]. Ref. [48] was read only as an abstract [C-013].

**Alternatives.** A different gap geometry changes the numerical factor; the paper states the d-wave case from Ref. [48] with a maximum gap, for which the factor is 1/π.

**Standard practice.** P-17.

**Strongest reading.** An order-of-magnitude benchmark of a few mΩ at 10 GHz. No conclusion rests on it alone: line nodes are also argued against from the exponents (Sec. III), and some modes still read below the corrected value (Table I minima 0.00-0.15; Fig. 6b inset).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; paper: Sec. II B formula
- **Would settle it:** the derivation of the formula used; otherwise replace it with the 1/π form.
- **Summary:** The universal-loss benchmark omits a factor 1/π and is about three times too large.

### C-06: arc not correlated with exponent outliers

**Check.** Comparing Figs. 2 and 3 by eye, the few large α or αR values do not cluster where R0/ω² is high.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3
- **Summary:** No overlap is visible.

### C-07: loss and σ1 enhancement share a region

**Check.** The Fig. 3 inset shows low T/Tc of the σ1 maximum around w_a 0.2-0.3, w_c 0.3-0.55, overlapping the high-R0 region. σ1 and R0 come from the same impedance, so this is not independent support. The paper notes a second small region near the a corner.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 inset; paper: Fig. 6
- **Summary:** The two regions visibly overlap.

### C-08: superconducting-state phenomenon, unlike normal loss

**Claim (verbatim).** "this arc of large residual loss is a superconducting state phenomenon. The normal state loss, shown in Fig. 5, has a distinctly different dependence on the induced current weights" (App. B)

**Internal evidence.** Fig. 5 shows a smooth increase toward c. But the weights are chosen so that sqrt(Rs Xs) = Σ w_i sqrt(µ0 ω ρ_i/2) holds, so ρeff = 2 Rs Xs/µ0ω = (Σ w_i sqrt(ρ_i))² is fixed by construction. A smooth ρeff map cannot reveal errors in G or w_i. Rs²(Tc)/ω (Fig. 5a) is not fixed identically, but a shift in w_i can absorb a G error there too. An author could reply that R0/Rs(Tc) = Q(Tc)/Q0 is independent of G; the paper does not show that ratio.

**Literature.** Same fit procedure as Ref. [31] [C-001].

**Alternatives.** An error in G or w_i absorbed by the normal-state fit would leave Fig. 5 smooth and still distort R0.

**Standard practice.** A check independent of the fit, such as an independently calibrated G (P-4).

**Strongest reading.** The ridge is not present in the fitted normal-state quantities.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. A1; paper: Fig. 5; C-001
- **Would settle it:** Q(Tc)/Q0 mapped on the triangle, or G from a method that does not use w_i.
- **Summary:** The normal-state comparison is largely built into the fit and cannot rule out a calibration origin.

### C-09: ρeff corner values agree with dc

**Check.** Fig. 5b reads about 1.5-1.7 µΩ m near the c corner against A_c = 1.08 µΩ m in Table II (about 50% higher); a and b corners are near 0.1. The comparison is also not independent of the fit (C-08).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: Table II
- **Would settle it:** fitted corner values with uncertainties.
- **Summary:** Order-of-magnitude agreement; the c value reads about 50% high.

### C-10: exceptional σ1 also seen earlier

**Check.** Bae et al. report a monotonic increase of σ1 below Tc in a CVT crystal [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-005
- **Summary:** The cited source reports it.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
