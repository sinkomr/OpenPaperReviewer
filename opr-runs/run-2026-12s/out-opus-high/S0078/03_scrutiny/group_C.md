# Group C: Inverse modelling and the latent descriptor

Passages re-read: pp. 9–11 (Sec. II B, second half, Eq. 1, Fig. 6), pp. 16–17 (Sec. III), pp. 25–26 (device-level simulations). Fig. 6a and 6b read from 300-dpi crops. Reference [32] (arXiv:2609.10799v2) read in full text in this phase (see `04_references/ref_32.md`), because these verdicts turn on it.

### C-01: Regime defect states retrieved by reconstructing I–V curves

**Claim (verbatim).** "each switching regime is assigned a corresponding effective internal defect-state representation retrieved from device-level simulations by reconstructing corresponding I−V characteristics." (p. 9)

**Internal evidence.** The paper gives no fitting objective, search procedure, parameter uncertainties or test of uniqueness; Fig. 4c shows one black CIC curve per regime. The paper itself says the CIC state variables are "effective latent descriptors of the internal transport environment rather than direct physical concentrations" (p. 26).

**Literature.** [32] (C-001), the source of the sets, describes them as "representative, physically motivated parameter sets informed by prior device-level studies" and "one representative simulation obtained using a physically plausible parameter set (Table 2) for each case". Its Table 2 varies nine parameters together across the seven regimes (N_dVo, N_dCu, l_Cu, w_t, both barrier heights, σ_SiO, ε_r, C_PF). It states that conduction contributions "may not be uniquely distinguishable from curve fitting alone". It also states that the V_O values "were chosen to represent capacitive-type devices in the 10²⁵ m⁻³ range, memristive behavior in the optimal 10²⁶ m⁻³ range, and more resistive-type switching at higher densities approaching 10²⁷ m⁻³", citing as motivation this very paper's finding of "a nonlinear increase in oxygen-vacancy density from the wafer center toward the edge" ([32], ref. [34] there is arXiv:2609.30047).

**Alternatives.** Other parameter sets (e.g., different barrier heights with fixed V_O) could reproduce the same centroids; nothing in either paper excludes this.

**Standard practice.** P-26: an inverse problem needs a stated objective, a fit, uncertainties and an identifiability check. P-7: the choice was guided by the expected outcome.

**Strongest reading.** For each regime, a hand-chosen CIC parameter set exists whose simulated curve resembles the regime centroid.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 26, Fig. 4c; C-001
- **Would settle it:** a fit of the CIC model to each centroid with a stated objective, reporting the posterior or profile likelihood of n_VO and n_Cu
- **Summary:** One chosen parameter set per regime reproduces each centroid; it is not a fitted or unique inversion, and V_O values were chosen with this paper's result in view.

### C-02: Fig. 6a shows a correlation between n_Cu and n_VO

**Check.** Fig. 6a plots seven (n_VO, n_Cu) pairs: (0.030, 0.08), (0.050, 0.30), (0.080, 0.40), then (0.30, 0.80, 3.0, 6.0; all 0.50) nm⁻³. They are monotonically related, as the claim says. These are model inputs from [32] Table 2/S3 (C-001), not measured quantities (see C-03). [32] Table 2 lists 9 × 10²⁶ m⁻³ for abrupt switching, while its Table S3 and Fig. 6a here give 8 × 10²⁶ m⁻³ (0.80 nm⁻³), a minor inconsistency within [32].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The seven plotted parameter pairs are monotonically related, as stated.

### C-03: n_Cu and n_VO are not independent but follow a shared trajectory

**Claim (verbatim).** "indicating that both quantities are not independent descriptors but instead arise from a shared underlying defect state trajectory." (p. 9)

**Internal evidence.** Four of the seven points sit exactly on n_Cu = 0.50 nm⁻³; only three points constrain the rise of a three-parameter function (Eq. 1). The points are input parameters chosen per regime, not outputs of an inference.

