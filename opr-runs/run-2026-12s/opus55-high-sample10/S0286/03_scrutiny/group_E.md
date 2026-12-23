# Group E: Impedance spectroscopy

Passages re-read: §2.3 (p. 3), §3.5 (pp. 9–10), Tables 5–6, Fig. 8. Fig. 8 was read from the embedded image after calibration against its axis ticks. Points are read to about ±2 % of full scale; the phase of the lowest-frequency points to about ±2°.

Calculations used below (all from the paper's numbers):

1. **Phase bound.** For Rs + (R‖CPE) + W, every element has a phase in [0°, 90°). Rs has 0°. R‖CPE, with Z_CPE = 1/(Q(jω)ⁿ), has a phase between 0 and nπ/2. W has exactly 45°. The phase of a sum of impedances lies within the range of the summands' phases, so arg Z ≤ max(n·90°, 45°) at every frequency. The NiHCF point at 0.1 Hz (Z′ ≈ 4.0 × 10³ Ω, −Z″ ≈ 9.35 × 10³ Ω) has arg Z = arctan(9.35/4.0) ≈ 67° (±2°), so the model needs n ≥ 67/90 ≈ 0.74 (±0.02). The fitted n = 0.60 caps the model's phase at 54°. The same bound for FeHCF (66° → n ≥ 0.73) and CoHCF (58° → n ≥ 0.64) is met by the fitted 0.80 and 0.72.
2. **Forward simulation of Table 6 at 0.1 Hz** (ω = 0.628 s⁻¹). W read as a Warburg coefficient σ in Ω s⁻¹ᐟ², as the stated units imply: Fe 141 − 15j Ω, Co 3540 − 1391j Ω, Ni 1645 − 1488j Ω. W read as a Warburg admittance Y₀ in S s¹ᐟ², the usual software convention: Fe 1434 − 1308j Ω, Co 5324 − 3175j Ω, Ni 2537 − 2380j Ω. Data (Fig. 8a): Fe ≈ 270 − 600j Ω, Co ≈ 3620 − 5800j Ω, Ni ≈ 4000 − 9350j Ω. Neither reading reproduces any of the three spectra within 10 %. The best case is the Co real part under the σ reading.

### E-01: Depressed response with no clear semicircle, quasi-linear low-frequency region

**Check.** Fig. 8a,b: none of the three spectra shows a resolved high-frequency arc. Each rises steeply from Rs ≈ 18 Ω towards a quasi-linear low-frequency branch. This matches the description.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a,b
- **Would settle it:** —
- **Summary:** Fig. 8 shows no resolved semicircle and a quasi-linear low-frequency branch for all three films.

### E-02: Distributed transport rather than a single charge-transfer process

**Claim (verbatim).** "These characteristics indicate distributed ionic and electronic transport rather than a single charge-transfer process." (§3.5, p. 9)

**Internal evidence.** No semicircle is resolved and the low-frequency lines are steeper than 45° (E-01, E-09). That is consistent with a distribution of time constants. It does not show that electronic transport is involved: no measurement separates ionic from electronic contributions, for example a bias or thickness dependence, or a transmission-line fit.

**Alternatives.** A thin redox film at its formal potential behaves as a finite-length diffusion element with a reflecting boundary. That gives a short 45° segment and then a near-vertical capacitive line, the shape in Fig. 8, with no need for a distribution. A fast charge transfer (small R_ct) also makes the arc invisible above 100 kHz–1 kHz.

**Standard practice.** Transmission-line or finite-diffusion models compared against a simple CPE model, and spectra at several potentials or thicknesses (P-28).

**Strongest reading.** The spectra are not described by a single RC charge-transfer arc.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** E-01
- **Basis:** paper: Fig. 8; §3.5 p. 9
- **Would settle it:** Fit a finite-length (reflective) diffusion or transmission-line model and compare its residuals with those of the CPE model.
- **Summary:** The spectra are not a single RC arc, but the shape fits finite-length diffusion; electronic transport is not isolated.

### E-03: Impedance rises by more than an order of magnitude from FeHCF to NiHCF

**Check (calculation).** Fig. 8a, lowest-frequency points: |Z| ≈ 658 Ω (Fe) and ≈ 1.02 × 10⁴ Ω (Ni), a factor of ≈15. The real parts give 270 → 4000 Ω, a factor of ≈15. The claim holds on either measure. It compares three KCl films of different metals, not electrolytes; in the abstract it reads as a metal comparison.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a
- **Would settle it:** —
- **Summary:** From Fig. 8a the low-frequency impedance rises about 15-fold from FeHCF to NiHCF.

### E-04: Z′ from 2.6 × 10² to 9.0 × 10³ Ω, about 1.5 orders

**Claim (verbatim).** "The low-frequency real impedance increases from approximately 2.6 × 10² Ω for FeHCF to nearly 9.0 × 10³ Ω for NiHCF, corresponding to an increase of approximately one and a half orders of magnitude" (§3.5, p. 9)

**Internal evidence.** In Fig. 8a the NiHCF lowest-frequency point is at Z′ ≈ 4.0 × 10³ Ω and −Z″ ≈ 9.35 × 10³ Ω. The 9.0 × 10³ Ω in Table 5 and the text matches the imaginary part, not the real part. The real-part ratio is ≈15 (1.17 decades), not ≈35 (1.54 decades). The FeHCF (2.6 × 10²) and CoHCF (3.6 × 10³) Z′ values in Table 5 agree with the plot (≈270 and ≈3620 Ω).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 8a; Table 5
- **Would settle it:** Tabulate Z′ and −Z″ at 0.1 Hz for each film from the measured data.
- **Summary:** The NiHCF value of 9.0 × 10³ Ω is the imaginary part in Fig. 8a; the real part is ≈4.0 × 10³ Ω, a 15-fold rise.

### E-05: Fits reproduce the spectra within 10 %

**Claim (verbatim).** "The fitted spectra reproduce the experimental response with relative fitting errors below 10%, indicating satisfactory agreement between experiment and model." (§3.5, p. 10)

**Internal evidence.** (i) The fit lines drawn in Fig. 8 leave the data at low frequency. NiHCF's fit ends at −Z″ ≈ 7.7 × 10³ Ω against ≈ 9.35 × 10³ Ω in the data (−18 %). CoHCF's fit ends at ≈ 6.5 × 10³ against ≈ 5.8 × 10³ (+12 %). FeHCF's fit reaches −Z″ ≈ 620 Ω at Z′ ≈ 207 Ω where the data are at Z′ ≈ 440 Ω (Fig. 8b). (ii) The Table 6 parameters, simulated, reproduce none of the spectra under either reading of W (calculation 2). The Fe real part is off by a factor of 2 to 5 and the Ni imaginary part by a factor of 4 to 6. (iii) The NiHCF n = 0.60 cannot produce the measured 67° phase (calculation 1). (iv) The quoted χ² (1.4–3.7 × 10⁻²) is given without its weighting or normalization, and "relative fitting error" is not defined. No parameter uncertainties are given.

**Literature.** [78] (Brug et al. 1984; record only, C-004) concerns converting CPE parameters to capacitance. It does not validate this fit.

**Alternatives.** Table 6 may hold transcription errors (for instance in W's units, or in Q and n for NiHCF). If so, the drawn fit lines may come from parameters other than those tabulated.

**Standard practice.** Residual plots against frequency (Kramers–Kronig check), parameter confidence intervals, a stated weighting (P-9, P-10, P-17, P-28).

**Strongest reading.** A Randles-type CPE circuit roughly captures the shape of the spectra. The tabulated parameters are not shown to describe them.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a,b; Table 6
- **Would settle it:** Publish the spectra as data, with the fitted parameters, their confidence intervals, the weighting and the residuals.
- **Summary:** The drawn fits deviate by more than 10 %, and the Table 6 parameters reproduce none of the spectra.

### E-06: Transport resistance up almost two orders from FeHCF to NiHCF

**Check.** Table 6 R: 1.3 × 10² → 8.9 × 10³ Ω, a factor of 68. The arithmetic is right. But the parameters do not reproduce the spectra (E-05), so the value of R cannot be relied on. The model-free rise in |Z| is ≈15-fold (E-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Table 6; Fig. 8a
- **Would settle it:** A fit that reproduces the data, with uncertainties on R (E-05).
- **Summary:** The 68-fold rise in R comes from fit parameters that do not reproduce the spectra.

### E-07: CPE exponent falls systematically from 0.80 (Fe) to 0.60 (Ni)

**Claim (verbatim).** "The constant phase element exponent decreases systematically from n = 0.80 for FeHCF to n = 0.60 for NiHCF, indicating increasingly non-ideal capacitive behavior." (§3.5, p. 10)

**Internal evidence.** In the model used, the phase never exceeds max(n·90°, 45°) (calculation 1). The NiHCF data reach ≈67° at 0.1 Hz, which needs n ≥ 0.74. The value 0.60 is therefore incompatible with the NiHCF spectrum in the paper's own Fig. 8. The lower bound for NiHCF (0.74) is above the CoHCF fit value (0.72), so the data do not support a monotonic decrease Fe → Co → Ni. The FeHCF (66°) and CoHCF (58°) phases are compatible with their fitted n. No uncertainty is given for any n.

**Alternatives.** A different model, for instance with a CPE in place of W, could give a lower n for NiHCF. That model's n would then mean something different. The paper reports this model.

**Standard practice.** n with confidence intervals. A check that the fitted circuit reproduces the measured phase (P-17, P-28).

**Strongest reading.** FeHCF n ≈ 0.8 and CoHCF n ≈ 0.7. The NiHCF n under this model is at least 0.74.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Depends on:** E-05
- **Basis:** paper: Fig. 8a; Table 6
- **Would settle it:** Refit NiHCF with the phase at 0.1 Hz included and report n with its confidence interval.
- **Summary:** NiHCF's 67° phase at 0.1 Hz requires n ≥ 0.74 in this model; 0.60 is impossible, and the decrease is not shown.

### E-08: CPE exponent as an empirical descriptor of heterogeneity

**Check.** The statement is cautious and matches the literature. Hirschorn et al. (C-001; [62]; abstract read) attribute CPE behaviour to "the distribution of physical properties in films, in the direction normal to the electrode surface"; the abstract treats it as one possible origin ("may be attributed"), not a unique one. [61] could not be accessed (ref_61). The caution is later dropped in the abstract and in F-01 ("revealing a strong correlation between structural disorder and transport dispersion").

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: §3.5 p. 10
- **Would settle it:** —
- **Summary:** Calling n an empirical descriptor agrees with Hirschorn et al.; the abstract later reads more into it.

### E-09: No ideal 45° region, so not semi-infinite Fickian diffusion

**Check.** Fig. 8: the low-frequency branches have phases of ≈58–67° at 0.1 Hz, and no extended 45° segment is visible. The dashed 45° reference in Fig. 8b makes this plain. The inference is standard (finite-length or anomalous diffusion; [79], [80] not opened).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8a,b
- **Would settle it:** —
- **Summary:** The low-frequency branches are steeper than 45°, so semi-infinite diffusion does not describe them.

### E-10: Solution resistance ≈ 18–20 Ω for all films

**Check.** Rs is 18.5, 18.7 and 17.8 Ω in Table 5 and 18.0, 20.0 and 18.1 Ω in Table 6, consistent with the high-frequency intercepts in Fig. 8b. All three films were measured in the same 1 M KCl in the same cell.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables 5–6; Fig. 8b
- **Would settle it:** —
- **Summary:** Rs is 18–20 Ω for all three films in both tables and in Fig. 8b.

## Group E summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-05, E-07
- Registry changes made in this phase: none
