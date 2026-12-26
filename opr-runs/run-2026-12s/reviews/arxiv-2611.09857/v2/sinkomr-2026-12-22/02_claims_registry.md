# Phase 2: Claims registry

## Group A: Sample, instrument, calibration and statistics

### A-01
- **Text (verbatim):** "We first characterize the electronic structure of our Bi2212 samples using conventional ARPES. ... Overall, the measured spectra reproduces the expected Fermi-surface of optimally doped Bi-2212"
- **Location:** Results, p.2-3, Fig. 2b
- **Type:** observation
- **Tier:** 1, routine characterization
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **References cited for it:** [30]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-02
- **Text (verbatim):** "Our purpose-built 2e-ARPES setup combines a high-flux, 525-kHz XUV source with better than 15-meV energy resolution"
- **Location:** Introduction, p.2; Methods and [29]
- **Type:** method
- **Tier:** 2, instrument performance that the width results depend on
- **Headline:** no
- **Evidence offered in the paper:** asserted; points to Methods and [29]
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-16

### A-03
- **Text (verbatim):** "We determine the photoelectron kinetic energy corresponding to the Fermi level by analyzing the Fermi–Dirac cutoff across this nodal Fermi edge on both detectors. This calibration establishes the Fermi-level reference, relative to which E1 and E2 are defined"
- **Location:** Results, p.3; Methods
- **Type:** method
- **Tier:** 2, fixes the position of the headline peak
- **Headline:** no
- **Evidence offered in the paper:** described; no calibration data for the 2e energy zero
- **References cited for it:** [7], [31]
- **Supplementary material:** partly needed; Fig. S1 available
- **Checklist items:** P-3, P-16

### A-04
- **Text (verbatim):** "Because electrons from different pulses cannot originate from the same microscopic emission event, this provides a direct estimate of the uncorrelated background."
- **Location:** Methods, p.6; SI III.A and III.C
- **Type:** method
- **Tier:** 1, standard coincidence practice
- **Headline:** no
- **Evidence offered in the paper:** Figs. S2, S5; reduced chi-squared 0.891
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11

### A-05
- **Text (verbatim):** "The background exhibits no discernible structure beyond statistical counting fluctuations."
- **Location:** SI III.A, p.12, Fig. S3
- **Type:** observation
- **Tier:** 1, routine check
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### A-06
- **Text (verbatim):** "The data are analyzed using the normalized correlation measure P (2) , which quantifies the relative intensity of true coincidence events after subtraction of the uncorrelated background"
- **Location:** Results, p.3; Eq. (2)
- **Type:** method
- **Tier:** 2, every width and peak is read from this statistic
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2)
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### A-07
- **Text (verbatim):** "The features analyzed in this work correspond to a positive excess of same-pulse coincidences before the difference is squared."
- **Location:** Methods, p.6
- **Type:** observation
- **Tier:** 2, the sign carries the physical meaning of the peak
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-08
- **Text (verbatim):** "Shaded regions around the curves represent the 68% confidence interval calculated from bootstrap resampling"
- **Location:** Fig. 3 caption, p.3; SI III.E
- **Type:** method
- **Tier:** 1, standard resampling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; SI III.E
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-09
- **Text (verbatim):** "The calculations illustrate the advantage of increasing the repetition rate while maintaining a fixed average photon flux."
- **Location:** SI III.B, p.14, Fig. S4
- **Type:** model
- **Tier:** 1, elementary counting statistics
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (14)-(20), Fig. S4
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group B: Zero-energy peak, pair momentum and temperature on/off

### B-01
- **Text (verbatim):** "Figure 3a reveals a striking feature at 8.5 K, with a sharp, well-defined peak in the two-electron energy distribution. The peak is centered at E1 = E2 = 0"
- **Location:** Results, p.3, Fig. 3a,c
- **Type:** observation
- **Tier:** 3, first report of a condensate peak
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a, 3c
- **Depends on:** A-03, A-06, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-12

### B-02
- **Text (verbatim):** "with intensity concentrated along the diagonal E− = E1 − E2 = 0."
- **Location:** Results, p.3, Fig. 3a
- **Type:** observation
- **Tier:** 1, description of a map
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "A pronounced maximum is observed at K = 0, indicating that the dominant contribution to the correlated signal arises from electron pairs with zero pair momentum"
- **Location:** Results, p.4, Fig. 3d
- **Type:** observation
- **Tier:** 3, momentum-resolved pair signal, abstract claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d
- **References cited for it:** [20], [33]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### B-04
- **Text (verbatim):** "At least for optimal doping, no signature of a pair-density wave, corresponding to a peak at non-zero K [33], is observed [34]."
- **Location:** Results, p.4
- **Type:** observation
- **Tier:** 2, a null result on a debated order
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **References cited for it:** [33], [34]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-05
- **Text (verbatim):** "measurements performed at 200 K (Fig.3b) show a pronounced suppression of the correlated signal and no discernible peak is observed at zero binding energy"
- **Location:** Results, p.3, Fig. 3b,c; abstract "disappears in the normal state"
- **Type:** observation
- **Tier:** 3, the on/off control behind the headline
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b, 3c
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-11

### B-06
- **Text (verbatim):** "The presence of a zero-energy peak in P (2) (E1 , E2 ) below Tc is a clear signature of Cooper-pair photoemission from the superconducting condensate"
- **Location:** Results, p.3; abstract
- **Type:** interpretation
- **Tier:** 3, the central claim of the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; theory [20], [33]
- **References cited for it:** [20], [33]
- **Depends on:** B-01, B-03, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8, P-15

## Group C: Temperature dependence of the widths