**Literature.** [32] (C-001) states how n_Cu was set: "N_dCu increases from 8 × 10²⁵ m⁻³ in the capacitive regime to 5 × 10²⁶ m⁻³ in the gradual switching regime and is then kept constant for the subsequent abrupt switching and resistive regimes. This represents the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching". The saturation in Fig. 6a is therefore this stated assumption, and the co-variation is the ordering chosen for both parameters along the regime sequence.

**Alternatives.** Co-variation by construction (both inputs chosen to increase along the regime sequence): this explanation is documented by the source, so it is not merely possible.

**Standard practice.** P-26, P-7: a correlation between two inferred parameters can support a shared cause only if they are inferred independently with uncertainties, ideally with the cross-correlation of the estimates reported.

**Strongest reading.** In the representative parameter sets, Cu-related defect density was chosen to rise with V_O density up to the gradual-switching regime and then held fixed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a, p. 9; C-001
- **Would settle it:** independent fits of n_Cu and n_VO per regime (or per device), with their joint uncertainty, or a measured Cu distribution versus position
- **Summary:** The co-variation and the saturation are properties of hand-chosen inputs; the source states that n_Cu was held constant by assumption.

### C-04: Eq. (1) coefficients and 2.53 % error

**Claim (verbatim).** "With a relative error of 2.53 %, the coefficients were determined to equal nmax Cu = 0.50 nm−3 , k = 32.7 nm3 and nmin VO = 0.02 nm−3 ." (p. 9)

**Internal evidence.** Recomputed with the printed coefficients: n_Cu(0.030) = 0.50 [1 − exp(−32.7 × 0.010)] = 0.50 × 0.279 = 0.139 nm⁻³, against the plotted 0.08 (error 74 %); n_Cu(0.050) = 0.313 (plotted 0.30); n_Cu(0.080) = 0.430 (plotted 0.40). The mean relative error over the seven points is 12 %, not 2.53 %. The plotted curve crosses zero at n_VO ≈ 0.0235 nm⁻³, and with n_VO^min = 0.0235 the mean error is 4.1 %; a free fit gives n_max = 0.50, k ≈ 37 nm³, n_min ≈ 0.025 nm⁻³ with 1.2 % mean error. Because n_Cu is very sensitive to n_VO^min near the capacitive point, one significant figure is too few. Units are consistent (k in nm³ times a density in nm⁻³ is dimensionless). The fit has three parameters and three informative points, so a small error carries little information.

**Strongest reading.** A saturating exponential describes the seven chosen points well, with n_VO^min ≈ 0.024–0.025 nm⁻³ rather than the printed 0.02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 6a
- **Would settle it:** the coefficients to three significant figures and the definition of the error metric
- **Summary:** The printed n_VO^min = 0.02 gives 74 % error at the capacitive point; the curve drawn implies ≈0.024; the 2.53 % metric is undefined.

### C-05: Reconstructed V_O density is a latent descriptor of disorder and topology

**Claim (verbatim).** "inverse modeling identifies the reconstructed oxygen-vacancy density as an effective latent descriptor capturing the combined influence of structural disorder and defect topology." (abstract S4)

**Internal evidence.** The "inverse modelling" is the choice of one CIC set per regime (C-01), in which nine parameters co-vary ([32], C-001). Selecting n_VO as "the principal defect state coordinate" (p. 9) rests on Eq. 1 (C-03), i.e., on the assumption that n_Cu follows n_VO. The CIC model "intentionally represents the internal material state through effective defect-state coordinates only, without explicitly incorporating detailed chemical composition, atomistic network topology, or mechanical and structural descriptors" (pp. 25–26). So nothing in the inversion can identify structural disorder or topology; the link to them is made in the Discussion (p. 17) by appeal to the MD regimes (D-07, D-09), which are not quantitatively connected to the CIC parameters.

**Literature.** C-001: V_O values were chosen to span 10²⁵–10²⁷ m⁻³ along the regime sequence, motivated by this paper's own radial trend.

