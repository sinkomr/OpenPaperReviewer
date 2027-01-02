# Phase 2: Claims registry

## Group A: Protocol and fluctuation statistics

### A-01
- **Text (verbatim):** "In the interleaved measurement protocol, only dynamics faster than millisecond timescales disproportionately affect either the T1 or T2E measurement"
- **Location:** Sec. II, p. 2; App. B
- **Type:** method
- **Tier:** 1, standard interleaving
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, Table II
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "temporal fluctuations in T1 as in Fig. 1(a) preclude single-qubit gate fidelities from reaching the 99.999% fidelity milestone 45.5% of the time"
- **Location:** Sec. I, p. 2; Fig. 1
- **Type:** model
- **Tier:** 1, simple coherence limit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b,c
- **References cited for it:** [29], [14]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-03
- **Text (verbatim):** "the distribution of T1 is non-Gaussian (Appendix C 1), and that it corresponds to a high average value with excursions to lower values that persist for minutes to hours"
- **Location:** Sec. I, p. 2; App. C
- **Type:** observation
- **Tier:** 1, widely seen
- **Headline:** no
- **Evidence offered in the paper:** Figs. S3, S4, Table III
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-04
- **Text (verbatim):** "The integrated autocorrelation time of the T1 data is 34 minutes"
- **Location:** Sec. II, p. 2; App. C2, Table IV
- **Type:** quantity
- **Tier:** 1, routine statistic
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5, Table IV
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group B: Correlation of relaxation and dephasing

### B-01
- **Text (verbatim):** "We observe correlated increases in qubit relaxation and dephasing rates that last for minutes to hours"
- **Location:** Abstract; Sec. II; Fig. 2d,e
- **Type:** observation
- **Tier:** 2, new platform
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d-f, Figs. S3, S8
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### B-02
- **Text (verbatim):** "the relaxation and dephasing rates are correlated with a Spearman correlation coefficient of 0.51 and fitted linear slope of Γϕ/Γ1 = 0.89 ± 0.02"
- **Location:** Sec. II, p. 2
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f, App. D1
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-7

### B-03
- **Text (verbatim):** "relaxation and dephasing are uncorrelated in the high-T1 regime where T1 > 683 μs, while relaxation and dephasing are correlated in the low-T1 regime"
- **Location:** Sec. II, p. 2; Fig. 2f; App. D2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** one-ReLU fit, Figs. 2f, S7, S8
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-04
- **Text (verbatim):** "We have performed interleaved T1 and T2E measurements on multiple qubits, which show similar correlated dynamics for qubits where the average T1 and T2E are comparable"
- **Location:** Sec. II, p. 2; App. D3
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. S3, S8
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group C: Noise spectroscopy

### C-01
- **Text (verbatim):** "Outside of an excursion, we observe a flat spectral noise density"
- **Location:** Sec. III, p. 3; Fig. 3d
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-02
- **Text (verbatim):** "Inside an excursion, the noise amplitude in the kHz range increases. The excess noise exhibits a roll-off frequency around 365 kHz"
- **Location:** Sec. III, p. 3; Fig. 3d,e
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c-e, Fig. S9
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### C-03
- **Text (verbatim):** "Other excursions exhibit excess noise different roll-off frequencies (Appendix E 4), indicating that they arise from a noise source with variable correlation times."
- **Location:** Sec. III, p. 3; App. E4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### C-04
- **Text (verbatim):** "we observe non-Gaussian or non-stationary effects in the qubit noise environment [26] (Appendix F). This suggests that the added noise during an excursion is caused by a small number of individual fluctuators"
- **Location:** Sec. III, p. 4; App. F
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. S10-S12
- **References cited for it:** [18], [21], [24], [34]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### C-05
- **Text (verbatim):** "Correlating noise spectroscopy measurements with lifetime and coherence measurements allows us to rule out other possible physical mechanisms that may be responsible for T1 and T2E excursions."
- **Location:** Sec. III, p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** arguments on 1/f scaling, quasiparticle timescale, photon shot noise
- **References cited for it:** [35]-[43]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### C-06
- **Text (verbatim):** "with a roll-off corresponding to the readout resonator bandwidth, indicating that noise is dominated by thermal photons in the readout resonator"
- **Location:** Sec. III, p. 3; Fig. 3d
- **Type:** interpretation
- **Tier:** 1, previously reported on the platform
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **References cited for it:** [14]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: TLS spectroscopy and model

### D-01
- **Text (verbatim):** "Repeated TLS spectroscopy measurements over time reveal that the TLS resonant frequencies exhibit diffusive drifts and abrupt jumps (Fig. 4(b))"
- **Location:** Sec. IV, p. 4; Fig. 4b
- **Type:** observation
- **Tier:** 1, established behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **References cited for it:** [17], [20], [24], [45]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-02
- **Text (verbatim):** "excursions in T1 occur when a single TLS spectrally diffuses to be on resonance with the qubit frequency (Fig. 4(a)–(b))"
- **Location:** Sec. IV, p. 4; abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a-c
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-10

### D-03
- **Text (verbatim):** "we find that these excursions are caused by single or few strongly-coupled TLS defects that spectrally diffuse into resonance with the qubit frequency"
- **Location:** Abstract; Secs. III, IV; Conclusion (judged here as it applies to the dephasing, T2E, excursions)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** correlation (Fig. 2), excess noise (Fig. 3, S9-S12); no spectroscopy of a dephasing excursion
- **Depends on:** B-01, C-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-11

### D-04
- **Text (verbatim):** "We find good agreement between Γ̂1(f = 0, t) and Γ1(t) with rc = 0.831"
- **Location:** Sec. IV, p. 5; Fig. 4c, S20
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4c, S20, App. H, I
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### D-05
- **Text (verbatim):** "Together these show that the temporal fluctuations in qubit Γ1 are dominated by the spectral diffusion of individual strongly-coupled TLSs."
- **Location:** Sec. IV, p. 6; Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** r = 0.902, -0.056, variance ratio 10.8 (App. H7)
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-10

## Group E: Location, model and significance

### E-01
- **Text (verbatim):** "the strongly-coupled TLSs that cause T1 excursions likely reside in the amorphous oxides along the Josephson junction leads or the surfaces near the junction"
- **Location:** Sec. IV, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** field-strength argument
- **References cited for it:** [47]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-02
- **Text (verbatim):** "Our observations are consistent with a model wherein the TLSs in the capacitor pads and bulk substrate limit the average qubit T1, while TLSs near the junction limit the stability of qubit T1"
- **Location:** Sec. IV, p. 6; Sec. I, p. 2
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; no participation or location measurement
- **References cited for it:** [47]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### E-03
- **Text (verbatim):** "Our measurement protocol provides a powerful tool for understanding the noise sources that cause temporal fluctuations in superconducting qubit performance."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Materials improvements in transmon qubits…" | background, no claim of this paper |
| Abstract 2: "However, state-of-the-art superconducting qubits…" | A-02, A-03 |
| Abstract 3: "We observe correlated increases…" | B-01 |
| Abstract 4: "Using interleaved lifetime and coherence time measurements…" | D-02, D-03 |
| Abstract 5: "Our measurement protocol provides…" | E-03 |
| Conclusion 1-2: "In this work we measure… excursions are caused by the spectral diffusion…" | A-01, B-01, D-02, D-03, D-05 |
| Conclusion 3 onward: "Characterizing and mitigating… / further exploration…" | outlook; E-01 |

## Reading list

[14], [21], [17], [47], and [24].
