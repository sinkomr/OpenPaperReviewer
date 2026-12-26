# Phase 2: Claims registry

## Group A: Devices, exposure and fluence

### A-01
- **Text (verbatim):** "Two nominally identical unirradiated devices were characterized over the same time interval and used as controls to provide a reference for measurement variability."
- **Location:** Sec. I, p. 2; Sec. II-B
- **Type:** method
- **Tier:** 1, standard design statement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4c,d, 5
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-20

### A-02
- **Text (verbatim):** "Using the experimental parameters gives an estimated local alpha-particle fluence of Φα = 1.27 × 10^12 alpha/cm^2 at the sample."
- **Location:** Sec. II-B, p. 3
- **Type:** quantity
- **Tier:** 2, dose and DPA scale with it
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1) and the fluence formula
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-5, P-17, P-24

### A-03
- **Text (verbatim):** "This approximation is not expected to materially affect the TID or DPA in the upstream NbN layer."
- **Location:** Sec. II-C, p. 4
- **Type:** method
- **Tier:** 1, routine modelling choice
- **Headline:** no
- **Evidence offered in the paper:** 4.513 MeV is the Geant4 mean surface energy; Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-25

## Group B: Radiation-transport simulation

### B-01
- **Text (verbatim):** "For the estimated fluence corresponding to the 200-hour 210Po exposure, the air-inclusive Geant4 calculation predicts an average ionizing dose of 8.49 Mrad in the active NbN layer"
- **Location:** Abstract; Sec. III-A; Sec. IV
- **Type:** model
- **Tier:** 2, standard transport calculation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a; 1.762 keV per alpha
- **References cited for it:** [35]-[37]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17, P-24, P-25

### B-02
- **Text (verbatim):** "a displacement-damage estimate of 5.67 × 10^-7 displacements per atom."
- **Location:** Abstract; Sec. III-A
- **Type:** model
- **Tier:** 1, NRT estimate, standard
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (2); NRT with Ed = 30 eV
- **References cited for it:** [41]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25

### B-03
- **Text (verbatim):** "Of this energy, the primary alpha-particle track contributes approximately 52.3%, while secondary electrons contribute the remaining 47.7%"
- **Location:** Sec. III-A, p. 5
- **Type:** model
- **Tier:** 1, simulation output
- **Headline:** no
- **Evidence offered in the paper:** text only
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-25

### B-04
- **Text (verbatim):** "we adopted an effective baseline displacement threshold energy of Ed = 30 eV and evaluated the sensitivity of the result over the range 20-35 eV."
- **Location:** Sec. II-C, p. 4
- **Type:** method
- **Tier:** 1, routine sensitivity check
- **Headline:** no
- **Evidence offered in the paper:** asserted; no result shown
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-25

### B-05
- **Text (verbatim):** "Both SRIM and Geant4 place the active NbN layer in the entrance region of the alpha-particle trajectory and predict that the displacement-damage maximum occurs deeper in the sapphire substrate near the alpha-particle end of range."
- **Location:** Sec. III-A, p. 5
- **Type:** model
- **Tier:** 1, textbook Bragg-peak behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **References cited for it:** [35]-[37]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-06
- **Text (verbatim):** "This result provides a microscopic explanation for the measured stability of the superconducting and photon-counting properties after irradiation."
- **Location:** Sec. III-A, p. 5
- **Type:** interpretation
- **Tier:** 2, links simulation to measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **References cited for it:** [34]
- **Depends on:** B-02, C-01, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

## Group C: Superconducting properties

### C-01
- **Text (verbatim):** "Measurements before and after irradiation show no systematic degradation of the superconducting transition, switching current, retrapping current"
- **Location:** Abstract; Sec. III-B; Sec. IV
- **Type:** observation
- **Tier:** 2, null result needing bounded sensitivity
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a-d
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12, P-20, P-21, P-23, P-28

### C-02
- **Text (verbatim):** "Although the irradiated devices show a small decrease in Tc after exposure, the change is comparable to the variability observed between devices and between repeated measurements."
- **Location:** Sec. III-B, p. 5
- **Type:** comparison
- **Tier:** 2, carries the Tc null
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-28

### C-03
- **Text (verbatim):** "Fig. 4(d) shows that the switching and retrapping currents remain within the range defined by the control devices."
- **Location:** Sec. III-B, p. 5
- **Type:** observation
- **Tier:** 1, read directly from data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-04
- **Text (verbatim):** "Representative current-voltage and normalized resistance-versus-temperature curves for an irradiated device are shown in Fig. 4(a,b), with no large change in the pre- and post-exposure characteristics."
- **Location:** Sec. III-B, p. 5
- **Type:** observation
- **Tier:** 1, direct plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group D: Photon and dark counting

### D-01
- **Text (verbatim):** "Fig. 5(a) shows nearly overlapping normalized photon-count curves before and after exposure, indicating preserved bias-dependent response."
- **Location:** Sec. III-C, p. 5
- **Type:** observation
- **Tier:** 2, main photon data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-26

