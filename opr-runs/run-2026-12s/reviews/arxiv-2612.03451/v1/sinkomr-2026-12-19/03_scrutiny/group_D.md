# Group D: Electrical transport and thermoelectric estimates

### D-01: 25-fold drop in resistivity from LCO_0 to LCO_200

**Check.** Fig. 7a and Fig. 7b (read at 303.5 K: 1.05 x 10^5 and 4.2 x 10^3 Ω·cm, ±3 %) and Table S2 (1.05 x 10^5, 4.2 x 10^3) agree, and 1.05 x 10^5 / 4.2 x 10^3 = 25.0. Two cautions. (i) The apparatus limit is quoted as "approximately 10^5 Ω·cm for a 35 nm-thick film" (p. 3); the maximum resistivity scales with film thickness at fixed resistance, so for 30 nm it is about 0.86 x 10^5 Ω·cm, and LCO_0 at 303.5 K (1.05 x 10^5) is at or above it (calculation, assumes the same maximum resistance). The ratio is then a lower bound or uncertain. (ii) The values are labelled 300 K, but the lowest measured temperature is 303-304 K (Fig. 7b; Q-13). Both films are single samples, with no error bar on ρ in Fig. 7a.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8 Fig. 7a, b; paper: p. 3 apparatus limit; paper: SI p. 10 Table S2
- **Would settle it:** a measurement of LCO_0 on a four-point or guarded set-up with a stated range, or on a thicker film.
- **Summary:** the 25-fold ratio is read directly from the plots, with LCO_0 at the stated instrument limit.

### D-02: Linear I-V confirms ohmic contact

**Check.** The in-plane resistance is measured with two pressed electrodes on the film surface; a linear I-V (SI Fig. S6) shows no rectifying barrier. It does not separate contact resistance from film resistance, and the electrode gap, width and thickness used to convert resistance to resistivity are not given. Ref. 20, on which the set-up is based, is an SSRN preprint whose abstract describes sintered bulk pellets of coordination polymers measured between 20 and 80 °C [C-010]. Order of magnitude: the sheet resistance is ρ/t = 4.2 x 10^3 Ω·cm / 3 x 10^-6 cm = 1.4 x 10^9 Ω/sq for LCO_200 and 3.5 x 10^10 for LCO_0 (calculation), so a contact resistance would have to reach about 10^9 Ω to matter, which is unlikely for a pressed metal contact on an oxide (judgement, not measured). The paper gives nothing to check it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3 method; paper: SI p. 7 Fig. S6; C-010
- **Would settle it:** resistance against electrode spacing, or a four-contact measurement on one film.
- **Summary:** linearity shows non-rectifying contacts; contact resistance is not excluded but is probably small against 10^9 Ω/sq.

### D-03: Substrate conduction negligible

**Check.** Substrate sheet resistance for a 0.5 mm crystal at 10^12 Ω·cm is 10^12/0.05 = 2 x 10^13 Ω/sq against 3.5 x 10^10 Ω/sq for LCO_0, a parallel conduction of about 0.2 % (calculation; the substrate thickness is assumed).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** a substrate above 10^12 Ω·cm carries about 0.2 % of the current.

### D-04: Thermally activated semiconducting behaviour

**Check.** All three films show ρ decreasing with T between 303 and 354 K (Fig. 7b). That is semiconducting behaviour over a 50 K window. The paper itself says that VRH, SPH and Arrhenius all describe the data and that the measurements "do not allow the transport mechanism to be uniquely identified" (p. 9). See D-05 for the end points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** ρ falls with temperature for all three films over 50 K.

### D-05: Activation energies

**Claim (verbatim).** "The optimally grown film LCO_200 exhibits the lowest activation energy (Ea = 337 meV), whereas the less conductive samples display larger values (Ea > 400 meV)" (p. 9)

