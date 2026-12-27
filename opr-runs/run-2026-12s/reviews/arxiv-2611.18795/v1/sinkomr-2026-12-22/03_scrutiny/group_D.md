# Group D: Molecular dynamics

### D-01: 0.01 ML suppresses ZA phonons

**Claim (verbatim).** "amorphous carbon coverage of only ~0.01 monolayer is sufficient to suppress out-of-plane flexural acoustic (ZA) phonons" (Abstract; Conclusions)

**Internal evidence.** Uncorrected κ (Fig. S5): 1280, 670, 440, 380, 405, 410 W/(m·K) for 0 to 0.07 ML, so saturation near 0.01 ML appears in the raw data. Fig. 4c: out-of-plane share falls from 50 to 24%. Projection is by vibration direction, not the ZA branch (ZO and other out-of-plane motion are included). One cell size (26.6×26.9 nm) and one adsorbate construction are used.

**Literature.** Lindsay et al. find flexural modes dominate clean single-layer κ [C-010]. Wu et al. support the force-noise correction method [C-005].

**Alternatives.** The saturation may depend on adsorbate clustering, cell size and potential accuracy (101.5 meV/Å force RMSE).

**Standard practice.** Cell-size and correction checks are not shown (P-12, P-26). No experiment fixes coverage.

**Strongest reading.** In this model, out-of-plane-polarised heat transport drops sharply and levels off near 0.01 ML.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b,c, S5; C-005
- **Would settle it:** ZA-resolved spectral analysis with size and potential convergence, and coverage measured experimentally.
- **Summary:** Holds as a model result for out-of-plane motion, not specifically ZA.

### D-02: ~70% reduction in κ

**Claim (verbatim).** "resulting in a drastic ~70% reduction in κ" (Introduction, p2)

**Internal evidence.** Raw ratio 380/1280 = 0.30, i.e. 70%. The corrected values keep this ratio only because one factor 1.55 multiplies all coverages.

**Literature.** Wu et al. state that the underestimate grows with κ, and they extrapolate 1/κ against total force noise per system [C-005]; the pristine correction should then differ from the 0.01 ML one.

**Alternatives.** A structure-specific correction would probably raise pristine κ more, enlarging the reduction; size not determined.

**Standard practice.** Per-coverage extrapolation (P-26).

**Authors' reply considered.** The uncorrected values alone give the 70% (Fig. S5), and a per-structure correction would likely enlarge the drop, so 'drastic' stands; the figure needs the caveat that it is uncorrected and for one potential and cell.

**Strongest reading.** A roughly 70% or larger reduction for this potential and cell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p12, Fig. S6; C-005
- **Would settle it:** Extrapolate to zero force error separately for pristine and 0.01 ML.
- **Summary:** The number depends on an untested uniform correction.

### D-03: stabilised ~585 W/(m·K)

**Claim (verbatim).** "the thermal conductivity is stabilized around 585 W/(m·K) after 0.01 ML" (Results, p7)

**Internal evidence.** Fig. 4b = Fig. S5 × 1.55 (380 → 589). Fig. S6, which defines the factor, has points at 1/κ ≈ 0.0030, 0.00324, 0.00376 and intercept ≈ 0.0019 m·K/W, i.e. κ0 ≈ 526, about 10% below 589; its lowest point (κ ≈ 333) also differs from 380. The factor 1.55 is consistent with the fitted line (κ0 over the fitted value at 101.5 meV/Å, about 340), but it is applied to a raw value of 380. Error bars in Fig. S6 are about ±15% to ±40%, so κ0 is weakly constrained. Calculation: applying the additive Eq. 2 term (about 1.0×10^-3 m·K/W) to the pristine raw value 1280 (1/κ = 7.8×10^-4) would give a negative 1/κ0, so the 0.01 ML fit does not transfer to pristine.

**Literature.** Wu et al. apply Eq. 2 per material and temperature [C-005].

**Alternatives.** The match to experiment (573) may be coincidental within these uncertainties.

**Standard practice.** Per-structure extrapolation with propagated fit error (P-26).

**Authors' reply considered.** 'Around 585' and the direct intercept of 526 agree within the Fig. S6 errors; those errors are also why the value is not established to the precision used for comparison with experiment.

**Strongest reading.** The model gives a saturated κ of a few hundred W/(m·K), of the same order as experiment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S5, S6, Eq. 2; C-005
- **Would settle it:** Per-coverage extrapolations with uncertainties.
- **Summary:** Corrected value is weakly constrained and inconsistent with its own fit.

### D-04: log fit formula

**Check.** Calculation: −0.17 − 0.1 ln(10^-7) = 1.44, not 1.0, at θ = 0. It does give about 0.52, 0.36 and 0.29 at 0.001, 0.005 and 0.01. It is a three-point fit over one decade.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b caption and inset
- **Would settle it:** Correct the formula or restrict its stated range to θ ≥ 0.001.
- **Summary:** The printed formula gives 1.44 at zero coverage.

### D-05: model and prior work match experiment

**Claim (verbatim).** "Both the surface adsorption models presented above and our previous computational work on substrate-supported graphene40 yield saturated thermal conductivities that are highly consistent with current experimental data" (Results, p7)

**Internal evidence.** The adsorption result matches only after the 1.55 factor (raw 380 vs 573 measured).

**Literature.** Ref 40 (Chen et al.) finds 609±19 for SiO2-supported single-layer graphene with an empirical potential [C-006]; it is not BLG and shows length insensitivity, not saturation with coverage. It also finds the substrate effect much weaker in few-layer graphene.

**Alternatives.** Agreement between different systems may be coincidence.

**Standard practice.** Compare like with like.

**Authors' reply considered.** The direct intercept (526) is still within about 10% of experiment, so rough agreement survives; 'highly consistent' does not, given the error bars and the single-layer comparison.

**Strongest reading.** Both models give values of a few hundred W/(m·K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p7; C-006; C-005
- **Would settle it:** An uncorrected and per-system-corrected BLG-on-support calculation.
- **Summary:** Agreement rests on a correction factor and a single-layer comparison.

### D-06: out-of-plane share ~20%

**Check.** Fig. 4c: 24, 19 and 23% at 0.01, 0.04, 0.07 ML. In-plane error bars are large at 0.04 ML.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted shares agree within errors.

### D-07: out-of-plane PDOS peaks fall

**Check.** Fig. 4d curves nearly overlap; the 13 and 19 THz peaks change by a few percent, and the in-plane peak near 41 THz changes as much or more, contrary to the accompanying remark that in-plane changes are negligible. Monotonic order cannot be read.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d
- **Would settle it:** Plot PDOS differences with coverage.
- **Summary:** A small change is visible; monotonic decrease and in-plane contrast are not.

### D-08: low-frequency MFP shortened

**Check.** Fig. 4g: clean MFP near 3000 nm at low frequency falls to about 100–200 nm with adsorbates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Figure shows the shortening.

### D-09: explains absent size effect

**Check.** With MFP at or below about 0.2 µm (Fig. 4g; B-03 estimate) no length dependence is expected at 1–30 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Model and independent estimate agree.

## Group D summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
