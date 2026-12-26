# Phase 2: Claims registry

## Group A: Detectors and observations

### A-01
- **Text (verbatim):** "NaIce2 is a (30 × 30 × 20) mm3 pure NaI crystal, produced by the Hilger company and glued to a CdWO4 crystal carrier"
- **Location:** Sec. 2, p.3; Table 1, p.4
- **Type:** method
- **Tier:** 1, detector description
- **Headline:** no
- **Evidence offered in the paper:** Table 1 (EpoTek 301-2)
- **References cited for it:** [16]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-02
- **Text (verbatim):** "NaIce6 is a (30 × 30 × 20) mm3 pure NaI crystal"
- **Location:** Sec. 2, p.3
- **Type:** method
- **Tier:** 1, detector description
- **Headline:** no
- **Evidence offered in the paper:** text; Table 1
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-03
- **Text (verbatim):** "The general pulse shape model in [18] did not fit the NaI composite detector pulse shape."
- **Location:** Sec. 3, p.3–4
- **Type:** citation
- **Tier:** 2, motivating observation from earlier work
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [16], [18]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### A-04
- **Text (verbatim):** "When the COSINUS composite detector was paired with a light detector [...] the expected identification of the nuclear recoil events was not possible, as no quenched bands were observed."
- **Location:** Sec. 3, p.4; Abstract
- **Type:** observation
- **Tier:** 2, observation that motivates the work
- **Headline:** no
- **Evidence offered in the paper:** asserted; no figure or data
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-7

### A-05
- **Text (verbatim):** "the carriers are opaque to the scintillation light of the NaI absorber"
- **Location:** Sec. 3, p.4–5
- **Type:** citation
- **Tier:** 1, textbook optics with a plotted curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [24]–[29]
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group B: Pulse-shape model

### B-01
- **Text (verbatim):** "we present the system of differential equations which extends the model in [18] to include the coupling of the absorber and the sensor to the carrier"
- **Location:** Sec. 4, p.5; Eq. 4.1, Fig. 4
- **Type:** model
- **Tier:** 1, linear thermal network
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 4.1–4.2, Fig. 4
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-02
- **Text (verbatim):** "Δ𝑇e (𝑡) = [...] Eq. (4.11) is describing the TES temperature variation in the phonon channel"
- **Location:** Sec. 4, p.8–9; Eqs. 4.11–4.12
- **Type:** model
- **Tier:** 1, eigenmode solution of a linear system
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 4.7–4.14
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-03
- **Text (verbatim):** "The system reduces to the two component original model [...] if the absorber, thus also its couplings, and 𝑃ℓ , are removed"
- **Location:** Sec. 4, p.7
- **Type:** model
- **Tier:** 1, limit check
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [18]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-04
- **Text (verbatim):** "We report the original pulse shape model by Pröbst et al. [18]."
- **Location:** App. A, p.16–17
- **Type:** citation
- **Tier:** 1, reproduction of a published model
- **Headline:** no
- **Evidence offered in the paper:** Eqs. A.1–A.10
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-05
- **Text (verbatim):** "The solution in Eq. (4.13) contains additional thermal components which play the role of the empirical second thermal component which was introduced in [16], hence it can explain the first observation"
- **Location:** Sec. 4.1, p.9
- **Type:** interpretation
- **Tier:** 2, explanation within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 4.13
- **References cited for it:** [16]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-15

### B-06
- **Text (verbatim):** "Such second thermal component is predicted by the new model also if 100% transmittance of the scintillation light from the carrier is assumed"
- **Location:** Sec. 4.1, p.9
- **Type:** model
- **Tier:** 1, property of the equations
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4.11 with Pℓ = 0
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-07
- **Text (verbatim):** "In this regime, the 𝐿𝑌 becomes approximately independent of the amount of scintillation light and thus of particle type."
- **Location:** Sec. 4.1, p.10; Eqs. 4.18–4.19
- **Type:** model
- **Tier:** 1, algebra
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 4.15–4.19
- **Supplementary material:** not needed
- **Checklist items:** P-11

### B-08
- **Text (verbatim):** "even for S ≪ 1, the light-induced component can dominate the phonon channel amplitude if its time scale is sufficiently shorter"
- **Location:** Sec. 4.1, p.10; Eq. 4.21
- **Type:** model
- **Tier:** 1, ratio of source terms
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 4.20–4.21
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group C: Fit results and phonon physics