**Alternatives.** n_VO may simply be a label for the ordering of regimes from low to high conductivity, any monotone combination of the co-varied parameters serving equally (e.g., σ_SiO or C_PF in [32] Table 2 rise monotonically too).

**Standard practice.** P-26, P-13.

**Strongest reading.** Within the chosen CIC parameter sets, the seven regimes are ordered monotonically in n_VO, so n_VO can serve as a one-dimensional label of the regime sequence; that it captures structural disorder and defect topology is an interpretation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: pp. 9, 25–26; C-001
- **Would settle it:** an inversion in which n_VO is fitted with uncertainties, and a quantitative mapping from MD descriptors (n_VO, Si–Si fraction) to CIC parameters
- **Summary:** n_VO orders the chosen regime parameter sets, but the model contains no disorder or topology, and the sets were chosen, not inferred.

### C-06: The latent descriptor is strongly coupled to Cu redistribution

**Claim (verbatim).** "This latent descriptor is strongly coupled to both Cu redistribution and electrical response" (abstract S5; this block judges the Cu part)

**Internal evidence.** The only evidence for coupling with Cu is Fig. 6a and Eq. 1 (p. 9), on which the Discussion builds "a defect-enabled but self-limiting redistribution process" (p. 17). No Cu measurement versus position or process (TEM, SIMS, XPS) is reported in this paper. Fig. S3 is Eq. 1 applied to Fig. 6b ("technically redundant", SI p. 3).

**Literature.** C-001 shows that the n_Cu values are inputs and that their saturation is "the assumption that the Cu-PC-related defect landscape is effectively established from the onset of memristive-type switching". [31] (C-002, abstract) reports thermal evolution of Cu into pancake-like particles that underlies analog switching; it links Cu morphology to switching, not to V_O density. [45] (Guzman et al.) was not opened; not relied on.

**Alternatives.** The coupling is an input assumption (documented in C-001); Cu redistribution could equally be independent of V_O and depend on anneal history or t_deg.

**Standard practice.** P-13: an independent measurement of Cu distribution versus the reconstructed n_VO.

**Strongest reading.** None beyond the input assumption: the evidence does not bear on Cu redistribution. The separate, outside observation that Cu morphology evolves with annealing (C-002) does not involve the latent descriptor.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Fig. 6a, p. 9, p. 17, SI p. 3; C-001
- **Would settle it:** a Cu-distribution measurement (e.g., cross-sectional TEM/EDX) on devices from centre and edge, compared with the reconstructed n_VO
- **Summary:** The n_Cu–n_VO coupling is an input assumption of the CIC parameter sets, stated as such in [32]; no Cu measurement supports it.

### C-07: Linking hidden material properties to observable device characteristics

**Claim (verbatim).** "linking otherwise hidden material properties to observable device characteristics." (abstract S5; this block judges the electrical-response part)

**Internal evidence.** The coupling of n_VO to electrical response is built in: each regime (an electrical class) is assigned an n_VO value (C-01), so ⟨n_VO⟩ is a weighted label of the regime mix (C-08). Within the CIC model, [32] (C-001) shows mechanistically that higher V_O density raises currents and shifts responses from interface-type to filamentary-type; that is a model result. The "hidden material properties" are not measured anywhere (p. 26: "effective latent descriptors … rather than direct physical concentrations").

**Strongest reading.** Within the CIC model, V_O density is one of the parameters that moves the simulated I–V response from capacitive toward resistive, so a regime label can be translated into a model V_O density.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 9, 26; C-001
- **Would settle it:** an independent material measurement (e.g., V_O-sensitive spectroscopy or EPR) on devices of different regimes
- **Summary:** The link to electrical response holds inside the CIC model by construction; no hidden material property is measured.

### C-08: Ensemble-averaged expectation value

**Claim (verbatim).** "By weighting the regime-specific defect states (densities) with the experimentally observed cluster yield distributions, an ensemble averaged defect state expectation value is obtained for each process condition." (pp. 9–10)

