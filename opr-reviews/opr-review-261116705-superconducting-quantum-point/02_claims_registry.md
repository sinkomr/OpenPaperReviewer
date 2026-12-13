# 02 Claims registry

Quotes are verbatim from arXiv:2611.16705v1, with line-break hyphens removed. Page numbers refer to the PDF.

## Group A: Devices and normal-state characterization

### A-01
- **Text (verbatim):** "Three conductance plateaus were observed (Fig. 1(c)). The zero-bias conductance plateaus correspond to integers of 2e²/h (Fig. 1(d))."
- **Location:** Sec. II.A, p. 2; Fig. 1(c,d)
- **Type:** observation
- **Tier:** 1, conductance quantization in gate-defined QPCs, including Ge, is established
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(c,d); Figs. S1–S4 for other devices and cooldowns
- **Supplementary material:** partly needed, available
- **Checklist items:** P-22, P-23, P-20

### A-02
- **Text (verbatim):** "At finite bias odd integer multiples of e²/h plateaus appear. The extracted subband energy spacing is ∆E = 2 meV."
- **Location:** p. 2; Fig. 1(c)
- **Type:** quantity
- **Tier:** 1, standard bias-spectroscopy reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-03
- **Text (verbatim):** "At base temperature, a pronounced zero-bias conductance enhancement is observed (Fig. 1(e)), providing evidence of superconducting transport."
- **Location:** p. 2; Fig. 1(e)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(e); Figs. S1(c)–S4(c)
- **Supplementary material:** partly needed, available

### A-04
- **Text (verbatim):** "This prevents a reliable determination of the junction's switching current from its current–voltage characteristics alone, most likely due to a high phase escape rate at zero-bias."
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** finite zero-bias conductance in Fig. 1(e) (values above 50·2e²/h, stated)
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The switching current of the reference junction could be continuously tuned by VREF from zero to 1.5 µA, whereas the normal state resistance was approximately 20 Ω."
- **Location:** p. 2; Fig. 1(f)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(f)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-06
- **Text (verbatim):** "Source–drain bias spectroscopy was performed on the SQPC at 700 mK, well above the critical temperature of the superconducting PtSiGe"
- **Location:** p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** T_c = 550 mK from Fig. 2(d)
- **Depends on:** B-02
- **Supplementary material:** not needed

## Group B: Induced superconducting gap

### B-01
- **Text (verbatim):** "In this regime, the superconducting gap is extracted from the position of the conductance peaks, yielding ∆∗ ≈ 55 µeV (Fig. 2(b))."
- **Location:** p. 3; Fig. 2(a,b)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b), peak separation labelled 2Δ*
- **Supplementary material:** not needed
- **Checklist items:** AH-5, P-3

### B-02
- **Text (verbatim):** "Their temperature evolution (Fig. 2(d)) is used to extract both the induced superconducting gap ∆∗0 = 76 µeV and the superconducting critical temperature Tc = 550 mK by fitting the BCS relation [65]"
- **Location:** p. 3; Fig. 2(c,d)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c,d)
- **References cited for it:** [65]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-29, P-30, P-31

### B-03
- **Text (verbatim):** "The extracted parameters are similar in two different devices (cf. S2) and in agreement with reported values for PtSiGe JJs [33, 36]."
- **Location:** p. 3; Fig. S5
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 (device C: Δ* = 82 µeV, T = 560 mK)
- **References cited for it:** [33], [36]
- **Depends on:** B-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-16, P-33

### B-04
- **Text (verbatim):** "The varying gap size is also consistent with previous studies reporting an increase in the induced gap with increasing channel transmission and carrier density [66, 67]"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, a gate-dependent induced gap in the QPC
- **Headline:** no
- **Evidence offered in the paper:** Δ* ≈ 55 µeV (onset) vs 76 µeV (V_G = −0.6 V)
- **References cited for it:** [66], [67]
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** AH-5, P-8

