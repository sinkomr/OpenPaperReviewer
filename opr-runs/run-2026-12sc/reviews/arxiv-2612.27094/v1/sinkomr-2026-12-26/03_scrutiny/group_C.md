# Group C: Model and heating

### C-01: Transport model as written

**Claim (verbatim).** "To calculate the current between the system and the metallic leads, we use the BTK model" (p.6)

**Internal evidence.** Eqs. (10) and (11) print sqrt(T_c/(T-1)), dimensionally inconsistent; the BCS interpolation is sqrt(T_c/T - 1). A(E), B(E) in Eqs. (4)-(6) are not referred to the island potential V_s, which as written would pin the gap features to V = ±Δ regardless of the other bias, unlike Fig. S7b. Eq. (9) gives power proportional to V² - V_s² above the gap, while Eq. (3) uses (V - V_s)². No value of R_B, R_N, V0, Z, Δ0, δV or any α is given (except ratios).

**Literature.** BTK [34] is the cited basis; not reopened here.

**Alternatives.** The printed forms may differ from the code; the deposit could not be opened.

**Standard practice.** A model paper lists parameters (P-2). Items: P-2, P-4.

**Strongest reading.** A three-terminal BTK model with a common resistance and phenomenological heating was solved self-consistently.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp.6-7
- **Would settle it:** Corrected equations and a parameter table.
- **Summary:** A standard construction, but printed with errors and without parameter values.

### C-02: Model captures features comprehensively

**Claim (verbatim).** "we capture with a comprehensive transport model." (Conclusion)

**Internal evidence.** Sloped gap lines, ellipses, the anti-symmetric ridge and the signs of the elliptical features appear in the simulation (Figs. 2, S5): a real success. All simulated axes and conductances are in arbitrary units, no parameters are listed, and the paper states that the negative conductance is not reproduced (p.5). Peak shapes differ strongly (Fig. 2i,j), and the model takes equal gaps at the two ends although the guides in Fig. 4 differ.

**Literature.** Not needed.

**Alternatives.** With several free parameters and no quantitative comparison, other circuit or heating models might do as well.

**Standard practice.** A quantitative overlay in physical units is usual (P-2). Items: P-2, P-14.

**Strongest reading.** A simple circuit-plus-heating model reproduces the main qualitative structure of the maps. That is what the paper claims: it calls the agreement qualitative (pp.3-4), names remaining deviations (p.4) and says the negative regions are not captured (p.5). Missing parameter values are a reproducibility gap, judged under C-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; paper: Fig. S5; paper: p.5
- **Summary:** The main map features are reproduced qualitatively, as the paper says; it states that the negative conductance is outside the model.

### C-03: Electronic and thermal disentangled

**Claim (verbatim).** "By combining experiment with a self-consistent three-terminal transport model, we disentangle electronic and thermal contributions" (Abstract)

**Internal evidence.** Fig. S7 (heating off) and Fig. S6 (cross-heating varied) show which features each ingredient produces. That assigns the sloped lines to voltage division and the ellipses to heating. No contribution is given as a number, no dissipated power or temperature is extracted in physical units, and the parameters are not stated, so the decomposition cannot be checked or applied to the data.

**Literature.** Not needed.

**Alternatives.** Current-limited switching of a superconducting element could also give closed contours; not modelled.

**Standard practice.** A separation normally states the fitted parameters and residuals (P-2). Items: P-2, P-13.

**Strongest reading.** Voltage division (Fig. S7, heating off) and bias-induced gap suppression (Figs. 3a, S6) account qualitatively for the main map structures. The abstract's sentence does not claim a numerical decomposition.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7; paper: Fig. 2
- **Summary:** Switching heating and cross-terms off in the model shows which features are electrical and which thermal; the separation is qualitative.

### C-04: Ellipses are Joule heating

**Claim (verbatim).** "We now turn to the elliptical features (marked by 2 in Figs. 1d,e), which we associate with Joule heating at the electrodes." (p.4)

