# Phase 2: Claims registry

## Group A: SNR model

### A-01
- **Text (verbatim):** "Var(g2 ) = g2 /(N · ⟨k⟩2 ),"
- **Location:** Sec. 2.2, Eq. 5 (also Eq. 13)
- **Type:** method
- **Tier:** 1, textbook photon statistics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 5, 13
- **References cited for it:** Jakeman 1971; Falus 2006
- **Supplementary material:** not needed
- **Checklist items:** P-21

### A-02
- **Text (verbatim):** "pulse-to-pulse intensity fluctuations can reduce the experimental SNR significantly."
- **Location:** Sec. 2.4
- **Type:** citation
- **Tier:** 1, established report
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** Cao 2020
- **Supplementary material:** not needed
- **Checklist items:** P-22

### A-03
- **Text (verbatim):** "This equation describes the SNR of multispeckle XPCS at pulsed, fluctuating sources."
- **Location:** Sec. 2.4, Eq. 21; Abstract
- **Type:** model
- **Tier:** 2, new closed form within standard theory
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 11–21, Fig. 7
- **References cited for it:** Cao 2020; Geloni 2010
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-22

### A-04
- **Text (verbatim):** "A numerical validation is shown in Appendix A."
- **Location:** Sec. 2.4; App. A, Fig. 7
- **Type:** method
- **Tier:** 2, sole test of the new factor
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-05
- **Text (verbatim):** "the variance expression becomes singular at CV = 1, while the corresponding SNR tends to zero as CV → 1."
- **Location:** Sec. 2.4
- **Type:** interpretation
- **Tier:** 2, limit of the new formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. 21
- **References cited for it:** Cao 2020
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-22

### A-06
- **Text (verbatim):** "temporal binning leads to a substantial improvement in SNR in this regime and reveals the non-uniform SNR across τ."
- **Location:** Sec. 2.5, Fig. 1c,d
- **Type:** model
- **Tier:** 1, counting of pairs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c,d
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Validation with sequential data

### B-01
- **Text (verbatim):** "The analytical model expressed in eq. 21 and 23 reproduces the experimentally observed SNR."
- **Location:** Sec. 2.5, Fig. 2a; Abstract
- **Type:** comparison
- **Tier:** 2, validation of the framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a, Table 1
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-21

### B-02
- **Text (verbatim):** "Due to the applied cross-correlation correction scheme for the AGIPD detector, the SNR calculation needs to be adapted by an additional factor:"
- **Location:** Sec. 2.5, Eq. 23
- **Type:** method
- **Tier:** 1, propagation of a difference
- **Headline:** no
- **Evidence offered in the paper:** Eq. 23, Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-20

### B-03
- **Text (verbatim):** "intensity fluctuations of the investigated operation mode are found to cause only a negligible reduction in SNR."
- **Location:** Abstract; Sec. 2.5; Sec. 4
- **Type:** quantity
- **Tier:** 2, new measurement for this mode
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b, Table 1
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

### B-04
- **Text (verbatim):** "an SNR > 100 can be reached in this case within 10 min of measurement time at a burst rate of 10 repetitions per second."
- **Location:** Sec. 2.5
- **Type:** quantity
- **Tier:** 1, read from data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group C: Dose-limited scaling