### B-05
- **Text (verbatim):** "The tunneling spectroscopy reveals a comparable induced superconducting gap of ∆∗ ≈ 30 µeV, while the temperature evolution of the MAR features yields values of ∆∗ = 82 µeV and T = 560 mK in good agreement with those obtained for device A."
- **Location:** SI S2, p. 13; Fig. S5
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Depends on:** B-01, B-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-16, AH-5

## Group C: Switching current and current–phase relation

### C-01
- **Text (verbatim):** "The switching current of the reference junction greatly exceeds that of the SQPC, making the SQUID strongly asymmetric and keeping the phase across the reference junction approximately fixed."
- **Location:** Sec. II.B, p. 3
- **Type:** method
- **Tier:** 1, standard asymmetric-SQUID technique
- **Headline:** no
- **Evidence offered in the paper:** reference I_SW up to 1.5 µA (Fig. 1(f)) and ≈2.35 µA (Fig. S9) vs ≈15 nA SQPC modulation (Fig. 3(c))
- **Depends on:** A-05
- **Supplementary material:** partly needed, available
- **Checklist items:** AH-1, AH-3, P-5

### C-02
- **Text (verbatim):** "At the most negative gate voltages, the CPR exhibits pronounced forward skewness. As VG increases, both the modulation amplitude and the skewness decrease."
- **Location:** p. 3; Fig. 3(a,b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a,b)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-21

### C-03
- **Text (verbatim):** "To quantify the gate dependence of the supercurrent, we extract ∆I∗SW as half the peak-to-dip amplitude … Three distinct plateaus emerge, closely matching the conductance plateaus measured in the normal state."
- **Location:** p. 3; Fig. 3(c) vs Fig. 1(d); abstract ("direct correspondence between conductance quantization and switching-current quantization")
- **Type:** comparison
- **Tier:** 2, supercurrent quantization correlated with conductance in a new material platform
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c), Fig. 1(d); Figs. S6–S8
- **References cited for it:** [68], [69] (as prior reports of correlated quantization, cited on p. 4)
- **Depends on:** A-01, C-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-15, P-16, P-20, P-21

### C-04
- **Text (verbatim):** "Therefore, the stepwise evolution of ∆I∗SW demonstrates that the supercurrent is controlled by opening and closing successive modes in the SQPC."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c), Fig. 1(d)
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-05
- **Text (verbatim):** "At base temperature, the observed forward skewness of the CPR is characteristic of highly transmitting channels."
- **Location:** pp. 3–4; Fig. 3(b)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b,d); Eq. (1)
- **References cited for it:** [2]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** AH-1, AH-2, AH-3, P-8

### C-06
- **Text (verbatim):** "The unconstrained three-mode fits reproduce the mode occupation inferred independently from normal-state conductance quantization (Fig. 3(d)). Specifically, one mode contributes significantly on the first conductance plateau, two on the second, and three on the third."
- **Location:** p. 5; Fig. 3(d)
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(d); Figs. S6(d)–S8(d)
- **References cited for it:** [2]
- **Depends on:** A-01, C-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-25, P-26, P-28, P-29

### C-07
- **Text (verbatim):** "This agreement was obtained without constraining the number, ordering, or gate-voltage dependence of the fitted transmissions."
- **Location:** p. 5
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** description of the fit, p. 3 ("We consider three modes across the full gate-voltage range and include a gate-independent scaling factor")
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-28

### C-08
- **Text (verbatim):** "Within each plateau, the effective transmission of the corresponding modes increases as the plateau develops."
- **Location:** p. 5; Fig. 3(d)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-29

### C-09
- **Text (verbatim):** "In addition, we demonstrate strong gate tunability of the effective transmission near the onset of the first conductance plateau."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** C-06, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-26, P-28, P-29, AH-2

### C-10
- **Text (verbatim):** "Quantitative analysis of the CPR reveals continuous tuning of individual channel effective transmissions."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(d)
- **Depends on:** C-06, C-08, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-25–P-29

### C-11
- **Text (verbatim):** "However, since the CPR shape can be affected by mechanisms beyond the intrinsic channel transmission, including thermal occupation of excited ABSs, the extracted values should be regarded as lower bounds on the actual channel transmissions."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **Supplementary material:** not needed
- **Checklist items:** AH-1, AH-2, AH-3

