# Group D: Step size, temperature and switching dynamics

Re-read: pp. 3–5; Fig. 3(c,e,f) at 250 dpi; SI S1 (cooldown note), SI S4 and Fig. S9; Bergeret et al. Eq. (3) (C-001).

### D-01: ≈5 nA steps vs eΔ/ħ ≈ 18 nA

**Check.** Recomputed: eΔ/ħ for Δ = 76 µeV is 18.5 nA, which matches "≈ 18 nA". The steps in Fig. 3(c) are ≈4.7–5 nA. The comparison holds as written. With Δ* ≈ 55 µeV (the near-onset value) the ideal step would be 13.4 nA, which is still well above 5 nA.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: τ = 0.8 gives ≈55 % of the ideal step

**Check.** From Eq. (1), the maximum supercurrent of one channel relative to eΔ/ħ is 1 − sqrt(1 − τ). Computed numerically, τ = 0.8 gives 0.553, which matches "approximately 55%". The expected step is then ≈10 nA against ≈5 nA measured. The statement says only that this brings the estimate "closer", which is true.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: step heights reflect transmission, thermal occupation and switching dynamics

**Claim (verbatim).** "The measured step heights therefore reflect the combined influence of finite transmission, thermal ABS occupation, and switching dynamics, rather than the intrinsic critical current alone." (pp. 4–5)

**Internal evidence.** After the τ correction a factor of ≈2 remains (≈10 vs ≈5 nA). The paper's own data argue against thermal ABS occupation as a contributor at base temperature. In Fig. 3(f), ΔI*_SW is flat from ≈10 to 75 mK on all three plateaus, so the CPR at base temperature is not thermally reduced. A simple estimate agrees: for τ = 0.8 and Δ = 76 µeV the lowest Andreev energy is Δ sqrt(1 − τ) ≈ 34 µeV, and the thermal factor tanh(E_A/2k_BT) [C-001] at 20–50 mK is 1 to within 10⁻³. That leaves switching dynamics, which the paper says it cannot quantify (D-06). Two mechanisms are not considered: finite junction length (AH-2) and the gate dependence of Δ (B-04). Each reduces the current per mode.

**Literature.** Reduced steps in other SQPCs are cited ([25], [27], [31], [68]–[70]; records checked, texts not opened). Della Rocca et al. show that switching well below I_c is expected and can be modelled [C-005].

**Alternatives.** Finite length; a smaller gap in the QPC region than in the MAR measurement; premature switching of the reference junction; a scale-factor error in the current calibration (P-35). None is excluded.

**Standard practice.** A quantitative budget for the factor of ≈2 would be expected (AH-2, AH-3). It is not given.

**Strongest reading.** The steps are smaller than the ideal value; finite transmission explains about half of the deficit, and the rest is not quantitatively accounted for. Thermal ABS occupation is not a significant factor at base temperature on the paper's own Fig. 3(f).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c,f); C-001
- **Would settle it:** a quantitative estimate of the switching-induced reduction (e.g. from the measured escape rates in Fig. S9) together with a finite-length estimate, compared with the remaining factor of ≈2.

### D-04: single-mode regime suppressed faster than three-mode regime

**Claim (verbatim).** "The temperature dependence is particularly pronounced in the single-mode regime, where the signal is rapidly suppressed, whereas the three-mode regime appears more robust against thermal fluctuations." (p. 3)

**Internal evidence.** Read from Fig. 3(f): mode 1 falls from ≈3.8 to ≈1.5 nA by ≈180 mK (−60 %), mode 2 from ≈7.7 to ≈4.3 nA (−44 %), mode 3 from ≈13 to ≈9.7 nA (−25 %). The relative ordering supports the claim. Three features of the panel are unexplained. The mode-3 values are identical (≈9.7 nA) at eight temperatures from ≈137 to 200 mK. The mode-1 point at 200 mK (≈3.5 nA) breaks the trend, although the text says measurements are limited to below 200 mK. The mode-3 base value (≈13 nA) differs from the ≈15.5 nA peaks of Fig. 3(e) at the same V_G. SI S1 states that Fig. 3(e,f) come from a different cooldown of device A, with gate voltages adjusted; the caption does not say so (P-18).

**Alternatives.** A fit or extraction artefact (e.g. a parameter reaching a bound) would explain the constant mode-3 values. Changes in the reference junction's switching with temperature (Fig. S9(c,d): σ drops from ≈8 to ≈4 nA near 100 mK, and the mean I_SW falls) affect all plateaus and are not separated from the SQPC response.