### C-01
- **Text (verbatim):** "Assuming a maximum tolerable dose Dmax , Eq. 25 implies that the admissible pulse intensity (and thus Φ̄0 ) decreases as Nfr increases."
- **Location:** Sec. 2.6, Eqs. 24–26
- **Type:** model
- **Tier:** 1, elementary
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 24–26
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-02
- **Text (verbatim):** "for a fixed maximum dose, acquiring fewer frames at higher per-pulse intensity yields a higher SNR than distributing the dose over a larger number of low-intensity frames."
- **Location:** Abstract; Sec. 2.6; Sec. 4
- **Type:** model
- **Tier:** 2, new application of standard scaling
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 21, 26, Fig. 3, Table 1
- **References cited for it:** Möller 2019, 2021
- **Depends on:** A-03, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-03
- **Text (verbatim):** "Irrespective of the specific sample, Figs. 3 a) and b) reveal that fewer frames acquired at higher per-pulse intensity outperform many low-intensity frames in terms of SNR."
- **Location:** Sec. 2.6
- **Type:** interpretation
- **Tier:** 2, generalisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** Reiser 2022
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-04
- **Text (verbatim):** "the two data points stemming from the normal bunch pattern follow the sketched scaling very well"
- **Location:** Sec. 3.2, Fig. 3a
- **Type:** comparison
- **Tier:** 2, test of the dose model
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3a, 5
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-05
- **Text (verbatim):** "the black data point obtained with the rolling pattern suggests that the scaling is somewhat less steep than indicated by the red constant-dose-constraint lines."
- **Location:** Sec. 3.2, Fig. 3a
- **Type:** interpretation
- **Tier:** 2, departure from model
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **References cited for it:** Reiser 2022; Timmermann 2023
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group D: Rolling pulse pattern

### D-01
- **Text (verbatim):** "offers the possibility to reduce the number of pulses per sample spot to Nf r = 3, without reducing the temporal range probed by g2 (q, τ )"
- **Location:** Sec. 3; App. C, Table 2
- **Type:** method
- **Tier:** 2, new pulse scheme
- **Headline:** no
- **Evidence offered in the paper:** Table 2, Figs. 4d, 6g
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-02
- **Text (verbatim):** "The onset of radiation damage can be seen by a decrease of correlation for higher intensities."
- **Location:** Fig. 4a caption
- **Type:** interpretation
- **Tier:** 2, attribution of a mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-19

### D-03
- **Text (verbatim):** "the threshold ⟨k⟩m is defined as the value at which g2 (⟨k⟩) decayed to 0.975 · g20 ."
- **Location:** Sec. 3.1, Eq. 27
- **Type:** method
- **Tier:** 2, sets which data are kept
- **Headline:** no
- **Evidence offered in the paper:** Eq. 27, Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12, P-13

### D-04
- **Text (verbatim):** "This procedure is repeated for all pulse-pairs and q-bins, which results in the correlation function displayed in Fig. 4 d)."
- **Location:** Sec. 3.1, Fig. 4d
- **Type:** observation
- **Tier:** 2, demonstration of the scheme
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **References cited for it:** Girelli 2025
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-14

### D-05
- **Text (verbatim):** "this correlation function is obtained with significantly higher single-frame intensities as studied using the conventional scheme"
- **Location:** Sec. 3.1
- **Type:** comparison
- **Tier:** 2, comparison with prior practice
- **Headline:** no
- **Evidence offered in the paper:** asserted; citations
- **References cited for it:** Girelli 2025; Dargasz 2026
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-06
- **Text (verbatim):** "the onset occurs at lower ⟨k̄⟩ for the later pulses (red) and at higher ⟨k̄⟩ for earlier (blue)"
- **Location:** Sec. 3.2, Fig. 5
- **Type:** observation
- **Tier:** 2, central measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** Lehmkühler 2020; Dallari 2021a
- **Supplementary material:** not needed
- **Checklist items:** P-19

### D-07
- **Text (verbatim):** "This scheme enables more than an order-of-magnitude increase in the accessible per-pulse intensity while maintaining equilibrium dynamics."
- **Location:** Abstract; Sec. 3.2, Fig. 5
- **Type:** quantity
- **Tier:** 2, new capability
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-15, P-19

### D-08
- **Text (verbatim):** "measurements with less pulses (Nf r = 100) reach consistently a higher SNR. This confirms the previous statement"
- **Location:** Sec. 3.2, Table 1
- **Type:** observation
- **Tier:** 2, experimental check of the scaling
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-09
- **Text (verbatim):** "The highest overall SN Rpp can be achieved using the rolling bunch pattern due to the higher attainable intensities"
- **Location:** Sec. 3.2, Table 1
- **Type:** comparison
- **Tier:** 2, measured comparison
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-10
- **Text (verbatim):** "the experimentally obtained SN Rpp reaches only 60 − 90% of the expected values."
- **Location:** Sec. 3.2, Table 1
- **Type:** quantity
- **Tier:** 2, reported shortfall
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-11
- **Text (verbatim):** "Potential contributions from increased beam position fluctuations in the rolling bunch pattern can be excluded, since the speckle contrast β obtained from the y-axis intercept"
- **Location:** Sec. 3.2
- **Type:** interpretation
- **Tier:** 2, exclusion of an explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,d,g, Table 1
- **Depends on:** D-10
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-20