### C-12
- **Text (verbatim):** "This extends previous studies of SNS junctions, in which gate control primarily modulated the number of occupied modes."
- **Location:** p. 5
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Group D: Step size, temperature and switching dynamics

### D-01
- **Text (verbatim):** "The measured switching-current steps are approximately 5 nA, smaller than the ideal short-junction value of e∆/ℏ ≈ 18 nA expected for a perfectly transmitting mode, using the measured superconducting gap."
- **Location:** p. 4; Fig. 3(c)
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c); Δ*_0 = 76 µeV
- **Depends on:** B-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### D-02
- **Text (verbatim):** "In particular, τ = 0.8 reduces the expected current step to approximately 55% of its ideal value, bringing the theoretical estimate closer to the experimentally observed magnitude."
- **Location:** pp. 4–5
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1)
- **References cited for it:** [26]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "The measured step heights therefore reflect the combined influence of finite transmission, thermal ABS occupation, and switching dynamics, rather than the intrinsic critical current alone."
- **Location:** pp. 4–5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument; Fig. 3(f); Fig. S9
- **References cited for it:** [25], [27], [31], [68]–[70] (similar discrepancies), [29]
- **Depends on:** D-01, D-02
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, AH-2, AH-3

### D-04
- **Text (verbatim):** "The temperature dependence is particularly pronounced in the single-mode regime, where the signal is rapidly suppressed, whereas the three-mode regime appears more robust against thermal fluctuations."
- **Location:** p. 3; Fig. 3(f)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e,f)
- **Supplementary material:** partly needed (S1 says Fig. 3(e,f) is from a second cooldown), available
- **Checklist items:** P-16, P-18, P-31

### D-05
- **Text (verbatim):** "Consistently, ∆I∗SW decreases with increasing temperature for all three gate-voltage configurations, as shown in Fig. 3(f). This behavior is consistent with thermal occupation of excited ABSs, which also reduces the amplitude and skewness of the current–phase relation (CPR)."
- **Location:** p. 4; Fig. 3(e,f)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e,f)
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-31

### D-06
- **Text (verbatim):** "Although switching-current statistics of the reference junction were acquired, conventional models for underdamped Josephson junctions [23, 71–74] do not adequately describe the observed behavior, preventing a reliable quantitative correction, as discussed in SI Fig. S9."
- **Location:** p. 4; SI S4, Fig. S9
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9; SI S4 text
- **References cited for it:** [23], [71]–[74], [80], [81]
- **Supplementary material:** fully needed, available
- **Checklist items:** AH-3

### D-07
- **Text (verbatim):** "Above approximately 150 mK, the standard deviation increases approximately linearly with temperature, indicating a crossover towards thermally activated escape."
- **Location:** SI S4, p. 15; Fig. S9(d)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9(d)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-18

### D-08
- **Text (verbatim):** "This failure suggests that the junction operates in a strongly damped regime, in which repeated escape and retrapping events and phase diffusion become important and cannot be represented adequately by a single effective quality factor."
- **Location:** SI S4, p. 15
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** failed Monte Carlo comparison (not shown); Fig. S9
- **References cited for it:** [74], [80], [81]
- **Depends on:** D-06
- **Supplementary material:** fully needed, available
- **Checklist items:** AH-3

## Group E: Microwave response

### E-01
- **Text (verbatim):** "In addition to the integer multiples of hf/2e (blue arrows), we observe half-integer plateaus for powers above −20 dBm (red arrows in Fig. 4(c))."
- **Location:** pp. 5–6; Fig. 4(a–c); Fig. S10(a–c)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c), Fig. S10(c)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-19

