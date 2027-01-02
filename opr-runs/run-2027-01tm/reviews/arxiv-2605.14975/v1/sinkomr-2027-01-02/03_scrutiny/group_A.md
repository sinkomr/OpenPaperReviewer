# Phase 3: Group A, Samples and transport

### A-01: Alloys are semimetallic

**Claim (verbatim).** "We study the current-induced magneto-optical Kerr effect (MOKE) in Bi1−x Sbx semi-metalic alloys." (Abstract; p. 1; summary p. 6)

**Internal evidence.** No band measurement is shown. The text justifies 'bulk semi-metallic character' by film thickness (p. 1), and p. 3 names surface states for 0.09 ≲ x ≲ 0.22.

**Literature.** Ref. 23 states bulk Bi1-xSbx is a semiconductor for 0.09 ≤ x ≤ 0.22 and semimetallic otherwise [C-004]; ref. 32 finds band overlap vanishing near 9% and returning near 22% [C-006]; ref. 16 gives a direct-gap semiconductor for 0.09 < x < 0.18 [C-010]. Thickness does not close a bulk gap.

**Alternatives.** Disorder and room-temperature carriers may make these films conduct like semimetals; no measurement here tests it.

**Standard practice.** A temperature dependence of ρ would separate metal-like from activated behaviour.

**Strongest reading.** Pure Bi and x = 0.28 are semimetals; x = 0.12 and 0.20 are narrow-gap alloys with thermally excited carriers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 1; C-004; C-006; C-010
- **Would settle it:** Temperature-dependent resistivity and the band overlap or gap for the x = 0.12 and 0.20 films.
- **Summary:** Only part of the composition range is bulk semimetallic; x = 0.12 and 0.20 lie in the window the cited literature calls semiconducting.

### A-02: Film much thicker than optical depth

**Check.** λ/(4πk) = 633 nm/(4π × 2.35) = 21 nm for Bi and 11 nm for x = 0.28, so 60 nm is 2.8–5.4 depths.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Summary:** With k = 2.35–4.55 at 633 nm the intensity depth λ/4πk is 21–11 nm, about 3–5 times less than 60 nm.

### A-03: Film resistivity falls with x

**Check.** Fig. 2a shows it; 'tends to' covers the scatter at x = 0.20–0.28.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Both Bi devices (about 2700 and 3390 µΩ cm) lie above all alloy devices.

### A-04: nc exponential and µ linear in x

**Claim (verbatim).** "nc increases exponentially with x. In contrast, µc linearly decreases with x. These trends are consistent with previous reports on Bi1−x Sbx" (p. 2)

**Internal evidence.** Fig. 2b,c. Read values: nc ≈ 4.2, 14, 42, 59 × 10^18 cm^-3 (geometric means) at x = 0, 0.12, 0.20, 0.28. The slope of log10 nc per unit x is about 4.4, 6.6 and 1.8 across the three intervals, so one exponential is not followed. µ ≈ 490, 295, 195, 93 cm^2/Vs is close to linear.

**Literature.** Refs. 25 and 26 were not opened; ref. 23 reports conductivity rising with x in sputtered films [C-004].

**Alternatives.** Film-to-film disorder could contribute to both trends.

**Standard practice.** Raw Hall data and two-carrier fits are not shown (P-27).

**Strongest reading.** nc rises by more than an order of magnitude and µ falls about fivefold from x = 0 to 0.28.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b,c
- **Would settle it:** A fit of both forms with uncertainties, or more compositions.
- **Summary:** The signs of the trends are shown; with four compositions the exponential form of nc is not, since it flattens above x = 0.2.

### A-05: Resistivity change driven by nc

**Check.** With ρ = 1/(e nc µ), ρ falls about threefold as the product of a 14-fold rise in nc and a 5-fold fall in µ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a–c
- **Summary:** nc rises about 14-fold while µ falls about 5-fold, so the net fall in ρ follows nc.

### A-06: Scalings reflect Dirac character

**Claim (verbatim).** "As we show below, these scalings reflect the character of Dirac electron system." (p. 4; Fig. 2e,f)

**Internal evidence.** Fig. 2f: ρ̄ ∝ µ^0.54. My refit of the read points gives 0.56 ± 0.30 (1 s.e., r^2 = 0.37).

**Literature.** Ref. 21 derives Eq. (3) and tests it on doped Bi [C-002]. Ref. 35 treats doped 3D Dirac semimetals with α set by the scattering source [C-003].

**Alternatives.** Since ρ = 1/(e nc µ), any series in which nc falls steeply as µ rises gives ρ increasing with µ, whatever the dispersion. Composition changes band overlap, gap and alloy disorder together.