**Internal evidence.** The closed contours shrink and vanish with bath temperature (Fig. 3b), which fits a bias-driven pair-breaking transition. They survive to about 1.05 K. The induced-gap dip is nearly gone at 0.61 K (Fig. S3b) and the negative bands by about 0.45 K (Fig. S4c). The text says heating suppresses the local gap, described on p.3 and in Fig. 2 as the induced gap Δ* ≈ 100 µeV, for which the paper's relation T_c = Δ/1.764 k_B gives about 0.66 K. The ellipses instead appear to track a superconductor with T_c near 1.1 K, such as the Al or Al/Pt film.

**Literature.** Ibabe et al. assign such dips to Joule heating driving the superconducting leads normal (C-005). That supports heating, with the lead as the thing that turns normal.

**Alternatives.** A critical-current transition of the Al or of the parasitic junction at fixed current; no current-resolved analysis is shown.

**Standard practice.** Identification normally compares dip T_c with a measured film or gap T_c (P-13). Items: P-9, P-13.

**Strongest reading.** The elliptical dips are bias-driven suppression of superconductivity, consistent with heating. The quoted sentence claims that association and no more; the next sentence's "local gap" is split off as C-11.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. S3b; paper: Fig. S4; C-005
- **Summary:** Closed contours that shrink with bath temperature support a heating origin; which superconductor turns normal is judged under C-11.

### C-05: Role of cross-heating

**Claim (verbatim).** "identify the role of cross-heating" (Abstract)

**Internal evidence.** Fig. S6 shows that without cross-terms the contours open into lines, so some coupling of one side's dissipation to the other's temperature is needed within this model. The ratio α_LR/α_RL ≈ 2.5 is chosen by agreement in shape and tilt, with no fit, residual or range, and no α_νν value. Fig. S6 sets α_LL = α_RR but α_LR ≠ α_RL; in a linear reciprocal thermal network (in the variable T^γ) the cross-coefficients are equal, so this needs an explanation (for example unequal junctions or local sinks).

**Literature.** Not needed.

**Alternatives.** Both junctions share one island potential and one superconducting strip; electrical coupling and a shared lead temperature could be traded against α.

**Standard practice.** A fitted value with uncertainty is usual (P-19). Items: P-17, P-19.

**Strongest reading.** Within the model, cross-coupling of heating is required to close the contours (Eq. (3), Figs. 3a, S6), which is the role the abstract says was identified by combining experiment with the model. The ratio 2.5 and its asymmetry are a separate, uncertain detail.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; paper: Fig. S6
- **Summary:** Within the model, which the abstract names, cross-terms are what close the contours; the fitted ratio is judged by eye.

### C-06: Exponent γ

**Claim (verbatim).** "Matching experiment and simulation yields γ = 3.75." (p.5)

**Internal evidence.** An effective exponent 5.4 is fitted to experiment and to a simulation with γ = 3.75 (Sec. III). Applying the same fit to both is a sensible way to handle the unknown powers. No range of γ, sensitivity to α, V0 or R_N, or fit quality is shown, so uniqueness is not established.

**Literature.** Ibabe et al. obtain γ = 3.4 with power computed from measured current-voltage data (C-005).

**Alternatives.** Other γ with other circuit parameters may give the same effective exponent.

**Standard practice.** Uncertainty and sensitivity analysis (P-19, P-24). Items: P-19, P-24.

**Strongest reading.** γ = 3.75 is one value that reproduces the effective exponent in this model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; paper: Sec. III
- **Would settle it:** Scan γ and the other parameters and show the range that reproduces the dip curve.
- **Summary:** γ follows from matching a model with unstated parameters and carries no uncertainty.

### C-07: Heat-transport mechanism

**Claim (verbatim).** "the extracted exponent suggests a mixed heat transport mechanism with a contribution from quasiparticle diffusion, consistent with similar observations reported in Ref. [29]." (p.5)

**Internal evidence.** The inference is worded as a suggestion and rests entirely on C-06.

