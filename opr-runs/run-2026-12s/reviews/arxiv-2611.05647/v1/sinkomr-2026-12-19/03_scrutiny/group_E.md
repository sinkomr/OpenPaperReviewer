# Group E: Temperature dependence

### E-01: k decreases with temperature in both films

**Claim (verbatim).** "For both films, the thermal conductivity decreases with increasing temperature" (p. 4; Abstract; Fig. 4)

**Internal evidence.** Fig. 4 (read): 159 nm 1.81 → 1.68 W/m·K from 293 to 400 K (−7%); 689 nm 2.24 → 1.70 (−24%). The medians fall monotonically in both films. The error bars are 10–20% per point (read), so single points overlap; the fitted exponents n = 0.23 (0.17–0.29) and 0.93 (0.61–1.26) are positive in both. The 293 K values agree with Fig. 3 (1.81 and 2.24 against 1.82 and 2.26).

**Literature.** A decrease with temperature is the usual behaviour of crystalline semiconductors; [C-006] predicts a weaker dependence (about T^−0.5 to T^−0.7) for bulk κ-Ga2O3.

**Alternatives.** Temperature dependence of the fixed inputs (C, k_sapphire, k_Au-Cr, r_spot) if not updated with temperature. A rough estimate: if k_sapphire dropped from 38 to about 26 W/m·K at 400 K (a 1/T-like law, my assumption) but was held at 38, the fitted film k would be biased low by about 30% at the frequencies where S_sapphire ≈ S_k. The small decrease of the 159 nm film (−7%), which has the larger S_sapphire (Fig. 2b), suggests the authors did update it; the paper does not say so (Q-5).

**Standard practice.** T-dependent FDTR requires T-dependent substrate and heat-capacity values (P-24).

**Strongest reading.** Both films show a monotonic decrease of the median k from 293 to 400 K, about 7% for 159 nm and about 24% for 689 nm.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4
- **Summary:** Both films' medians fall with temperature; the handling of temperature-dependent inputs is not stated.

### E-02: The decrease is due to enhanced phonon-phonon scattering

**Claim (verbatim).** "For both films, the thermal conductivity decreases with increasing temperature due to enhanced phonon-phonon scattering." (p. 4; Abstract)

**Check.** The attribution is the standard one and is consistent with the data. It is asserted, not computed: the authors have the force constants and a k(L) code (D-01) and could have calculated k(T, L). In the 159 nm film n = 0.23, much weaker than Umklapp's ~T^−1; at k ≈ 1.8 W/m·K the film is near the glass-like limit, where a weak T-dependence is expected from a different cause (temperature-independent scattering of a large share of modes).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4
- **Would settle it:** the calculated k(T) for 159 and 689 nm, to compare with the measured n.
- **Summary:** Standard and plausible, but no calculation of k(T) is shown.

### E-03: Power-law exponents n = 0.23 and 0.93

**Claim (verbatim).** "yielding n = 0.23 (95% CI: 0.17-0.29) for the 159 nm film and n = 0.93 (95% CI: 0.61-1.26) for the 689 nm film." (p. 4)

**Internal evidence.** From the read medians: ln(1.68/1.81)/ln(400/293) = −0.24 and ln(1.70/2.24)/ln(400/293) = −0.89 (a regression through all six points gives 0.26 and 0.90); these reproduce 0.23 and 0.93 within reading error, so n comes from the medians. The CI method is not stated (SI Fig. S11). For six temperatures (ln T spread: Σ(x − x̄)² = 0.065) and independent per-point 1σ errors of 6% (159 nm; half-width 10%/1.645) and about 10% (689 nm), the 95% interval of n would be ±0.5 and ±0.8, against reported ±0.06 and ±0.32 (8× and 2.4× narrower; 4× and 1.4× if the 1σ errors are 3.4% and 6%). The reported CIs are plausible only if the error in k is mostly common to all temperatures (r_spot, C, thickness), which would then cancel in the exponent; if so the paper should say so.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4 (values read)
- **Would settle it:** a statement of how the CI on n was obtained (posterior samples with correlated terms, or regression on medians).
- **Summary:** The n values follow from the medians; the CIs are much narrower than independent errors would give and their origin is not stated.

### E-04: Weaker T dependence of the 159 nm film due to boundary scattering

