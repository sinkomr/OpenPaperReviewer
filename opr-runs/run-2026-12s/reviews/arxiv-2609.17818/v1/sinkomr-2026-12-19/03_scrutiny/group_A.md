# Group A: Device, thermometry and calibration

### A-01: Tunnel coupling range

**Check.** Fig. 1(b) (p. 17) shows about ten t_c values against V_MG, from about 10 µeV (V_MG ≈ −0.14 V) to about 390 µeV (−0.075 V), reading uncertainty ±10 µeV. The fits behind them are in Supplementary Note 3 (S3(g): 86.4 µeV, with a thermal-only curve for comparison) and Fig. 4(e) (210.2 ± 9.3 µeV). At the low end the fit cannot resolve t_c below about k_B T_e (Fig. 4(b): 6.5 ± 8.2 µeV), so the low values are upper bounds, which is what "below 20 µeV" says (P-28).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1(b) and the fits behind it show t_c from at most about 20 µeV to about 390 µeV.

### A-02: Unheated electron temperature

**Check.** Fig. S2(b) (p. 25) gives T_e = 187.7 ± 0.4 mK from the Coulomb-blockade peak and 188 ± 5 mK from the charge-sensor broadening, for a single L-QD; Fig. 1(c) shows T_e(0 nA) ≈ 0.22 ± 0.02 K in the DQD. "Approximately 200 mK" is within the scatter of both. The cross-check was made at base temperature with a single-dot lever arm of 39.7 meV/V, whereas the DQD lever arms in Table S1 are 54–76 meV/V; this does not affect the claim as written (the value of the unheated T_e) and is taken up in Methods topic 3 (P-29).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two independent thermometers agree at about 188 mK, consistent with "approximately 200 mK".

### A-03: Temperature balance between the reservoirs

**Claim (verbatim).** "The minute temperature difference between the two reservoirs, which is about 10 mK, confirms that no significant thermal imbalance was generated." (p. 5)

**Internal evidence.** Fig. 1(c) (400 dpi crop): at 10 nA T_e,L ≈ 0.47 K and T_e,R ≈ 0.49 K (difference ≈ 0.02 K, reading ±0.03 K). At larger currents the two diverge: 0.05–0.13 K at 15–19 nA (digitised in Phase 7: 0.13 K at 15 nA, 0.05 K at 16–17 nA, 0.12 K at 19 nA) and about 0.12 K at 20 nA (L ≈ 0.84 K, R ≈ 0.96 K). Fig. 5(a) data were taken at 20 nA (p. 9). The Maxwell derivation assumes T_e,L ≈ T_e,R (Supplementary Note 5).

**Literature.** C-002 (Child et al.) names full thermal equilibration of the reservoir under local heating as one requirement, to be balanced against the advantage of very local heating.

**Alternatives.** A systematic L–R difference of about 10–15 % at 20 nA could change the extracted entropy for the data taken at that current. Nothing in the paper separates the two cases except Fig. S6, where 10 nA and 20 nA give the same plateau values (E-04).

**Standard practice.** Report T_e for each heater current actually used (P-25). Not done for 20 nA.

**Strongest reading.** At about 10 nA (Figs. 3, 4) the two reservoirs agree to within the 0.03 K reading uncertainty; at 20 nA (Fig. 5(a)) they differ by about 0.1 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c), p. 17; Fig. S6, p. 34
- **Would settle it:** a table of T_e,L and T_e,R at every heating current used for a data set.
- **Summary:** About 10 mK holds near 10 nA; Fig. 1(c) shows about 0.1 K at 20 nA, the current used for Fig. 5(a).

### A-04: No bias or potential shift from the heating current

**Check.** Fig. S4(c) (equal and opposite currents) shows the transition at its original position; Fig. S4(d) shows a clear shift when the currents are not balanced, so the test is sensitive to the effect it is meant to exclude. The resolution of this test is not stated; a requirement of about 1 µeV or less on the chemical-potential shift for ΔT ≈ 25 µeV (about 4 % entropy error per µeV, C-002) is not demonstrated directly. The entropy plateaus themselves (ln 2 and ln 4 within about 0.1 in Fig. 3(d) and 4(c)) bound the combined effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Balanced currents leave the transition in place and unbalanced ones do not, but the shift is not bounded in µeV.

### A-05: Temperature rise of about 300 mK

**Check.** From Fig. 1(c), T_e(10 nA) − T_e(0 nA) ≈ 0.48 − 0.22 = 0.26 K with ±0.03 K reading uncertainty. The fitted Δθ in Fig. 3(b) is 0.299 and 0.302 mV; ΔT = α Δθ / k_B gives 317 mK for α_δ = 91 meV/V, 216 mK for α_LL = 62 meV/V and 240 mK for α_ε = 69 meV/V. The lever arm for Fig. 3 is not in Table S1 (Q-5), so the value cannot be reproduced exactly; "≈ 300 mK" agrees with the Fig. 1(c) reading to within about 1.3 times its uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 1(c) gives 0.26 ± 0.03 K and the fitted widths give 0.22–0.32 K depending on the lever arm.