### C-01
- **Text (verbatim):** "With this parameterization, we can still recover the non-thermal collection efficiencies 𝜂, 𝜀, and 𝜉, the scintillation fraction S, as well as the non-thermal relaxation times in the individual detector components."
- **Location:** Sec. 5, p.11
- **Type:** method
- **Tier:** 2, inverse problem with 13 parameters
- **Headline:** no
- **Evidence offered in the paper:** Table 2; Tables 3–4
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6, P-16

### C-02
- **Text (verbatim):** "The results of the pulse shape fits demonstrate that the approximation in Eq. (4.19) is justified, i.e. the phonon signal is dominated by scintillation light absorption in the carrier."
- **Location:** Sec. 5, p.12
- **Type:** interpretation
- **Tier:** 2, central interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Table 3, Fig. 6
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-03
- **Text (verbatim):** "the non-thermal decay time 𝜏n′ is very long for all detectors."
- **Location:** Sec. 5, p.12–13; Table 3
- **Type:** quantity
- **Tier:** 2, fitted time constant far from earlier values
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-14

### C-04
- **Text (verbatim):** "In contrast, 𝜏film is significantly larger than the corresponding carrier time constants. Hence, the collection and thermalization of non-thermal phonons in the TES film is inefficient."
- **Location:** Sec. 5, p.13
- **Type:** interpretation
- **Tier:** 2, phonon-transport inference
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-05
- **Text (verbatim):** "In particular, 𝜏cℓ and 𝜏ℓfilm are about five orders of magnitude shorter than the corresponding time constants for the phonon population originating from energy depositions in the absorber."
- **Location:** Sec. 5, p.13
- **Type:** comparison
- **Tier:** 2, large claimed separation
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-06
- **Text (verbatim):** "the corresponding collection efficiency at the carrier-TES interface, 𝜉, is of the same order as 𝜀"
- **Location:** Sec. 5, p.13
- **Type:** comparison
- **Tier:** 2, comparison of fitted efficiencies
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-07
- **Text (verbatim):** "It provides a clear indication that the non-thermal phonon decay dynamics are strongly frequency dependent as theoretically expected [32]"
- **Location:** Sec. 5, p.13
- **Type:** interpretation
- **Tier:** 2, physical mechanism inferred from fit
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **References cited for it:** [32]
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-18

### C-08
- **Text (verbatim):** "The inferred S is nearly an order of magnitude smaller for NaIce6 than for NaIce2."
- **Location:** Sec. 5, p.13
- **Type:** quantity
- **Tier:** 2, fit-derived physical fraction
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-2

### C-09
- **Text (verbatim):** "This is consistent with the optical properties shown in Fig. 3: Al2O3 (the NaIce6 carrier) exhibits substantially higher transmission [...] and therefore absorbs less scintillation light."
- **Location:** Sec. 5, p.13
- **Type:** comparison
- **Tier:** 1, qualitative optics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Table 3
- **References cited for it:** [24], [25]
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-10
- **Text (verbatim):** "which is about a factor of 40 larger for NaIce2 than for NaIce6."
- **Location:** Sec. 5, p.13
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table 3
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-11
- **Text (verbatim):** "these parameters are the only ones that differ significantly between the two event classes, while the remaining parameters are compatible within uncertainties."
- **Location:** Sec. 5, p.11
- **Type:** observation
- **Tier:** 1, comparison of two fits
- **Headline:** no
- **Evidence offered in the paper:** Table 4
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group D: Particle discrimination

### D-01
- **Text (verbatim):** "neutron events exhibit smaller values, consistent with their reduced scintillation light output."
- **Location:** Sec. 5, p.15; Fig. 6a
- **Type:** observation
- **Tier:** 2, discrimination observable
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6a
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-17

### D-02
- **Text (verbatim):** "Fig. 6b shows that 𝐵𝐴max max scales with S."
- **Location:** Sec. 5, p.15; Fig. 6b,d
- **Type:** observation
- **Tier:** 1, relation between two fit outputs
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b, 6d
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-03
- **Text (verbatim):** "S itself does not exhibit such a clear separation between neutron and 𝑒 − /𝛾 events in this data set."
- **Location:** Sec. 5, p.15; Fig. 6b
- **Type:** observation
- **Tier:** 1, null observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-04
- **Text (verbatim):** "This pattern is consistent with the outlier being an 𝑒 − /𝛾 event among only neutron-induced events, which would imply that S can provide discrimination power"
- **Location:** Sec. 5, p.15; Fig. 6c–d
- **Type:** interpretation
- **Tier:** 2, discrimination inference from one event
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c–d
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12, P-17