**Strongest reading.** In relative terms, the one-mode signal is suppressed faster with temperature than the three-mode signal up to ≈180 mK. The highest-temperature points, and the panel's consistency with Fig. 3(e), are unexplained.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e,f); SI S1
- **Would settle it:** the raw CPR traces and fit results with uncertainties at each temperature for each plateau, and a definition of the plotted quantity.

### D-05: thermal occupation of excited ABSs

**Claim (verbatim).** "Consistently, ∆I∗SW decreases with increasing temperature for all three gate-voltage configurations, as shown in Fig. 3(f). This behavior is consistent with thermal occupation of excited ABSs, which also reduces the amplitude and skewness of the current–phase relation (CPR)." (p. 4)

**Internal evidence.** The decrease is shown (Fig. 3(f)). Fig. 3(e) shows the skewness and amplitude falling with T. The interpretation is qualitative: no curve from the finite-temperature short-junction formula (Eq. 3 of [C-001]) is compared with the data, though the paper has every input (τ_n, Δ*, T).

**Literature.** Thermal occupation of the upper ABS reduces the supercurrent: "at a finite temperature the negative contribution from the upper ABS leads to a decrease of the total supercurrent" [C-001].

**Alternatives.** The temperature dependence of the reference junction's switching (Fig. S9) and of the gap (Δ*(T) is nearly constant below 200 mK per Fig. 2(d), so the gap is not a major factor). The reference-junction dynamics are not excluded.

**Strongest reading.** The amplitude and skewness decrease with T, qualitatively as thermal ABS occupation predicts. A quantitative test that would separate it from switching dynamics is not made.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e,f); Fig. S9; C-001
- **Would settle it:** comparison of Fig. 3(f) with the finite-temperature short-junction prediction using the fitted τ_n and Δ*.

### D-06: conventional switching models do not describe the data

**Check.** SI S4 states that Monte Carlo simulations for moderately damped junctions "do not quantitatively reproduce" the switching distributions, and the paper draws the cautious conclusion that no quantitative correction is possible. The simulations themselves are not shown, but the claim is a statement of a limitation and the conclusion drawn from it is the conservative one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: σ increases approximately linearly above ≈150 mK

**Claim (verbatim).** "Above approximately 150 mK, the standard deviation increases approximately linearly with temperature, indicating a crossover towards thermally activated escape." (SI S4, p. 15)

**Internal evidence.** Read from Fig. S9(d): σ ≈ 10 nA at 8 mK, ≈8 nA at 25–50 mK, ≈7 nA at 75 mK, ≈4 nA at 100–150 mK, ≈3–4 nA at 160–180 mK, then ≈13 nA at 190 mK and ≈20 nA at 200 mK. Between 150 and 180 mK σ is flat, and it then jumps by a factor of 3–5 within 20 mK. This is not an approximately linear increase. The SPDs at 190–200 mK (Fig. S9(a), red) are broad and double-peaked, which suggests a change of switching regime rather than ordinary thermal activation.

**Strongest reading.** σ is flat up to ≈180 mK and rises abruptly above it. The stated linear trend is not what the figure shows.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9(a,d)
- **Would settle it:** σ(T) tabulated with uncertainties and finer temperature steps between 150 and 200 mK.

### D-08: strongly damped regime with retrapping and phase diffusion

**Claim (verbatim).** "This failure suggests that the junction operates in a strongly damped regime, in which repeated escape and retrapping events and phase diffusion become important and cannot be represented adequately by a single effective quality factor." (SI S4, p. 15)

**Internal evidence.** The basis is the failure of a moderately damped model, which is not shown, plus a comparison of R_N with another device that the paper itself says "does not permit a reliable estimate of Q". The decrease of σ with increasing T between 8 and 100 mK (Fig. S9(d)) is a known signature of phase diffusion with retrapping, which the paper does not use as evidence but which is consistent with the claim.

**Alternatives.** Electromagnetic-environment effects and the coupled two-junction dynamics of the SQUID, which the paper itself names, are not separated from strong damping.

**Strongest reading.** The switching statistics are not captured by a moderately damped single-junction model and show features consistent with phase diffusion. A strongly damped regime is plausible but not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: SI S4; Fig. S9(d)
- **Would settle it:** the Monte Carlo comparison shown, with fitted Q and its range, together with I–V hysteresis or retrapping-current data for the reference junction.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none beyond Group C
- Registry changes made in this phase: none
