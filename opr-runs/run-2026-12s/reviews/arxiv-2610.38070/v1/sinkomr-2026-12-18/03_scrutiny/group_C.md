# Group C: Electrical and superconducting properties

### C-01: Room-temperature resistivity

**Claim (verbatim).** "ρ300 = 21.60 … µΩcm, calculated from the sheet resistance measured by the standard vdP method and the thickness characterized by XRR" (Results, p. 8; Fig. 3a; Abstract (uncertainty judged in C-02))

**Internal evidence.** Fig. 3a reads ρ(300 K) ≈ 21.6 µΩcm (± 0.3 from the axis). Implied sheet resistance Rs = 21.60 × 10^-8 Ω m / 22.47 × 10^-9 m = 9.61 Ω per square. The thickness used is the total including oxide (p. 6); using the metallic layer of 19.77 nm instead gives 19.0 µΩcm (−12%), so the stated ρ is the larger. Sample B is 24.32 µΩcm (+12.6%). Resistivity of a 22 nm film above bulk (15.2 µΩcm, Ref. 38, not opened) is expected from surface and grain-boundary scattering, as the paper says.

**Literature.** Pinto et al. (C-001) give 20.7-42.3 µΩcm for films of 19.5-35 nm, so the value is ordinary.

**Alternatives.** Contact geometry error of the vdP measurement (wire bonds placed near the perimeter, finite size).

**Standard practice.** vdP with reciprocal configurations is standard; the contact size and geometry correction are not given (P-26).

**Strongest reading.** ρ300 ≈ 21.6 µΩcm with the total thickness; about 19 µΩcm if only the metallic layer conducts, plus an unquantified contact-geometry uncertainty.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 8; C-001
- **Summary:** Reproduces from Fig. 3a and the stated thickness; ordinary value for the thickness.

### C-02: Resistivity uncertainty carries thickness only

**Check.** The paper itself states that ± 0.05 µΩcm (0.23%) neglects the sheet-resistance uncertainty. Sample A and B differ by 12.6% (24.32 versus 21.60 µΩcm), 50 times the quoted uncertainty, which shows the quoted number is not a measure of repeatability. The claim as stated is true (the uncertainty is what the text says); the quoted ± would mislead if read as the total.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Summary:** Quoted ± covers thickness only, by the paper's own statement.

### C-03: RRR = 5.71

**Claim (verbatim).** "RRR, defined as ρ300 /ρn , is 5.71." (Results, p. 9; Fig. 3a; Fig. 4c; Abstract)

**Internal evidence.** ρn is the resistivity at 10 K, read from Fig. 3a as ≈ 3.8 ± 0.1 µΩcm; 21.60/3.8 = 5.68 (range 5.5-5.8 with the reading uncertainty); with the paper's numbers ρ10 = 21.60/5.71 = 3.78 µΩcm. R(T) is scaled to the 300 K value (p. 8), so RRR is the ratio of two resistances of one four-probe measurement and does not depend on the thickness or the vdP geometry. Sample B: 5.44. No uncertainty is given.

**Literature.** Pinto et al. define RRR the same way, ρ300/ρ10 (C-001). Morohashi et al. (C-002, abstract) give "the ratio of residual resistivity of more than 3" for thicker films.

**Alternatives.** A choice of ρn temperature (10 K) matters little because ρ is flat above Tc (Fig. 3a).

**Standard practice.** An RRR is normally accompanied by its definition (given) and an uncertainty (missing; Minor).

**Strongest reading.** RRR of sample A is 5.7 ± about 0.2; sample B 5.4.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; p. 9
- **Summary:** Reproduced from Fig. 3a within reading error; independent of thickness.

### C-04: Tc = 9.24 K by the midpoint criterion

**Claim (verbatim).** "The transition temperature was defined by the midpoint criterion, ρ(Tc ) = 0.5ρn , yielding Tc = 9.24 K." (Results, p. 9; Fig. 3a inset; Abstract)