**Internal evidence.** Recomputed from Fig. 5 yields and Fig. 6a values. 125 W/50 s, r ≈ 2 mm: arithmetic Σ Y_c n_c = 0.27·0.03 + 0.34·0.05 + 0.12·0.08 + 0.03·0.3 + 0.09·0.8 + 0.06·3 + 0.09·6 ≈ 0.84 nm⁻³; geometric exp(Σ Y_c ln n_c) ≈ 0.12 nm⁻³. Fig. 6b reads 0.13. At r = 50 mm: arithmetic ≈ 2.6, geometric ≈ 1.07; Fig. 6b 1.09. 200 W/50 s centre: arithmetic 0.91, geometric 0.11 (Fig. 6b 0.11); edge: arithmetic 1.8, geometric 0.57 (Fig. 6b 0.58). Fig. 6b therefore shows a log-space (geometric) mean, not the arithmetic expectation the text and caption ("expected value") describe. The choice matters: the centre-to-edge contrast is ≈ 8× (geometric) versus ≈ 3× (arithmetic) at 125 W, and the arithmetic centre values (≈ 0.85) are not "comparatively low" relative to the edge in the way Fig. 6b shows.

**Strongest reading.** Fig. 6b is a yield-weighted log-average of the regime n_VO values; the qualitative trends (edge > centre; 125 W edge > 200 W edge) hold under either average.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5, 6a, 6b
- **Would settle it:** a statement of the averaging used, and Fig. 6b recomputed with both averages
- **Summary:** Fig. 6b matches a geometric, not arithmetic, yield-weighted mean; the method is mis-described and magnitudes depend on it.

### C-09: Low-defect centre largely independent of conditions

**Check.** Fig. 6b gives ⟨n_VO⟩ ≈ 0.11–0.13 at r = 0 and 0.17–0.20 at r = 20 mm in all six (P, t) combinations read (±20 %), so the centre is low and similar across conditions as stated (for the averaging used, C-08). Its meaning as a material "process window" rests on C-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 6b shows ⟨n_VO⟩ ≈ 0.11–0.20 nm⁻³ inside r ≈ 20 mm for every condition plotted.

### C-10: Radial defect trend consistent with the distribution of switching types

**Check.** ⟨n_VO⟩ (Fig. 6b) is computed from the yields of Fig. 5 with fixed regime weights ordered from capacitive (low) to resistive (high) (C-08), so its consistency with the distribution of switching types holds by construction. The statement is true but adds no independent evidence; the agreement with [33], [34] is general background (not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True by construction, since ⟨n_VO⟩ is a weighted relabelling of the Fig. 5 yields; it adds no independent support.

### C-11: At 125 W the radial increase starts earlier and rises higher

**Claim (verbatim).** "At lower power, that is 125 W, the radial defect increase emerges earlier (approximately 20 mm), exhibits a steeper nonlinear rise, and reaches substantially higher edge defect densities than at 200 W, where comparable amplification is shifted to larger radii (approximately 35 mm)" (p. 11)

**Internal evidence.** Fig. 6b, 50 s: 125 W rises 0.20 (20 mm) → 0.47 (30) → 0.72 (35) → 1.1 (50); 200 W rises 0.17 → 0.25 → 0.31 → 0.58. The 125 W edge is ≈ 2× higher and steeper: shown. The 200 W rise does not begin at ≈ 35 mm; it rises smoothly from ≈ 10–20 mm at a lower slope, so "shifted to larger radii" depends on an undefined onset threshold. No uncertainty is given, and the edge values sit where device coverage is thin (B-08).

**Strongest reading.** The reconstructed defect measure rises more steeply and to ≈ 2× higher edge values at 125 W than at 200 W.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** a defined onset criterion and confidence bands from wafer-level bootstrap
- **Summary:** 125 W rises more steeply and higher at the edge; a distinct onset shift to ≈35 mm at 200 W is not visible.

## Group C summary

- Verdicts: 3 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-05, C-08 (D-06, D-09, E-01, E-09)
- Registry changes made in this phase: none