**Internal evidence.** The averages follow from the SI labels: (0.323 + 0.35)/2 = 0.337, (0.41 + 0.44)/2 = 0.425, (0.355 + 0.45)/2 = 0.403 eV. Two checks against Fig. 7b (read: LCO_0 303.5-353.5 K, 6 points; LCO_200 303.4-343.0 K, 5 points; LCO_400 303.8-353.0 K, 6 points; values in 00_extraction.md). (1) Refitting all points gives Arrhenius Ea 0.41 (LCO_0), 0.29 (LCO_200), 0.42 (LCO_400) eV and SPH 0.44, 0.32, 0.45 eV, matching the labels except for the Arrhenius value of LCO_400 (label 0.355 against 0.42 refit). For SPH against Arrhenius the offset should be about kBT = 0.027 eV, as for LCO_0 and LCO_200; LCO_400 shows 0.095 eV (Q-15). (2) In each film the highest-temperature point lies below the trend of the other points: local slopes reach 2.1 eV for LCO_0 (345.6 to 353.5 K), 1.3 eV for LCO_400 and 0.55 eV for LCO_200, against 0.1-0.4 eV between the earlier points. Without that last point the refit gives Ea (Arrhenius, SPH): LCO_0 0.24, 0.27; LCO_200 0.20, 0.23; LCO_400 0.34, 0.37 eV, and R² for LCO_0 rises from 0.78 to 0.97 (the SI quotes 0.72). Then LCO_0 and LCO_200 differ by about 0.04 eV, and only LCO_400 is clearly higher. Reading uncertainty is ±3 % in ρ and ±0.3 K, which changes these Ea by less than 0.02 eV.

**Literature.** none needed.

**Alternatives.** The last points may reflect an artefact (desorption, contact change, drift, a different dwell time at the highest temperature); the cause is not stated.

**Standard practice.** Heating and cooling runs, a stated dwell time, and a fit range fixed in advance (P-10, P-21).

**Strongest reading.** Ea of LCO_400 exceeds that of LCO_200 by about 0.1-0.15 eV however the end points are treated; the ordering of LCO_0 against LCO_200, and the value "> 400 meV" for LCO_0, depend on one end point per film.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8 Fig. 7b; paper: SI pp. 8-9 Figs. S7, S8
- **Would settle it:** ρ(T) on heating and cooling with more points, and the fit with the end points handled by a stated rule.
- **Summary:** the Ea ordering of LCO_0 and LCO_200 depends on one off-trend end point per film; LCO_400 is higher in either case.

### D-06: Order of effective hole concentration