**Internal evidence.** Read from the inset enlarged four-fold from the 300 dpi page (± 0.004 K): points at ≈ 9.219 K (0), 9.231 K (≈ 0.3 µΩcm), 9.247 K (≈ 2.0), 9.256 K (≈ 3.2) and 9.268 K (≈ 3.65 µΩcm), with ρn ≈ 3.78. Linear interpolation to half of ρn (1.89) gives ≈ 9.246 K, which agrees with 9.24 K within the reading error of ± 0.006 K. The cooling rate at the transition was 0.5 K/min with points every 0.01 K (p. 5); thermometer calibration, sample-thermometer thermal lag and field-free condition are not described. A resistive midpoint is a standard definition. Sample B is 9.05 K.

**Literature.** Pinto et al. use a midpoint between 10% and 90% (C-001): the same convention.

**Alternatives.** Thermal lag in a sweep would shift the apparent Tc to lower temperatures on cooling (so the true value would be higher).

**Standard practice.** Tc by resistive midpoint with the sweep rate stated is standard.

**Strongest reading.** The resistive midpoint Tc of sample A is 9.24 K; the absolute accuracy is probably a few tens of mK (assumption: no calibration data).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset; p. 9
- **Summary:** Reproduces from the enlarged inset (9.246 K ± 0.006 K); absolute thermometry accuracy not documented.

### C-05: 10 mK below bulk

**Claim (verbatim).** "only 10 mK below the bulk value" (Abstract)

**Internal evidence.** The difference is the 9.24 K midpoint less the 9.25 K bulk value of a textbook (Ref. 1, not reached). Bulk values quoted in the literature spread by several tens of mK depending on purity and definition; Pinto et al. take 9.22 K as the bulk Tc (C-001). A 10 mK difference equals the point spacing at the transition (0.01 K, p. 5), and the thermometer calibration is not stated, so the "10 mK" has an uncertainty of at least that size.

**Literature.** Ref. 1 not reached (C-008); Pinto's 9.22 K (C-001) would make the TLE film 20 mK above that bulk value.

**Alternatives.** Different bulk reference and Tc criterion change the difference by tens of mK.

**Standard practice.** Differences at the 10 mK level need a stated thermometer calibration and a stated bulk reference.

**Strongest reading.** Tc of sample A is within a few tens of mK of the bulk value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; p. 9; C-001
- **Would settle it:** Thermometer calibration against a Nb reference sample measured in the same run.
- **Summary:** Near-bulk is shown; the 10 mK figure is finer than the documented thermometry or the choice of bulk reference.

### C-06: Transition width 29 mK

**Claim (verbatim).** "The transition width was quantified as ∆Tc = T90 − T10 = 29 mK" (Results, p. 9; Fig. 3a inset; Abstract)

**Internal evidence.** In the enlarged inset (Fig. 3a) only two plotted points (9.247 K and 9.256 K) lie between 10% and 90% of ρn, with neighbours at 9.231 K (8%) and 9.268 K (96%), so the spacing near the transition is 9-16 mK. Linear interpolation gives T10 ≈ 9.232 K and T90 ≈ 9.261 K, i.e. ΔTc ≈ 29 mK (recomputed; agrees), but with only two interior points a ± 10 mK uncertainty is realistic. The sweep rate of 0.5 K/min is 8 mK/s, so a thermal lag of a few seconds (assumption: not stated) between thermometer and film would alone shift or broaden the transition by about 10-30 mK. Sample B: 41 mK.

**Literature.** Pinto et al. report 28-44 mK at 22.5 nm (C-001); the value is ordinary for these films.

**Alternatives.** Sweep lag; current heating (100 µA).

**Standard practice.** A width this small is normally tested with a slower sweep or both sweep directions.

**Strongest reading.** The 10-90% width of sample A is about 30 mK, with a resolution of about ± 10 mK.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset; p. 9
- **Summary:** Reproduces from the inset by interpolation between two interior points; no uncertainty stated.

### C-07: Narrow transition means uniform Tc

**Claim (verbatim).** "The narrow transition widths further suggest that the near-bulk Tc values are accompanied by spatially uniform superconducting properties" (Results, p. 11)

**Internal evidence.** A resistive transition is set by the best percolating path: a narrow ΔTc says the connected superconducting network has a narrow range of Tc, not that every region has one. No inductive or magnetic measurement is shown, and the 29 mK width is near the resolution (C-06).

**Literature.** Pinto et al. and Tinkham are cited for the association (Ref. 2 not reached); the inference is conventional.

**Alternatives.** Percolation through a high-Tc path; sweep lag.