### D-05
- **Text (verbatim):** "We observe that the light-to-phonon ratio 𝐵𝐴max max decreases with increasing Efit (Fig. 6c)."
- **Location:** Sec. 5, p.15
- **Type:** observation
- **Tier:** 2, trend in nine events
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c
- **References cited for it:** [33]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-13

## Group E: Abstract and conclusions

### E-01
- **Text (verbatim):** "we present a new pulse shape model which provides an explanation to these observations"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, headline summary
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 4–5
- **Depends on:** B-05, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### E-02
- **Text (verbatim):** "that laid the foundation for the development of the final COSINUS phonon detector design named remote TES (remoTES)."
- **Location:** Abstract; Sec. 1, p.2
- **Type:** significance
- **Tier:** 1, project history
- **Headline:** no
- **Evidence offered in the paper:** citation [19]
- **References cited for it:** [19]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-03
- **Text (verbatim):** "We demonstrate that the first COSINUS detector prototypes featured a phonon channel with signal enhancement by light absorption in the carrier"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, headline interpretation
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5–6
- **Depends on:** B-02, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-7

### E-04
- **Text (verbatim):** "This design offers for the first time the chance to use a single channel phonon detector for particle discrimination."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, priority claim
- **Headline:** no
- **Evidence offered in the paper:** none
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-17

### E-05
- **Text (verbatim):** "We present recent results using a novel pulse shape fitting method based on the Bayesian inference software package BAT.jl."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, software use
- **Headline:** no
- **Evidence offered in the paper:** Sec. 5
- **References cited for it:** [30], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-06
- **Text (verbatim):** "We showed that both can be explained by partial absorption of NaI scintillation light in the carrier crystal."
- **Location:** Sec. 6, p.15
- **Type:** interpretation
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 4–5
- **Depends on:** B-05, B-06, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-07
- **Text (verbatim):** "Bayesian fits to the data recorded with two detector modules validate the model and provide physically interpretable parameters, including phonon collection efficiencies and scintillation fractions."
- **Location:** Sec. 6, p.15–16
- **Type:** method
- **Tier:** 2, headline validation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Tables 3–4
- **Depends on:** C-01, C-03, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-15, P-16

### E-08
- **Text (verbatim):** "Together with the NTD-validated separation observed in NaIce6, this demonstrates that pulse shape fitting of the TES signal alone can provide particle discrimination."
- **Location:** Sec. 6, p.16
- **Type:** significance
- **Tier:** 2, headline conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** D-01, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-17

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "COSINUS has tested…" | A-01, A-02 |
| Abstract 2: "Measurements with the composite…" | A-03, A-04 |
| Abstract 3: "In this work we present…" | E-01, E-02 |
| Abstract 4: "We demonstrate…" | E-03 |
| Abstract 5: "This design offers…" | E-04 |
| Abstract 6: "We present recent results…" | E-05 |
| Sec. 6, 1: "We studied…" | A-03, A-04 |
| Sec. 6, 2: "We showed that both…" | E-06 |
| Sec. 6, 3: "The TES therefore measures…" | E-03, C-02 |
| Sec. 6, 4: "We extended the model…" | B-01 |
| Sec. 6, 5: "The resulting analytical solution…" | B-02, B-05 |
| Sec. 6, 6: "Bayesian fits…" | E-07 |
| Sec. 6, 7: "Fit-derived observables…" | D-01 |
| Sec. 6, 8: "In NaIce6…" | D-01 |
| Sec. 6, 9: "In NaIce2…" | D-04 |
| Sec. 6, 10: "Together with…" | E-08 |
| Sec. 6, 11–12: outlook "could therefore provide…", "Future work…" | E-08 |

## Reading list

[16], [19], [32], [33]; [22] for the light-yield method. Brought in by the review: 1711.01482 (second prototype), 2112.11688 (NaI scintillation timing), 1011.5415 (heat-only discrimination).