### E-02
- **Text (verbatim):** "Previous observations of half-integer Shapiro steps have been attributed to highly transparent, near-ballistic transport channels [75]. Their observation provides further evidence of the high transparency of the SNS interfaces."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **References cited for it:** [75]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "At VG = −570 mV, corresponding to the slope of the first conductance plateau, multiple overlapping V-shaped features emerge (Fig. 4(d)), associated with the power-dependent splitting of MAR features (Fig. 4(e))."
- **Location:** p. 6; Fig. 4(d,e)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(d,e), Fig. S10(d,e)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-18, P-23

### E-04
- **Text (verbatim):** "Under microwave irradiation, the QPC exhibits photon-assisted multiple Andreev reflections at lower transparencies"
- **Location:** Abstract; p. 6 ("Previous experiments have linked modulations in these MAR features to a modified Tien-Gordon equation [76]")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(d,e); Fig. S10(d,e)
- **References cited for it:** [76]
- **Depends on:** E-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, AH-5

### E-05
- **Text (verbatim):** "For gate configurations matching the first and second conductance plateau of the SQPC, these MAR features shift to bias voltages beyond the measured range and a power dependence at zero bias dominates (Fig. 4(f,g))."
- **Location:** p. 6; Fig. 4(f,g)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(f,g)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-06
- **Text (verbatim):** "For small bias voltages, Shapiro replicas are observed as modulations of the resistance occur as multiples of the applied frequency hf/2e (Fig. 4(h,i))."
- **Location:** p. 6; Fig. 4(g–i); abstract ("Shapiro replicas in the high-transparency, few-mode regime")
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(g–i); Fig. S10(g–i)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-23, P-5

### E-07
- **Text (verbatim):** "With increasing microwave power, the CPR amplitude decreases and its skewness evolves, as shown for f = 2 GHz in Fig. 5(a)."
- **Location:** p. 6; Fig. 5(a)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a)
- **Depends on:** C-01
- **Supplementary material:** partly needed (device characterization Fig. S3, S7), available
- **Checklist items:** P-13, P-18, P-21

### E-14
- **Text (verbatim):** "Above P = −20 dBm, the CPR becomes increasingly forward-skewed, while additional features emerge near ϕ = π at the highest applied power, P = −18 dBm."
- **Location:** p. 6; Fig. 5(a)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a), arrows
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18, P-21
- **Note:** split from E-07 in Phase 3 (amplitude decrease and skewness change are judged separately).

### E-08
- **Text (verbatim):** "Moreover, comparison of the two highest-power traces reveals opposite trends in the evolution of the CPR skewness at the two excitation frequencies."
- **Location:** p. 6; Fig. 5(a,b)
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

### E-09
- **Text (verbatim):** "This model reproduces the measured reduction in CPR amplitude but does not account for the observed evolution of the skewness or the emergence of additional features."
- **Location:** p. 6; Fig. 5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 fits
- **References cited for it:** [48], [49], [77]
- **Supplementary material:** not needed
- **Checklist items:** AH-4, P-27, P-28

### E-10
- **Text (verbatim):** "This suggests that non-equilibrium ABS occupations play an important role [46, 47]."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** deviations in Fig. 5
- **References cited for it:** [46], [47]
- **Depends on:** E-09
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-32, AH-4

### E-11
- **Text (verbatim):** "… as well as microwave-induced CPR changes beyond the adiabatic response, reflecting the occupation of excited Andreev states."
- **Note:** trimmed in Phase 3 to the CPR assertion; the MAR and Shapiro parts of the same sentence are E-04 and E-06.
- **Location:** Sec. I, p. 1
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5
- **Depends on:** E-09, E-10
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-11

### E-12
- **Text (verbatim):** "Under microwave irradiation, distinct transport regimes dominated by photon-assisted Andreev processes and phase-locking effects are determined."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** E-04, E-06
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-13
- **Text (verbatim):** "The reference junction and SQPC exhibit the same qualitative behavior, including integer and half-integer Shapiro steps, MAR-related features, and low-bias Shapiro-step-like resistance modulations."
- **Location:** SI S5, p. 16; Fig. S10
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **Supplementary material:** fully needed, available
- **Checklist items:** P-19

## Group F: Reproducibility and significance