### D-02
- **Text (verbatim):** "Fig. 5(b) shows no systematic post-irradiation increase in DCR."
- **Location:** Sec. III-C, p. 5
- **Type:** observation
- **Tier:** 1, direct plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21

### D-03
- **Text (verbatim):** "the slope of log10(DCR) versus bias current does not systematically increase"
- **Location:** Sec. III-C, p. 5
- **Type:** quantity
- **Tier:** 1, simple fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17, P-22

### D-04
- **Text (verbatim):** "the bias-current shifts ∆(Ib/Ic) at 20%, 50%, and 70% of the maximum photon-count response remain small"
- **Location:** Sec. III-C, p. 5
- **Type:** quantity
- **Tier:** 2, quantitative support for the photon null
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-17, P-18

### D-05
- **Text (verbatim):** "Irradiated-device changes remain within the range observed for controls."
- **Location:** Fig. 5 caption, p. 5
- **Type:** comparison
- **Tier:** 2, the control comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,d
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-21

### D-06
- **Text (verbatim):** "Measurements before and after irradiation show no systematic degradation of ... dark-count behavior"
- **Location:** Abstract; Sec. IV
- **Type:** observation
- **Tier:** 2, null result relative to controls
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b,c
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-20, P-21

### D-07
- **Text (verbatim):** "Measurements before and after irradiation show no systematic degradation of ... photon-count response."
- **Location:** Abstract; Sec. III-C; Sec. IV
- **Type:** observation
- **Tier:** 2, null result; efficiency is the key figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a,d
- **Depends on:** D-01, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12, P-26

### D-08
- **Text (verbatim):** "ranging from approximately −0.055 to 0.025."
- **Location:** Sec. III-C, p. 5
- **Type:** quantity
- **Tier:** 2, quantitative support for the photon null
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11, P-17, P-18

## Group E: Comparisons and implications

### E-01
- **Text (verbatim):** "These results indicate radiation resilience of thin-film NbN SNSPDs under a multi-Mrad alpha-particle exposure"
- **Location:** Abstract; Sec. IV
- **Type:** interpretation
- **Tier:** 2, rests on two devices and a null
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3-5
- **Depends on:** B-01, C-01, D-06, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-20, P-24, P-27

### E-02
- **Text (verbatim):** "and support their use in photon-counting systems for radiation environments."
- **Location:** Abstract; Sec. IV
- **Type:** significance
- **Tier:** 2, application claim
- **Headline:** yes
- **Evidence offered in the paper:** as E-01
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-27

### E-03
- **Text (verbatim):** "the corresponding silicon reference calculation gives a dose on the order of tens of Mrad(Si)"
- **Location:** Sec. III-D, p. 5
- **Type:** quantity
- **Tier:** 1, simple conversion
- **Headline:** no
- **Evidence offered in the paper:** asserted; no number given
- **References cited for it:** [42]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16

### E-04
- **Text (verbatim):** "those fluences are estimated to correspond to NbN ionizing doses of several hundred megarad, substantially exceeding the dose reached in the present study."
- **Location:** Sec. III-D, p. 5
- **Type:** quantity
- **Tier:** 2, used to corroborate the result
- **Headline:** no
- **Evidence offered in the paper:** asserted; neither fluences nor calculation given
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-17

### E-05
- **Text (verbatim):** "prior 30-keV He+ irradiation studies of related NbN SNSPDs, where selected irradiation conditions preserved or improved detector performance [28], [29]."
- **Location:** Sec. III-D, p. 5
- **Type:** citation
- **Tier:** 1, prior literature
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [28], [29]
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "neutron irradiation to a fluence of 10^23 m^-2, corresponding to an estimated displacement probability of 0.009 displacements per atom, reduced the film critical temperature by only 5-7%"
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [34]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "while leaving the critical-current density unchanged [34]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [34]
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "focused on semiconductor technologies, for which displacement damage often increases dark-count rates and requires mitigation by cooling or annealing [11]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [11]
- **Supplementary material:** not needed

### E-09
- **Text (verbatim):** "NbTiN superconducting nanowires can efficiently detect alpha and beta particles while exhibiting negligible response to gamma rays [32]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [32]
- **Supplementary material:** not needed

## Coverage

| Sentence | Claim ids |
|---|---|
| Abstract 1: "SNSPDs are attractive..." (motivation; radiation tolerance less established) | E-02 |
| Abstract 2: "Here we study NbN SNSPDs..." | A-01, B-01 |
| Abstract 3: "For the estimated fluence..." | A-02, B-01, B-02 |
| Abstract 4: "Measurements before and after..." | C-01, D-06, D-07 |
| Abstract 5: "These results indicate..." | E-01, E-02 |
| Conclusion: dose and DPA | B-01, B-02, B-05 |
| Conclusion: no degradation, comparable to controls | C-01, D-05, D-06, D-07 |
| Conclusion: tolerate multi-Mrad; radiation-resilient | E-01, E-02 |

## Reading list

[11], [28], [29], [32], [34], [40], [42].