**Check.** Recomputed from Eq. 5 with μ = 0.026 cm² V⁻¹ s⁻¹: hSPH = 1/(ρeμ) = 5.72 x 10^16 (LCO_200), 7.5 x 10^15 (LCO_400), 2.29 x 10^15 cm⁻³ (LCO_0), matching Table S2 (5.72, 7.48, 2.28). The order follows from the order of ρ by construction: with a single fixed μ, hSPH is ρ⁻¹ rescaled. The paper calls it an effective quantity (p. 10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the table values follow from ρ and the assumed μ, and add no independent information.

### D-07: Reduced mobility in LCO_400

**Claim (verbatim).** "this difference cannot be attributed to carrier compensation alone and more likely reflects a reduced effective mobility, consistent with the additional carrier scattering expected from the larger mosaicity of LCO_400" (p. 10)

**Internal evidence.** The "difference" is hSPH(LCO_400) = 7.5 x 10^15 against 5.7 x 10^16 cm⁻³ for LCO_200, a factor 7.6, the same as the ρ ratio, because μ is fixed in the calculation. The sentence argues that a difference in a quantity that was obtained from ρ at fixed μ cannot be a difference in carrier number; that does not follow, since any ρ difference appears as an hSPH difference by construction, and nothing measured (no Hall effect, no thermopower, no mobility) separates carrier number from mobility. The inference to mobility is therefore not supported by the data. The authors' best reply is that, with "nearly identical cOOP" (so comparable compensation), a difference in hSPH must be a difference in mobility; that depends on E-07, which is itself not established, and does not remove the circularity.

**Literature.** The fixed μ comes from ref. 32, whose title refers to La1-xAxCoO3 (A = Ca, Sr), which are doped compounds [C-005, record only]; its applicability to undoped films with ρ = 10^3-10^5 Ω·cm is not shown. Hopping mobility is itself thermally activated with the hopping enthalpy (the paper writes Ea = ΔHm + Eg/2, SI p. 8), so films with different Ea cannot share μ: if the whole difference between 0.337 and 0.425 eV (0.09 eV) were a hopping enthalpy, μ would differ by exp(0.09 eV/kBT) = 32 at 300 K (calculation, upper bound), comparable to the entire ρ ratio of 25.

**Alternatives.** Different carrier compensation (an unresolved oxygen difference between LCO_200 and LCO_400, E-07); different Ea.

**Standard practice.** Hall effect or measured thermopower on the same film (P-28).

**Severity re-rated in Phase 7 (rubric tests).** The sentence is worded "more likely reflects" and "consistent with", and p. 9 says "the present measurements do not allow the transport mechanism to be uniquely identified" and that a bandwidth mechanism "cannot be established conclusively". The measured ρ difference (7.6-fold) and the activation-energy ordering stand whatever the mechanism, and the coherence arm is already narrowed under E-05 and E-07; the correction needed here is a caveat on the mobility attribution, so the finding is Minor (it was Major).

**Strongest reading.** ρ(LCO_400) is 7.6 times ρ(LCO_200); whether the cause is carrier number or mobility is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10 text; paper: SI p. 10 Eq. 5, Table S2; C-005
- **Would settle it:** a measured Seebeck coefficient or Hall coefficient for LCO_200 and LCO_400.
- **Summary:** a fixed-mobility calculation cannot distinguish carrier number from mobility; the paper hedges it ("more likely").

### D-08: "High reliability" of the Seebeck estimate

**Claim (verbatim).** "which means only 3.9 % of error, confirming high reliability of our estimation procedure" (SI p. 10; main text p. 10)

**Internal evidence.** One benchmark: bulk polycrystalline LaCoO3 of ref. 18 (ρ = 8.14 Ω·cm, S = 637 µV/K) gives c = 1.65 x 10^-3 and S = 86.17 µV/K x ln(2/c) = 612 µV/K, 3.9 % low (recomputed; 637 - 612 = 25). The films have c = 1.3 x 10^-7 to 3.3 x 10^-6 (Table S2), four orders of magnitude lower, and S from 1.15 to 1.42 mV/K, beyond the benchmark's range. Because S depends on ln c, a factor-3 error in μ changes S by 86 x ln 3 = 95 µV/K (about 8 % of 1.2 mV/K): the formula is insensitive to μ and so the agreement says little about μ. The prefactor (degeneracy 2) is an assumption: for Co3+/Co4+ with spin-orbital degeneracy the constant changes (P-28; Koshibae et al. [C-015], record only, not opened), by about ±0.1 mV/K for degeneracy ratios of 3 to 6 (calculation, depends on the assumed ratio). Ref. 18 was reached as a record only [C-006].

**Literature.** none opened.

**Alternatives.** The agreement at one point may be coincidental.

**Standard practice.** Measured S on the films, or a benchmark series spanning the range.

**Severity re-rated in Phase 7 (rubric tests).** The paper calls hSPH "an effective quantity" and S an "estimated Seebeck coefficient" (p. 10), and labels Fig. 8 "Information extracted from SPH model"; the review's own calculation shows that a factor 3 in μ moves S by only about 8 %, so the PF values and the 16-fold ratio of D-09 stand as estimates. What must change is the wording "high reliability", a clarification: Minor (it was Major).

**Strongest reading.** The procedure reproduces one bulk thermopower within 4 %; reliability for films with 10^4 times fewer carriers is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI p. 10 Eq. 4, Table S2; C-006
- **Would settle it:** a measured Seebeck coefficient on LCO_0, LCO_200 and LCO_400.
- **Summary:** one bulk benchmark at c = 1.7 x 10^-3 does not validate S at c below 4 x 10^-6.

### D-09: Power factor rises by more than an order of magnitude

**Claim (verbatim).** "it increases by more than one order of magnitude (from ∼2 × 10−5 to ∼3 × 10−4 μW·cm−1·K−2) with increasing oxygen incorporation (lower c/a)" (p. 10)

**Internal evidence.** Recomputed from Table S2: PF = S²/ρ = (1147 µV/K)² / 4.2 x 10^3 Ω·cm = 3.13 x 10^-10 W/(cm K²) = 3.1 x 10^-4 µW/(cm K²), and 1.9 x 10^-5 for LCO_0 (1424 µV/K, 1.05 x 10^5): ratio 16. The numbers are right. But S is not measured: it is calculated from ρ with a fixed μ and a Heikes formula, so PF is a function of ρ alone and carries no information beyond Fig. 7. The paper says so itself: the sentence before the claim reads "Based on the measured resistivity and the estimated Seebeck coefficient, the thermoelectric power factor PF = S2/ρxx was calculated", Fig. 8's caption reads "Information extracted from SPH model", and the SI section is headed "Estimation of Carrier Information and Thermoelectric Properties Based on SPH Model". Only the title ("Thermoelectric Properties") and the section heading ("Carrier density and thermopower") use the unqualified term, and neither the abstract nor the Conclusions mention the power factor. The author contributions credit "Seebeck measurements" (p. 10) and none are shown (Q-4). "With increasing oxygen incorporation" is not monotonic: PF of LCO_400 is 5.5 x 10^-5, below LCO_200.

**Literature.** none opened beyond D-08.

**Alternatives.** The measured S may differ from the estimate by 0.1 mV/K or more (D-08), changing PF by 15-20 %.

**Standard practice.** A measured Seebeck coefficient with ρ on the same film.

**Re-judged in Phase 7 (defence pass).** The review had treated the calculated nature of PF as a gap (Partially Supported, Major). The authors' reply is that the text, caption and SI state that S and PF are estimated from ρ; that reply is correct (p. 10; p. 9 Fig. 8 caption; SI p. 10), and a limitation the paper states in its text or a caption is at most Minor unless its conclusions ignore it, which they do not (the abstract and Conclusions do not use PF). The claim as written, a calculated PF rising from about 2 x 10^-5 to 3 x 10^-4 µW·cm⁻¹·K⁻² between LCO_0 and LCO_200, is reproduced arithmetically (ratio 16). The non-monotonic value for LCO_400, the one-point benchmark (D-08), the unqualified word "Thermoelectric" in the title and the unshown Seebeck measurements credited in the author contributions are caveats of Minor weight and are listed as such in the synthesis.

**Strongest reading.** If ρ is as measured and S follows the model, the estimated PF of LCO_200 is about 16 times that of LCO_0. This is a calculated, not a measured, power factor, and the paper says so.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 10 text; paper: SI p. 10 Table S2; paper: p. 9 Fig. 8 caption
- **Would settle it:** measured Seebeck coefficient and ρ on the same films.
- **Summary:** the calculated PF rises 16-fold from LCO_0 to LCO_200; the paper states that it is an estimate from ρ.

### D-10: Comparison with Sr-doped films

**Check.** Ref. 36's abstract (opened) describes lightly doped La1-xSrxCoO3 films grown by pulsed laser deposition on MgO(100) with a 9 % mismatch, "incoherent growth", a thermal tensile strain of about 1 %, a Seebeck coefficient lower than bulk and a suppressed power factor [C-007]. The abstract gives neither "8 at.%" nor "1 µW·cm⁻¹·K⁻²", and describes the films as highly oriented but incoherent, whereas the paper writes "epitaxial". The value was not checked in the full text. The ratio 1/3.13 x 10^-4 = 3.2 x 10^3 is "about three orders of magnitude" in the paper's loose usage (3.5 orders).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 10 text; C-007
- **Would settle it:** the table of ρ, S and PF in ref. 36 for the 8 at.% film.
- **Summary:** the PF of the comparison film is not in the abstract that was reached.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-07
- Registry changes made in this phase: none