### C-01
- **Text (verbatim):** "the width along the relative-energy direction (anti-diagonal, Fig. 4(e)) increases substantially upon cooling"
- **Location:** Results, p.4, Fig. 4e,f; abstract
- **Type:** observation
- **Tier:** 3, unexpected result carrying the second half of the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a-c, 4e, 4f
- **Depends on:** B-01, A-02, A-06
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7, P-11, P-13

### C-02
- **Text (verbatim):** "whereas the width along the total-energy direction (diagonal, Fig. 4(d)) remains nearly unchanged."
- **Location:** Results, p.4, Fig. 4d; abstract
- **Type:** observation
- **Tier:** 2, needed for the contrast the paper interprets
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4d; no numbers
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### C-03
- **Text (verbatim):** "a relative-energy full width at half maximum that increases from approximately 12 meV at 70 K to 23 meV at 8.5 K, as shown in Fig. 4(f)."
- **Location:** Results, p.4
- **Type:** quantity
- **Tier:** 2, key number
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4f
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Interpretation, models and theory

### D-01
- **Text (verbatim):** "This anomalous behavior cannot be explained by instrumental resolution, static disorder or thermal broadening"
- **Location:** Abstract; Results p.4-5
- **Type:** interpretation
- **Tier:** 3, excludes the ordinary explanations
- **Headline:** yes
- **Evidence offered in the paper:** argument from temperature trend; no disorder analysis
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-13

### D-02
- **Text (verbatim):** "instead points to scattering processes involving collective excitations of the superconductor."
- **Location:** Abstract; Results p.5
- **Type:** interpretation
- **Tier:** 3, many-body mechanism claimed from the widths
- **Headline:** yes
- **Evidence offered in the paper:** argument; SI IV, V
- **References cited for it:** [35]-[37]
- **Depends on:** C-01, C-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### D-03
- **Text (verbatim):** "Such scattering processes transfer energy and momentum between the first photoelectron and the electronic system, thus naturally explaining the relative difference in two photo-electrons’ energies."
- **Location:** Results, p.5; SI IV
- **Type:** model
- **Tier:** 2, proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** SI IV, Fig. S6 (diagrams only)
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-04
- **Text (verbatim):** "each outgoing electron subsequently interacts with collective excitations present in the superconducting state of the material ... broadening the measured distribution of the energy difference between the electrons."
- **Location:** Results, p.5; SI V, Eqs. (35)-(40)
- **Type:** model
- **Tier:** 2, proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** SI V
- **References cited for it:** [38]-[40]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-05
- **Text (verbatim):** "As the condensate amplitude strengthens on cooling, it can overcome the suppression of the thermal excitation of these modes, producing the larger anti-diagonal linewidth observed at low temperature."
- **Location:** Results, p.5
- **Type:** interpretation
- **Tier:** 2, explains the sign of the trend
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-06
- **Text (verbatim):** "the simulated condensate contribution from electrons emitted from paired states near the Fermi surface produces a pronounced peak centered at E1 = E2 = 0"
- **Location:** Introduction, p.2; Fig. 1b; SI I
- **Type:** model
- **Tier:** 2, theory expectation for the headline peak
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, SI Eqs. (1)-(5)
- **References cited for it:** [20], [33]
- **Supplementary material:** partly needed; SI I available
- **Checklist items:** P-6

### D-07
- **Text (verbatim):** "in double photoemission the photon removes both electrons from a Cooper pair simultaneously which does not break the Cooper pair and thus does not cost any binding energy"
- **Location:** Results, p.4
- **Type:** interpretation
- **Tier:** 1, textbook-level energy argument, loosely worded
- **Headline:** no
- **Evidence offered in the paper:** asserted; theory refs
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-08
- **Text (verbatim):** "resolving the energies of both electrons could provide access to the interactions and excitations of the material that influence the pair-emission process [10]."
- **Location:** Introduction, p.1-2
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation [10]
- **References cited for it:** [10]
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group E: Significance

### E-01
- **Text (verbatim):** "Our results establish 2e-ARPES as a probe of both Cooper-pair emission"
- **Location:** Abstract; conclusion p.5
- **Type:** significance
- **Tier:** 3, claims a new probe
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4
- **Depends on:** B-01, B-03, B-05, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-02
- **Text (verbatim):** "Our results establish 2e-ARPES as a probe of ... the many-body dynamics of the superconducting state."
- **Location:** Abstract; conclusion p.5
- **Type:** significance
- **Tier:** 3, claims a new probe of dynamics
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** C-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "To our knowledge, this is the first momentum- and energy-resolved observation of Cooper-pair emission from a superconductor."
- **Location:** Introduction, p.2
- **Type:** significance
- **Tier:** 3, priority claim
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconductivity arises from Cooper pairing…" | background, no claim |
| Abstract 2: "Here we report the observation…" | B-06, E-03 |
| Abstract 3: "Below the superconducting transition…" | B-01, B-03, B-05, B-06 |
| Abstract 4: "Unexpectedly, the joint energy distribution…" | C-01, C-02 |
| Abstract 5: "This anomalous behavior cannot be explained…" | D-01, D-02 |
| Abstract 6: "Our results establish 2e-ARPES…" | E-01, E-02 |
| Conclusion p.5: "While determining the microscopic mechanism…" | D-03, D-04 |
| Conclusion p.5: "Both mechanisms illustrate…" | E-02 |
| Conclusion p.5: "The observation of a superconducting condensate-associated peak…" | E-01 |

## Phase 4 reading list

References 29, 20, 33 (high); 40, 10, 22 (claims rest on them).
