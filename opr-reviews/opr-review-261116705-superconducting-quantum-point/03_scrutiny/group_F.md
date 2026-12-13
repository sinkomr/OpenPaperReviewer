# Group F: Reproducibility and significance

Re-read: SI S1–S3 and Figs. S1–S8 (rendered at 100 dpi); Sec. III.

### F-01: transport characteristics reproducible across devices and thermal cycles

**Check.** Figs. S1–S4 show conductance plateaus, a zero-bias enhancement at 7 mK, and gate control of the reference junction in devices B (two cooldowns) and C, and in a second cooldown of device A. The 80 nm devices resolve only two plateaus, and gate voltages shift between cooldowns (SI S1). As a qualitative statement it holds. The devices appear to come from the same chip or fabrication run, which the paper does not state (P-33).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### F-02: clear stepwise switching current in additional devices

**Claim (verbatim).** "The extracted SQPC switching current exhibits a clear stepwise evolution with gate voltage, closely mirroring the conductance quantization observed in the normal state." (SI S3, pp. 13–14)

**Internal evidence.** For the second cooldown of device A (Fig. S6(c)), steps are visible near 5, 10 and 15 nA, though less flat than in Fig. 3(c). For device C (Fig. S8(c)), there is one clear plateau at ≈5 nA (V_G ≈ −0.56 to −0.53 V), then a rise to ≈8 nA without a second flat plateau. For device B (second cooldown, Fig. S7(c)), the signal rises irregularly from 0 to ≈6 nA, with at most a shoulder near 3 nA, and no clear plateau. The line cuts in Fig. S7(b) are very noisy. The fitted τ_2 is zero throughout, and τ_1 rises steadily rather than in a step (Fig. S7(d)).

**Alternatives.** Different cooldown and side-gate settings for device B (−0.1 V on the side gates, SI S1) may change the confinement. The paper does not discuss them.

**Strongest reading.** A clear stepwise evolution matching the conductance is reproduced in a second cooldown of device A and, for the first plateau, in device C. It is not seen in device B.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S6(c), S7(c,d), S8(c)
- **Would settle it:** the normal-state conductance of device B in the same cooldown and gate configuration as Fig. S7, plotted against ΔI*_SW.

### F-03: transmissions above 75 % for each mode

**Claim (verbatim).** "Quantitative analysis of the skewness of the CPR yields transmission probabilities above 75% for each mode consistent with the behavior observed in Fig. 3." (SI S3, p. 13)

**Internal evidence.** Fig. S7(d) (device B): τ_2 is zero over the whole range, and τ_1 exceeds 75 % only at the most negative V_G (≈ −0.65 V), being ≈30–55 % over most of the range. Fig. S8(d) (device C): τ_1 is ≈75–82 % on its plateau, but τ_2 stays below ≈70 %. Fig. S6(d) (device A, second cooldown): τ_1 and τ_2 reach ≈80–90 %, while τ_3 scatters between ≈25 and 75 %. "Above 75% for each mode" is not what these panels show.

**Strongest reading.** The first mode reaches effective transmissions of ≈75–85 % in device A (both cooldowns) and device C. Second and third modes, and device B, do not consistently exceed 75 %.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S6(d), S7(d), S8(d)
- **Would settle it:** a table of the maximum τ_n per device and mode, with uncertainties.

### F-04: consistency confirms robust induced superconductivity

**Check.** The MAR-derived values agree between devices A and C (76 vs 82 µeV; 550 vs 560 mK), which supports robustness of the MAR gap. The tunnelling-derived gaps do not agree (55 vs 30 µeV; B-05). The claim refers to "these measurements" in the plural. With two devices, "confirms the robustness" is strong but acceptable for the MAR part.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-05
- **Basis:** paper: SI S2; Fig. S5; Fig. 2
- **Would settle it:** as B-05.

### F-05: direct evidence of transport through a controlled number of highly transmitting channels

**Claim (verbatim).** "The observation of conductance quantization, quantized switching-current plateaus, and strongly skewed current-phase relations provides direct evidence of superconducting transport mediated by a controlled number of highly transmitting channels." (Sec. III, p. 6)

**Internal evidence.** Conductance quantization (A-01), switching-current plateaus aligned with it (C-03, C-04) and skewed CPRs (C-05) are all shown for device A. The gate controls the number of channels from one to three; this part is directly evidenced. "Highly transmitting" rests on the CPR skewness, interpreted in a short-junction model whose applicability (L vs ξ) is not shown (C-11, AH-2). It is also in tension with the measured supercurrent per mode: ≈5 nA, which is ≈27 % of eΔ/ħ and ≈half of what τ ≈ 0.8 predicts (D-02, D-03). Some of the difference is plausibly switching dynamics, but it is not accounted for. Reproduction in other devices is partial (F-02, F-03).

**Literature.** The combination of plateau-correlated supercurrent and skewed CPR is the standard evidence for few-channel, transparent junctions [C-001, C-003].

**Alternatives.** Finite-length effects and switching dynamics affect both the skewness-to-τ mapping and the amplitude. They do not affect the channel count.

**Strongest reading.** The supercurrent in device A is carried by a gate-controlled number (one to three) of modes. Their CPR skewness indicates effective transmissions of order 0.8 within the short-junction model, while their supercurrent is about half of what that model predicts for such transmissions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(d), 3(b–d); pp. 4–5; C-001; C-003
- **Would settle it:** a consistent account of amplitude and skewness together (e.g. a fit with a free per-gate scale, a finite-length model and a measured switching correction) that returns τ near 0.8 and reproduces the ≈5 nA steps.

### F-06: a promising platform

**Check.** This is a statement of promise. The paper demonstrates a gate-tunable few-mode SQPC in Ge/SiGe with resolvable CPRs and a microwave response, which is enough for "promising". "Establish" is strong for a single fully characterized device, but the claim is about potential, not performance.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