### F-01
- **Text (verbatim):** "Overall, the measurements indicate that the transport characteristics of both the superconducting quantum point contact and the reference junction are reproducible across devices and thermal cycles."
- **Location:** SI S1, p. 11; Figs. S1–S4
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. S1–S4
- **Supplementary material:** fully needed, available
- **Checklist items:** P-20, P-33, P-34

### F-02
- **Text (verbatim):** "The extracted SQPC switching current exhibits a clear stepwise evolution with gate voltage, closely mirroring the conductance quantization observed in the normal state."
- **Location:** SI S3, pp. 13–14; Figs. S6–S8
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. S6(c), S7(c), S8(c)
- **Depends on:** C-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-20, P-33

### F-03
- **Text (verbatim):** "Quantitative analysis of the skewness of the CPR yields transmission probabilities above 75% for each mode consistent with the behavior observed in Fig. 3."
- **Location:** SI S3, p. 13; Figs. S6(d)–S8(d)
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. S6(d), S7(d), S8(d)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-16, P-20

### F-04
- **Text (verbatim):** "The consistency of these measurements across devices confirms the robustness of the induced superconducting properties in our PtSiGe-based junctions."
- **Location:** SI S2, p. 13
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 vs Fig. 2
- **Depends on:** B-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-20

### F-05
- **Text (verbatim):** "The observation of conductance quantization, quantized switching-current plateaus, and strongly skewed current-phase relations provides direct evidence of superconducting transport mediated by a controlled number of highly transmitting channels."
- **Location:** Sec. III, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 3
- **Depends on:** A-01, C-03, C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11

### F-06
- **Text (verbatim):** "Together, our results establish Ge/SiGe SQPCs as a promising platform for studying mode-resolved superconducting transport and for engineering microwave-driven superconducting-semiconducting quantum circuits."
- **Location:** Sec. III, p. 7
- **Type:** significance
- **Tier:** 1, a statement of promise
- **Headline:** yes
- **Evidence offered in the paper:** the paper as a whole
- **Depends on:** F-05, E-11
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Hybrid superconducting-semiconducting circuits provide…" | background, no claim |
| Abstract 2: "Superconducting quantum point contacts (SQPCs) are particularly interesting…" | background (C-05 uses the mode picture) |
| Abstract 3: "Here, we investigate a gate-tunable superconducting quantum point contact…" | A-01, A-03 |
| Abstract 4: "By incorporating the QPC into a highly asymmetric…" | C-01 |
| Abstract 5: "We observe a direct correspondence between conductance quantization and switching-current quantization…" | C-03, C-04 |
| Abstract 6: "In addition, we demonstrate strong gate tunability…" | C-09 |
| Abstract 7: "Under microwave irradiation, the QPC exhibits photon-assisted…" | E-03, E-04, E-06 |
| Conclusion 1: "In conclusion, we investigated a gate-defined…" | A-01, C-04 |
| Conclusion 2: "The observation of conductance quantization, quantized switching-current plateaus…" | F-05 |
| Conclusion 3: "Quantitative analysis of the CPR reveals continuous tuning…" | C-10 |
| Conclusion 4: "Under microwave irradiation, distinct transport regimes…" | E-12 |
| Conclusion 5: "The observed microwave-induced modifications of the CPR…" | E-07, E-14, E-09, E-10, E-11 |
| Conclusion 6: "Together, our results establish Ge/SiGe SQPCs…" | F-06 |

## Reading list for Phase 4

High priority from Phase 1, plus main outside support for headline claims:

- [2] Beenakker & van Houten, PRL 66, 3056 (1991): Eq. (1), basis of C-05, C-06, C-09, D-01, D-02.
- [48] Bergeret et al., PRB 84, 054504 (2011): adiabatic model, basis of E-09, E-11.
- [76] Carrad et al., Nano Lett. 22, 6262 (2022): main outside support for E-04.
- [18] Spanton et al., Nat. Phys. 13, 1177 (2017): added because C-12 (novelty of continuous transmission tuning) is best tested against it; it reports gate-dependent transmissions fitted from few-mode CPRs.