**Literature.** Ibabe et al. report γ ≈ 3.4, a theoretical 3.6, and quasiparticle diffusion as the dominant channel, neglecting electron-phonon cooling (C-005).

**Alternatives.** A γ between 2 and 5 can also arise from the model's voltage-to-power mapping.

**Standard practice.** An exponent with error bar (P-19). Items: P-24.

**Strongest reading.** The value is compatible with that reported for quasiparticle-diffusion cooling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.5; C-005
- **Would settle it:** An uncertainty on γ.
- **Summary:** Suggestive only: γ has no uncertainty; the cited work concludes quasiparticle diffusion dominates.

### C-08: Ellipse geometry

**Check.** With one cross-term zero, Eq. (3) fixes |V_ν - V_s|, a pair of parallel lines in the bias plane, as Fig. 3a shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3)
- **Summary:** Follows from Eq. (3).

### C-09: Field dependence

**Claim (verbatim).** "Suppression of the superconducting gap with increasing Bin reproduces the corresponding evolution of the measured conductance." (Supplement Sec. II)

**Internal evidence.** Experiment and simulation both show domes that close with field (Fig. S8). The simulated field axis is arbitrary. Eq. (14) sets B_c by the Chandrasekhar-Clogston limit, which for a gap of 100-180 µeV is above 1 T, while the measured features close near 0.3 T, pointing to orbital pair breaking.

**Literature.** Not needed.

**Alternatives.** Any monotonic gap suppression would give a similar dome.

**Standard practice.** A comparison in tesla with a measured critical field (P-5). Items: P-5, P-15.

**Strongest reading.** A shrinking gap reproduces the qualitative field evolution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S8; paper: Eq. (14)
- **Would settle it:** Simulation in mT with a measured B_c.
- **Summary:** The shape agrees in arbitrary units; the printed field law's scale is far from the observed closure field.

### C-10: Remaining deviations

**Claim (verbatim).** "Remaining deviations, for example in the detailed shape of the conductance suppression associated with Joule heating, can be explained by disorder and by multiple transport channels with slightly different critical temperatures." (p.4)

**Internal evidence.** No simulation with disorder or a spread of T_c is shown.

**Literature.** Not needed.

**Alternatives.** Missing physics in the heating law or circuit would also cause deviations.

**Standard practice.** Show the effect in the model. Items: P-9.

**Strongest reading.** The deviations may arise from these causes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.4
- **Would settle it:** A simulation with a T_c distribution compared with the line shapes.
- **Summary:** No calculation or measurement tests the explanation.

### C-11: Heating suppresses the local gap

**Claim (verbatim).** "Increasing bias raises the local temperature and suppresses the local gap, leading to a reduction of the differential conductance." (p.4)

**Internal evidence.** The closed contours persist to about 1.05 K (Fig. 3b). The induced-gap dip is nearly gone at 0.61 K (Fig. S3b) and the negative bands by about 0.45 K (Fig. S4c). The gap in question is described on p.3 and in Fig. 2 as the induced gap Δ* ≈ 100 µeV, for which the paper's relation T_c = Δ/1.764 k_B gives about 0.66 K. The Methods (p.7) call Δ0 in Eq. (14) the gap of the parent superconductor, so the text is not consistent on which gap closes.

**Literature.** Ibabe et al. assign comparable dips to Joule heating driving the superconducting leads normal (C-005).

**Alternatives.** The contours may mark the Al or Al/Pt film turning normal.

**Standard practice.** Compare the dip closing temperature with a measured film T_c (P-13). Items: P-9, P-13.

**Strongest reading.** Heating suppresses a superconducting gap with a transition near 1.1 K, probably not the induced gap seen at low bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; paper: Fig. S3b; paper: Fig. S4c; C-005
- **Would settle it:** Measure T_c of the Al lead and compare it with the temperature at which the dips close.
- **Summary:** The dips persist far above the temperature where the induced-gap signature fades, so they likely mark a different gap.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none (C-11 added in Phase 7)
