# Group B: Longitudinal magnetoresistance and its fitting

Re-read before writing: pp. 6–7, Eq. 1, Fig. 2a–d (viewed at 220 dpi), Methods pp. 15–16, SI-2, Fig. S3, SI-5, Fig. S5.

### B-01: NLMR in all CGeSn films, positive MR in C0

**Claim (verbatim).** "Under this configuration, all CGeSn devices exhibit pronounced NLMR, whereas the reference sample (C0) maintains a conventional positive magnetoresistance over the entire field range" (p. 6; Fig. 2a)

**Internal evidence.** Fig. 2a (5 K, θ = 0°): after a low-field WAL rise, MR at 9 T is ≈ −0.35 % (C6), ≈ −1.4 % (C12), ≈ −1.55 % (C18); C0 (plotted ×0.1) reaches ≈ +22 %. Fig. S5 shows the same sign in five more devices (≈ −1.2 to −2.1 % at 13.5 T, 5 K; −5 to −10 % at 1.5 K). The observation is clear and reproduced. "Pronounced" is relative: −0.35 % for C6 at 9 T is small.

**Literature.** C0's positive MR is said to agree with [13, 31, 32]; not read. Carbon-free GeSn has, however, been reported with NLMR for B ∥ E [C-004, abstract], which the paper does not discuss.

**Alternatives.** The control is not like-for-like. C0 is thermally activated and frozen out at 5 K (A-05) and its in-plane, B ∥ I magnetoresistance (≈ +22 %) is larger than its out-of-plane MR (≈ +20 %, Fig. 2c). Orbital MR should be small for B ∥ I, so C0's MR is mostly not "conventional" orbital MR but an isotropic mechanism typical of a low-density, near-insulating film; a −1 % term would be invisible under it. The absence of NLMR in C0 therefore says little about whether carbon is needed.

**Standard practice.** P-5: a control should differ only in the variable of interest; C0 differs in carrier density by an order of magnitude or more and in conduction regime. P-13, P-31: replication across devices shown (SI-5), from the same wafers.

**Strongest reading.** The claim as written, as an observation: the carbon films show NLMR for B ∥ I at 5 K and C0 shows large positive MR.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, Fig. S5

### B-02: Positive, roughly quadratic out-of-plane MR

**Check.** Fig. 2c shows positive MR in all samples at θ = 90°, 9 T: ≈ 20 % (C0), 15 % (C6), 6 % (C12), 5 % (C18). The ordering among the carbon films follows (µH·B)² from Table 2 (0.20, 0.07, 0.012), as orbital MR should. Supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-03: WAL-to-NLMR crossover "closely resembles" topological semimetals

**Claim (verbatim).** "At low magnetic fields, the CGeSn alloys exhibit a positive magnetoresistance that crosses over into a pronounced negative contribution at higher fields. This evolution closely resembles behavior reported in established topological semimetal systems, where weak antilocalization (WAL) dominates at low-fields due to the nontrivial π Berry phase" (p. 6)

**Internal evidence.** The shape in Fig. 2a (cusp, maximum at 2–4 T, then decrease) is as described.

**Literature.** In the model the paper fits, the −√B WAL form is the generic three-dimensional result; Lu and Shen note that the temperature dependence of the interference correction "does not distinguish conventional systems and Weyl semimetals" [C-007]. WAL is expected in any strong spin–orbit hole system and has been reported in carbon-free GeSn ([13], [31], cited but not read).

**Alternatives.** Strong spin–orbit coupling of Ge-like valence bands gives WAL without a π Berry phase from Dirac nodes.

**Standard practice.** P-22: the WAL form is appropriate; its prefactor does not identify a topological origin.

**Strongest reading.** The curve shape resembles that of topological semimetals; the resemblance does not indicate a π Berry phase.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; C-007
- **Would settle it:** a WAL analysis showing a prefactor or valley count that a trivial strong-SOC hole gas cannot give.

### B-04: Eq. 1 describes all CGeSn data over the whole field range

**Check.** The grey fits in Fig. 2a,c lie on the data across ±9 T for both orientations at the resolution of the figure. Eq. 1 has four free parameters per curve (C_WAL, Bc, σ0, C_W) plus γ; residuals and parameter correlations are not shown (P-23), and the fit range was chosen "such that C_W could be properly estimated" (SI-2). Adequate for "well described".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: Lu–Shen and 3D model give consistent parameters

