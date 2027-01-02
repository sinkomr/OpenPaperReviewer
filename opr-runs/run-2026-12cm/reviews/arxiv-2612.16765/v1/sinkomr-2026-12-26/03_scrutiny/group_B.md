# Group B: Simulations validating the extraction

### B-01: Only an apparent conductivity with transport layers

**Check.** Fig. 1e shows σ_app falling below σ_ion as d_TL grows. Diethelm et al. relate J_initial to conductivity and field screening, with correction factors for the bulk field [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e; C-005
- **Summary:** Shown in simulation and consistent with prior analysis.

### B-02: V_IF extraction does not need the true conductivity

**Check.** V50% is a half-height on σ_app's own scale, so a constant factor cancels. It does not cancel a voltage-dependent correction, which is part of what V50% measures (see B-08). The σ_ion line in Fig. 1e is treated in Methods.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** A constant conductivity factor cancels in a half-height estimator.

### B-03: Slope changes around V_IF

**Claim (verbatim).** "The change of slope happens around 𝑉IF , beyond which the response is no longer linear." (p. 3)

**Internal evidence.** Fig. 1d places the V_IF markers on the knee of Δφ_PSK(V_pre) for thick TLs. In Fig. 1e σ_app starts rising below V_IF and keeps rising above it, so 'around' is the right word and the transition is broad. The caption's wording that the slope changes at V_pre = V_IF is sharper than the curves show.

**Literature.** Jiao et al. also describe a switch of accumulation polarity above the minimum-charge voltage [C-006].

**Alternatives.** For thin TLs the change nearly vanishes, which the text states.

**Standard practice.** Shown for one parameter set here; generality is treated in B-07 and B-08.

**Strongest reading.** In the simulated stack, the steepening of J_initial(V_pre) occurs in a broad window containing V_IF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 1e; C-006
- **Summary:** Knee lies around V_IF in the simulated stacks, though broad.

### B-04: Thin transport layers degrade the estimator

**Check.** The V50% markers depart from, or are absent for, the thin-TL curves in Fig. 1e, consistent with a high TL capacitance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** A stated limitation that the figure shows.

### B-05: Slope change grows with injection barrier

**Check.** Fig. 2b shows the upturn growing monotonically from ΔE_TL = 50 to 250 meV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Monotonic trend visible in the simulated sweep.

### B-06: V50% stays close to V_IF in the sweeps

**Claim (verbatim).** "The 𝑉50% value is shown to remain relatively close to 𝑉IF" (p. 4)

**Internal evidence.** Extracted from the vector figure. Fig. 2c (V_BI sweep): |V50% - V_IF| ≤ 0.03 V. Fig. 2b (offset sweep, V_BI = 1.0 V): for ΔE_TL = 50, 100, 150, 200, 250 meV, V_IF = 0.98, 0.93, 0.85, 0.76, 0.66 V and V50% = 0.89, 0.93, 0.95, 0.87, 0.76 V. Errors are -0.09, 0, +0.10, +0.11, +0.10 V. Between 50 and 150 meV, V_IF falls by 0.13 V while V50% rises by 0.06 V.

**Literature.** No outside test of V50% was found.

**Alternatives.** None needed; this is the paper's own simulation.

**Standard practice.** An estimator used to rank contacts should be shown to preserve rank under the contact parameters being changed (P-26).

**Strongest reading.** V50% lies within about 0.11 V of V_IF in these sweeps, which is what 'relatively close' says. It does not preserve the order of V_IF when only the band offset changes; the sentence claims nothing about order, so that limit is charged to the contact comparison (E-02, C-11), not to this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** V50% stays within about 0.11 V of V_IF in the sweeps; rank order is not preserved (see E-02).

### B-07: Random sweep accuracy

**Claim (verbatim).** "For the random samples, 𝑉IF extracted through 𝑉50% remains within 100 mV of the true value for most cases, validating the extraction approach." (p. 5)

**Internal evidence.** Fig. 2d reports n = 182, RMSE 0.08 V, r = 0.85 with ±0.1 V guides; an RMSE below 0.1 V is consistent with 'most'. The figure is a density map, so outliers cannot be inspected. Table S2 counts 82 + 101 = 183 samples.

**Literature.** No outside test found.

**Alternatives.** The sweep uses favourable offsets only (0-0.35 eV) and the drift-diffusion physics alone: no noise, no secondary process, no t_pre-dependent loss of signal, all of which appear in the data (Figs. S2, S4).

**Standard practice.** A method claim would normally report the error distribution and its dependence on the offsets (P-4).

**Strongest reading.** Within the simulated parameter space and physics, V50% estimates V_IF with a typical error near 0.08 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Summary:** Holds as a statement about the simulated space; typical error about 80 mV.

### B-08: Linear intersection gives comparable accuracy

**Check.** Recomputed from the 182 vector points of Fig. S1b: MAE 77 mV, bias -40 mV, RMSE 103 mV, as printed; 70 % within 100 mV. Fit windows are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S1b
- **Summary:** Recomputed from the figure; 70 % within 100 mV.

### B-09: Slope change identifies V_IF (simulations)

**Claim (verbatim).** "𝑉IF can be identified from the change in slope of the initial TIC signal as a function of preconditioning voltage, which marks the switch in polarity of the ionic accumulation, as demonstrated in drift-diffusion simulations." (Abstract)

**Internal evidence.** Figs. 1d-e and 2b-c show the knee near V_IF, and Figs. 2d and S1 give errors of about 80-100 mV over 182 random devices. The statement is explicitly about simulations.

**Literature.** The minimum-net-charge voltage and the polarity switch above it are also described in [10] [C-006], a preprint with overlapping authorship, so it is not independent support.

**Alternatives.** Experimental alternatives for a knee are judged under C-04.

**Standard practice.** Validation in simulation with a random sweep is the expected first step.

**Strongest reading.** In drift-diffusion theory, the slope change locates V_IF to roughly ±0.1 V when the change is pronounced.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 2, S1
- **Summary:** Demonstrated in simulation to about 0.1 V when the knee is pronounced.

## Group B summary

- Verdicts: 9 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06, B-07, B-09
- Registry changes made in this phase: none