**Standard practice.** Tc uniformity is usually checked with an inductive (mutual-inductance or SQUID) transition as well.

**Strongest reading.** The narrow resistive transition is consistent with a narrow distribution of Tc along the current path.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a inset; p. 11
- **Would settle it:** An inductive transition on the same film.
- **Summary:** Fair for the current path; "spatially uniform" needs a non-percolative probe.

### C-08: Low normal-state disorder

**Claim (verbatim).** "the combination of high RRR and the room-temperature resistivity comparable to that of reported Nb films deposited conventionally suggests a low degree of normal-state disorder in the TLE-grown Nb films." (Results, pp. 11-12)

**Internal evidence.** Computed: residual resistivity ρ10 = 21.60/5.71 = 3.78 µΩcm. With ρl = 3.75 × 10^-6 µΩ cm² (taken from Pinto et al., C-001), the mean free path is l ≈ 3.75 × 10^-6/3.78 cm ≈ 9.9 nm, about half the 19.8 nm Nb thickness, and well below the BCS coherence length of 38 nm (C-001), so the film is still in the dirty limit. For comparison Pinto's 22.5 nm films give ρ10 ≈ 28.4/3.19 = 8.9 µΩcm (sapphire) and 30.1/2.68 = 11.2 µΩcm (SiO2): l ≈ 4.2 nm and 3.3 nm. So disorder is lower than in those sputtered films, by a factor 2.4-3, but the film is far from clean.

**Literature.** C-001 supplies the ρl product and the comparison values.

**Alternatives.** Surface and interface scattering at 20 nm sets a floor on ρ10 for any film.

**Standard practice.** Disorder is usually described by ρ0 or l with a thickness-matched reference.

**Strongest reading.** The residual resistivity is 2.4-3 times lower than in the compared 22.5 nm sputtered films; a low degree of disorder in the sense of a clean-limit film is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, Fig. 4; C-001
- **Would settle it:** Report ρ0 and l alongside RRR.
- **Summary:** Disorder is lower than in the comparators but l ≈ 10 nm leaves the film in the dirty limit.

### C-09: Sample B transport values