### D-12
- **Text (verbatim):** "Intensity fluctuations can also be ruled out as the origin of the discrepancy, as they are already incorporated in the theoretical expectation value"
- **Location:** Sec. 3.2
- **Type:** interpretation
- **Tier:** 2, exclusion of an explanation
- **Headline:** no
- **Evidence offered in the paper:** Table 1
- **Depends on:** D-10
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-13
- **Text (verbatim):** "overall SNR per unit measurement time reaches close to that of the conventional sequential scheme in the present implementation."
- **Location:** Sec. 4; Sec. 3.2
- **Type:** comparison
- **Tier:** 2, practical verdict on the scheme
- **Headline:** yes
- **Evidence offered in the paper:** Table 1
- **Depends on:** D-09, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### D-14
- **Text (verbatim):** "the rolling pattern is particularly beneficial for weakly scattering samples for which detector-imposed intensity limits would otherwise make the experiment impossible."
- **Location:** Sec. 4
- **Type:** significance
- **Tier:** 2, forward-looking
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** C-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-15
- **Text (verbatim):** "The successful reconstruction of a full correlation function from acquisitions with varying delay times is additionally encouraging for future twin-bunch experiments"
- **Location:** Sec. 4
- **Type:** significance
- **Tier:** 1, modest outlook
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4d, 6g
- **Depends on:** D-04
- **Supplementary material:** not needed

## Group E: Outlook

### E-01
- **Text (verbatim):** "inserting a monochromator can reduce the SNR even if it increases the contrast of the correlation function."
- **Location:** Sec. 4
- **Type:** interpretation
- **Tier:** 2, design guidance
- **Headline:** no
- **Evidence offered in the paper:** Eq. 21
- **References cited for it:** Liu 2023; Cao 2020
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-22

### E-02
- **Text (verbatim):** "Such a source could provide an almost ideal platform for coherent scattering experiments in the future."
- **Location:** Sec. 4
- **Type:** significance
- **Tier:** 1, speculative outlook
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** Rauer 2026
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Burst-mode X-ray free-electron lasers…" | C-01 (dose limit), A-01 (photon statistics) |
| Abstract 2: "Here, we develop an analytical framework…" | A-03 |
| Abstract 3: "We combine this description with dose constraints…" | C-01, C-02 |
| Abstract 4: "The framework is validated…" | B-01, B-03 |
| Abstract 5: "We further introduce and experimentally demonstrate…" | D-01, D-04 |
| Abstract 6: "This scheme enables…" | D-07 |
| Abstract 7: "Our results provide practical guidelines…" | C-02, E-01, D-14 |
| Sec. 4: "This flexibility creates opportunities… This approach enabled substantially higher…" | D-07 |
| Sec. 4: "Since the SNR of individual pulse-pair estimates…" | D-09, D-13 |
| Sec. 4: "The additional experimental complexity… Conversely, the rolling pattern…" | D-14 |
| Sec. 4: "The successful reconstruction…" | D-15 |
| Sec. 4: "Additionally, we tested… The agreement…" | B-01 |
| Sec. 4: "The analysis shows that, for a fixed dose…" | C-02 |
| Sec. 4: "We further found…" | B-03 |
| Sec. 4: "The demonstrated dependence… Consequently… The developed framework…" | E-01 |
| Sec. 4: "Looking further ahead…" | E-02 |

## Reading list

Cao 2020, Falus 2006, Girelli 2025, Dargasz 2026, Leonau 2026, Reiser 2022, Lehmkühler 2020, Dallari 2021a, Hoshino 2026, Chèvremont 2026, Jakeman 1971, Geloni 2010, Rauer 2026.