### A-06: Average thermal energy of about 40 µeV

**Claim (verbatim).** "Along this path, … well exceeds the average thermal energy scale … ~40 µeV" (p. 6), with T̄_e = (T_e,0 + T_e,1)/2 for 0 and 10 nA.

**Internal evidence.** Recomputed: T_e,0 ≈ 200 mK (p. 5, Fig. S2: 188 mK) and ΔT_e ≈ 300 mK (p. 7) give T_e,1 ≈ 500 mK and T̄_e ≈ 350 mK, so k_B T̄_e = 0.350 K × 86.17 µeV/K = 30.2 µeV. Fig. 1(c) alone gives (0.22 + 0.48)/2 = 0.35 K, again 30 µeV (±3 µeV). A value of 40 µeV needs T̄_e = 464 mK, i.e. T_e,0 + T_e,1 = 0.93 K. The same 40 µeV is used for Fig. 4 and Fig. 5 (pp. 8–10), where the data sets were taken at other gate settings and for Fig. 5(a) at 20 nA.

**Literature.** None needed.

**Alternatives.** The thermal scale of each data set may differ from Fig. 1(c) (other cooldown or gate setting); the paper gives no per-data-set T_e.

**Standard practice.** An uncertainty and the inputs for each temperature used in a comparison with theory (P-3, P-4, P-15).

**Strongest reading.** The regime labels hold with either value (ε ≫ k_B T̄_e; t_c ≈ 6.5 µeV < k_B T̄_e < 2 t_c at 210 µeV). The stated number is not reproduced by the paper's own temperatures; they give about 30 µeV. It matters where the model needs the temperature quantitatively (D-03, F-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, p. 6 and p. 7 (T_e,0, T̄_e, ΔT_e); Fig. 1(c), p. 17
- **Would settle it:** T_e,0 and T_e,1 (with uncertainties) for each data set and the value of k_B T̄_e that enters each theory curve.
- **Summary:** The stated temperatures give k_B T̄_e ≈ 30 µeV, not 40 µeV.

### A-07: Reservoir coupling much smaller than the thermal energy

**Check.** Supplementary Note 2 (pp. 25–26): no Coulomb-blockade peaks are visible in direct transport in the entropy configuration; the conductance noise floor of about 0.001 e²/h bounds hΓ. Recomputed from the paper's own peak formula G_max = (e²/h)·hΓ/(8 k_B T_e) (it reproduces the measured peak 0.052 e²/h for hΓ = 6.75 µeV and T_e = 188 mK): hΓ ≲ 0.001 × 8 × k_B T_e ≈ 0.13 µeV at 188 mK and 0.2–0.3 µeV at 30–40 µeV, i.e. 100–300 neV rather than "several tens of neV", for symmetric coupling; for asymmetric coupling the bound on the weaker lead is looser. Either way Γ is below 1 % of k_B T_e, and the sensor fits (Fig. S5) show thermally broadened steps with the expected ln 3 peaks in Fig. 3(d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Γ ≪ k_B T_e holds by two orders of magnitude, although the quoted bound is tighter than the noise floor allows.

### A-08: Only charge and spin are thermally active (bias spectroscopy)

**Claim (verbatim).** "bias spectroscopy confirms that the observed excited state lies well above the thermal energy scale" (p. 7)

**Internal evidence.** Supplementary Note 1 (p. 24): an excited state at ΔE = 300 µeV, about 7 k_B T̄_e at 40 µeV, was seen "exclusively" in the bias-spectroscopy data for Fig. 4(a–c); "no other measurements exhibited similar features within the applied bias range", and the bias range is not given. For Fig. 5(c) the paper states that the singlet–triplet splitting in (0,2) is "on the order of a few hundred µeV" from refs. 4, 22, 28–30, not measured here (p. 9).

**Literature.** Refs. 22, 41 are general sources for orbital and exchange spectra in few-electron dots; not opened in this run.

**Alternatives.** Orbital or valley degeneracies that lie within the thermal window would add states to the counts; the measured plateau values (ln 2, ln 4, ln 1 in (0,2)) leave little room for them in the configurations measured.

**Standard practice.** State the bias range searched for every configuration used (P-8, P-13).

**Strongest reading.** For the Fig. 4(a–c) configuration, the excited state lies at 300 µeV. For the other data sets, absence of features in an unstated bias window, together with entropy plateaus at the spin-and-charge counts, supports the same picture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Supplementary Note 1, p. 24; Fig. 5(c), p. 21
- **Would settle it:** bias spectroscopy (with its range) at each gate setting, or a singlet–triplet splitting measurement in the (0,2) region.
- **Summary:** Measured for the Fig. 4(a–c) setting only; for the others the evidence is absence in an unstated range plus the plateau values.

## Group A summary

- Verdicts: 5 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-05, A-06
- Registry changes made in this phase: none