**Check.** The values agree with the second red squares in Figs. 3b and 4 (Tc ≈ 9.05 K, ΔTc ≈ 40 mK, RRR ≈ 5.4, ρ ≈ 24; read ± 0.1 K, ± 5 mK, ± 0.15, ± 1). The R(T) data for B are not shown, and the date of this measurement relative to deposition is not given (B's Tc later fell to 8.78 K, p. 13).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the plotted points; B's raw curve is not shown.

### C-10: Reproducible properties

**Claim (verbatim).** "Two films deposited under nominally identical conditions exhibited reproducible properties" (Introduction, p. 3; Results p. 5, 9; Conclusion p. 15)

**Internal evidence.** A versus B: Tc 9.24 versus 9.05 K (difference 0.19 K, 6.5 times A's ΔTc of 29 mK); ρ300 21.60 versus 24.32 (12.6%); RRR 5.71 versus 5.44 (5%); ΔTc 29 versus 41 mK; Rq 0.23 versus 0.28 nm; thickness 22.47 versus 22.84 nm; (222) domain size 8.70 versus 5.37 nm; µ0Hc2(0) 1.94 versus 1.63 T (−16%, but B was measured two months later after Tc fell to 8.78 K). Both films have Tc ≥ 9.05 K and RRR ≥ 5.4, above the compared data (C-001). Two films give no estimate of a run-to-run spread, and the film shown in the abstract is the better one (p. 3: "the film with the highest" Tc).

**Literature.** None needed.

**Alternatives.** Natural variation in two runs of one system with an uncontrolled, drifting mirror reflectivity (p. 4).

**Standard practice.** Run-to-run reproducibility needs three or more runs or an explicit statement of two.

**Strongest reading.** Two films from separate runs both have near-bulk Tc (9.05-9.24 K) and RRR of 5.4-5.7; their Tc and ρ300 differ by more than the quoted uncertainties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9, p. 13; Figs. 3b, 4
- **Would settle it:** Three or more runs with the spread reported.
- **Summary:** Both films are good; two films differing by 0.19 K in Tc cannot quantify reproducibility.

### C-11: µ0Hc2(0) from the fit

**Claim (verbatim).** "yielding µ0 Hc2 (0) = 1.938 ± 0.004 T" (Results, p. 12; Fig. 5a; Eq. (2))

**Internal evidence.** The data span 2.3 K (≈ 1.70 T) to ≈ 9.2 K, so µ0Hc2(0) is extrapolated from T/Tc ≥ 0.25. Evaluating Eq. (2) at 2.3 K with the fitted values gives 1.938 × (1 − 0.062)/(1 + 0.062) = 1.71 T, matching the lowest point. The ± 0.004 T (0.2%) is the covariance of a one-parameter shape fit, so it excludes the model choice: another form (for example the WHH dirty-limit curve) would give a different extrapolation, plausibly by several percent (not computed). Tc enters Eq. (2); whether it was fixed or fitted is not said. The 50% criterion is used at every field though transitions broaden (p. 12).

**Literature.** The same functional form is used by Pinto et al. (C-001), so the comparison in Fig. 5b is consistent.

**Alternatives.** Different criterion (10%, 90%) shifts Hc2 by the transition width in field.

**Standard practice.** Extrapolation models are reported with the model uncertainty (P-27).

**Strongest reading.** µ0Hc2(0) ≈ 1.9 T for sample A under the stated model and criterion, with a model-dependent uncertainty of probably several percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; p. 12
- **Would settle it:** Fit with an alternative model and a different resistance criterion.
- **Summary:** The value is right for the stated model; the ± 0.2% is fit-only.

### C-12: Coherence length 13.0 nm

**Check.** Recomputed: ξ = sqrt[Φ0/(2π µ0Hc2)] = sqrt[2.0678 × 10^-15 / (2π × 1.938)] m = 13.03 nm; sample B: sqrt[2.0678 × 10^-15 / (2π × 1.627)] = 14.22 nm. Both reproduce. Quoting 5 significant figures carries the fit-only uncertainty of C-11 (0.1% on ξ), which understates the model dependence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Calculation reproduces; precision follows the fit-only uncertainty of the input.

### C-13: Coherence lengths in published range

**Check.** Fig. 5b: this work 13.0 and 14.2 nm; Ref. 37 7.8-11.5 nm (the table in C-001 confirms 7.77, 11.3 and 11.5 nm); Ref. 39 ≈ 14 nm; Ref. 33 ≈ 9.5-10 nm. The authors call the comparison qualitative because of different criteria. Fair: the values sit at the top of the range, near Ref. 39's. Refs. 33 and 39 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Within, and at the upper edge of, the plotted range; criteria differ as the authors say.

### C-14: Aging of sample B by oxidation

**Claim (verbatim).** "A possible explanation for this reduction is gradual surface oxidation during storage, which likely reduced the effective film thickness." (Results, p. 13)

**Internal evidence.** Tc fell from 9.05 to 8.78 K (−0.27 K) in two months in a glovebox (p. 13). No repeat XRR, resistivity or RRR is shown to test a thinner metallic layer. Using the McMillan proximity expression that Pinto et al. apply (their Eq. 1, C-001; Tc0 = 9.22 K, TD = 277 K, effective normal-layer thickness α), Tc = 9.05 K at 20 nm corresponds to α ≈ 0.11 nm and 8.78 K to α ≈ 0.28 nm (computed; assumes the model applies). The drop is thus equivalent to a sub-nanometre increase of the proximity layer, whereas thinning the metal at α ≈ 0.11 nm would need to reach about 8 nm to give 8.78 K (a loss of about 12 nm). "Reduced the effective film thickness" is therefore a poor description, though a thin added suboxide is not excluded.

**Literature.** C-001 supplies the proximity expression.

**Alternatives.** Hydrogen or oxygen uptake, contact degradation, or a different measurement route or thermometry on the later run.

**Standard practice.** An aging claim needs a repeat characterisation of the same film.

**Strongest reading.** Sample B's Tc fell by 0.27 K during storage; the cause is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13, no repeat characterisation
- **Would settle it:** Repeat XRR and R(T) on the aged film; track sample A over time.
- **Summary:** A hedged guess that the data do not test; it also bears on stability of A.

## Group C summary

- Verdicts: 7 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-04, C-06, C-09, C-10
- Registry changes made in this phase: none