**Claim (verbatim).** "A weaker temperature dependence is observed in a 159 nm film where phonon-boundary scattering becomes more prominent." (Abstract; p. 4)

**Internal evidence.** The medians show −7% (159 nm) against −24% (689 nm) over 293–400 K. With the CIs of E-03 taken as stated, the difference n(689) − n(159) = 0.70 ± 0.33 (95%) is significant; with independent errors it is 0.70 ± 0.9, which is not. The mechanism does not fit quantitatively. If boundary scattering is temperature-independent, 1/τ = aT + b, then k ∝ 1/(aT + b) and n = (aT)/(aT + b) = k/k_∞. The exponent ratio n(159)/n(689) then equals k(159)/k(689) = 0.81 (0.67–0.98, C-02), predicting n(159) ≈ 0.62–0.91 from n(689) = 0.93 (and ≥ 0.41 even for the lowest n(689) = 0.61 of its CI). The measured ratio is 0.25 (0.13–0.48 from the CI limits), outside that range. Also, with a temperature-independent boundary term, k(159)/k(689) at 400 K would lie between 0.81 and 0.85, while the medians are equal at 400 K (1.68 vs 1.70, intervals ±15–20%, so this alone does not exclude the model). This is a gray-model estimate (it fails by a factor 3–4 in n), but a mode-resolved version (each mode's rate a_iT + b_i with b_i temperature-independent) gave n(159) ≥ 0.73 for n(689) = 0.93 and k(159) = 1.83 in a random search over 6×10^4 mode sets (a rough analytic bound is about 0.6; Phase 7 calculation, not a proof; it assumes the same T-dependent prefactor in both films).

**Literature.** [C-008] (abstract): γ films show a slight increase of k with temperature (293–400 K). The paper cites ref 17 for the same trend in β; [C-018] (abstract) attributes the thin-film reduction partly to enhanced boundary scattering but does not report the temperature dependence, so that point could not be checked.

**Alternatives.** Large statistical scatter; temperature-dependent interface (G12, G23) or substrate terms not updated (E-01); an extrinsic temperature-independent term that varies from film to film.

**Standard practice.** The mechanism would be tested by the calculated k(T, L) for both thicknesses (P-29) and an independent third thickness at temperature.

**Authors' reply, and the answer.** The strongest reply from the paper: p. 4 says boundary scattering is largely temperature-independent and so suppresses the temperature dependence, as also seen in β [17]; and the stated 95% CIs of n (0.17–0.29 and 0.61–1.26) do not overlap. Answer: the direction of the explanation is standard and the CIs, if taken as stated, make the difference significant (above); but the CI method is not given (E-03), ref 17's abstract does not show the β trend, and neither the gray nor the mode-resolved model reaches n = 0.23 from the measured k ratio. The observation stands and the mechanism is not quantitatively shown; Major follows the headline rule.

**Strongest reading.** The 159 nm film's median decreases less with temperature than the 689 nm film's; the difference is significant only under the CIs as stated, and boundary scattering alone does not quantitatively explain it.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Figs. 3, 4, p. 4 (values read); C-008; C-018
- **Would settle it:** the calculated k(T) for both thicknesses with the paper's model, and the n estimates with their correlated errors from the BPE posteriors.
- **Summary:** The difference in median decrease is shown; its significance rests on unstated CIs and the boundary-scattering explanation fails a simple quantitative check.

### E-05: k is further reduced at 200 °C

**Claim (verbatim).** "The junction temperature of Ga2 O3 -based devices can reach up to 200 ◦ C, where the thermal conductivity of κ-Ga2 O3 is further reduced, highlighting a challenge for effective thermal management." (p. 4)

**Check.** The data end at 400 K (127 °C). The power laws extrapolated to 473 K give 1.45 W/m·K (689 nm, from 2.26 × (473/293)^−0.93) and 1.64 W/m·K (159 nm); the extrapolation beyond the data is not stated as such. Reference 42 [C-016] (abstract opened in Phase 7) states a goal of keeping the device operating temperature below 200 °C at 10 W/mm and a junction rise of about 1500 °C without management; it does not state that junctions "can reach up to 200 °C", so the sentence is not confirmed by it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 4; C-016
- **Would settle it:** a measurement to 473 K or a statement that this is an extrapolation.
- **Summary:** A plausible extrapolation 73 K beyond the data, presented as fact.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-03, E-04), E-03 (E-04)
- Registry changes made in this phase: none