**Claim (verbatim).** "all datasets were additionally analyzed using the full three dimensional localization model of Nakamura et al. [39]. … both approaches yield consistent values for the extracted transport parameters." (pp. 6–7)

**Internal evidence.** Fig. S3b: C_W agrees between models to ≈ ±0.03 T⁻² Ω⁻¹ cm⁻¹. Fig. S3a: lφ is ≈ 14–17 nm (Lu–Shen) and ≈ 26–35 nm (3D model), about a factor of two apart; SI-2 attributes this to the chosen fit range. SI-4.5 then uses lφ ≈ 30 nm from the 3D model while the main text quotes 15 nm.

**Alternatives.** The factor-two difference shows lφ is not robust to the model and fit-range choice (P-14, P-23); C_W is.

**Strongest reading.** The two models agree on C_W and on the angular trends; they disagree by about 2× on lφ.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3a,b; SI-2 p. 21
- **Would settle it:** lφ from both models over the same fit range with confidence intervals.

### B-06: C_W rises monotonically with carbon, a quantitative link to composition

**Claim (verbatim).** "for magnetic fields applied parallel to the current, the extracted value of CW , increases monotonically with carbon incorporation (Fig. 2(d)), providing a quantitative link between NLMR and alloy composition." (p. 7)

**Internal evidence.** Fig. 2d: C_W ≈ −0.02, 0.08, 0.23, 0.24 T⁻² Ω⁻¹ cm⁻¹ for 0, 0.06, 0.12, 0.18 % C. Rising to C12, then flat within any plausible error (no error bars, P-3). One film per composition (P-13).

**Literature.** C_W is the coefficient of a phenomenological B² term [C-007]; it is the paper, not the model, that assigns it to the anomaly.

**Alternatives.** (1) Doping: carrier density rises 12× and mobility falls 4× across the same samples (Table 2), and Sn changes (A-01); C_W tracks all of these. (2) C0's C_W is extracted from a film in a different conduction regime (B-01, A-05). (3) The in-plane NLMR is mostly independent of the in-plane angle (D-07), so C_W at θ = 0 measures mostly a ϕ-independent conductivity increase, not an E·B term.

**Standard practice.** P-30: a composition link needs the confounders held fixed or measured; they are not.

**Strongest reading.** Across these four films, C_W at θ = 0 is negative without carbon and positive with it, increasing to C12 and saturating at C18; the films also differ in doping, mobility and Sn content, so the link is to the sample series, not to carbon alone.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d; Table 1; Table 2
- **Would settle it:** C_W measured on carbon-free and carbon-containing films at matched hole density and mobility.

### B-07: C_W comparable to established topological semimetals

**Claim (verbatim).** "Importantly, the magnitude of CW is comparable to that reported for established topological semimetals [35, 36, 40, 41], with the additional benefit of composition tunability in CGeSn alloys." (p. 7)

**Internal evidence.** No value from the cited works is given.

**Literature.** The full text of [40] (arXiv preprint) gives no fitted C_W to compare with; it reports NLMR of ≈ −30 % in TaAs with electron mobility ≈ 1.8 × 10⁵ cm²/Vs [C-006]. [35], [36], [41] were not read. C_W is an absolute conductivity coefficient; comparing it across materials whose zero-field conductivities differ by orders of magnitude is not informative without normalization.

**Alternatives.** Not applicable.

**Standard practice.** P-33: a magnitude comparison needs the numbers and a normalization.

**Strongest reading.** Not established; the CGeSn NLMR (≈ 1.5 % at 9 T) is much smaller in relative terms than the TaAs value in [40].

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-006
- **Would settle it:** a table of C_W (and C_W/σ0) values from the cited works next to the CGeSn values.

### B-08: Reproduced across devices and three laboratories

**Check.** Fig. S5 shows NLMR in two NTT C18 devices (≈ 5 K) and three RIKEN devices (C6, C12, C18, 1.5 K), with the same carbon ordering as in the main text. What is reproduced is the NLMR only: no angular, PHE or C0 data are shown for the extra devices, and they come from the same wafers (P-31). The claim says "core aspects" and is supported in that sense.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04, B-06
- Registry changes made in this phase: none