**Standard practice.** The contrast drawn with metals holds nc fixed; these alloys do not (P-9).

**Defence pass (Phase 7).** The authors can say that Table I's free-electron row (ρ ∝ nc^-1 and µ^-1) fails the data. That row fixes α = 0. A parabolic band with τ ∝ n^(-0.53), fitted as freely as α, gives ρ ∝ n^(-0.47) and ρ ∝ µ^0.89, the same pair as the Dirac model at α = −0.2 (µ^0.875). The objection is not answered.

**Strongest reading.** The data are compatible with a Dirac description but do not select it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e,f, Table I; C-002; C-003
- **Would settle it:** Fixed-composition films with independently varied carrier density or disorder, compared with Dirac and parabolic predictions.
- **Summary:** ρ rising with µ across an alloy series only means nc falls faster than µ rises; that does not identify Dirac dispersion.

### A-07: Fitted α close to the Dirac value

**Claim (verbatim).** "These values are close to what the theory predicts for the Dirac electrons: α = −1/3" (p. 4)

**Internal evidence.** The algebra gives α = −0.197 from ρ ∝ nc^-0.47 and −0.316 from ρ ∝ µ^0.54, as stated. The two should be one number. My refits give exponents −0.48 ± 0.10 and 0.56 ± 0.30 (1 s.e.), so α is only loosely fixed (about −0.3 to −0.1 from nc; −0.46 to −0.2 from µ).

**Literature.** Ref. 35: screened charged impurities give σ ∝ n^4/3 (α = +2/3), short-range disorder σ ∝ n^0 (α = −2/3), phonons τ ∝ n^-2/3; σ ∝ n^1/3 (α = −1/3) follows when the impurity density equals the doping density [C-003]. Ref. 21 finds α = −1/3 consistent with doped Bi [C-002].

**Alternatives.** Here nc is set by alloying and temperature, not by charged dopants, at 300 K where phonon scattering may matter.

**Standard practice.** No scattering mechanism is identified.

**Strongest reading.** An empirical α between about −0.2 and −0.3 describes these films.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2e,f; C-003
- **Would settle it:** Uncertainties on both exponents, and the dominant scattering mechanism from temperature-dependent transport.
- **Summary:** α = −1/3 holds in ref. 35 only when impurity density equals carrier density; other scattering gives +2/3 or −2/3, and the fitted values carry large unstated errors.

### A-08: Stated ρ–nc relation at α = −1/3

**Claim (verbatim).** "if we substitute α = − 1/3, we find ρxx ∝ nc^-1 and ρxx ∝ µc^1/2" (p. 4)

**Internal evidence.** Table I: ρ ∝ nc^(−α−2/3). At α = −1/3 this is nc^(−1/3). Also µ = a1 nc^(α−1/3) = a1 nc^(−2/3), so ρ = 1/(e nc µ) ∝ nc^(−1/3).

**Literature.** Ref. 21 gives σ ∝ |n|^(α+2/3) = n^0.33 [C-002].

**Alternatives.** None: arithmetic.

**Standard practice.** Table I itself and the later exponents are consistent with −1/3.

**Strongest reading.** ρ ∝ nc^(−1/3) and ρ ∝ µ^(1/2) at α = −1/3. Against the measured −0.47, the correct prediction falls short in magnitude where the printed one overshoots.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; C-002
- **Would settle it:** Correct the exponent to −1/3.
- **Summary:** Table I gives ρ ∝ nc^(−α−2/3) = nc^(−1/3) at α = −1/3, not nc^(−1); the µ^(1/2) half is right.

### A-09: Two-carrier extraction of nc and µ

**Claim (verbatim).** "We use a two carrier model, with equal electron and hole mobilities, to extract the carrier density and mobility" (p. 2)

**Internal evidence.** Only the results are plotted (Fig. 2b,c). All n, µ scalings rest on them.

**Literature.** Ref. 23 used a two-carrier model with nh = ne [C-004], a different constraint.

**Alternatives.** Unequal mobilities, or nh ≠ ne, would change both n and µ.

**Standard practice.** Raw data and fits are normally shown (P-27).

**Strongest reading.** The product e n µ reproduces ρ̄ for the read points to within a few percent, as it must by construction.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** Rxx(B) and Rxy(B) with the two-carrier fits for each device.
- **Summary:** No Hall or magnetoresistance curves or fit residuals are shown, so the equal-mobility fit cannot be assessed.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04, A-07
- Registry changes made in this phase: none
