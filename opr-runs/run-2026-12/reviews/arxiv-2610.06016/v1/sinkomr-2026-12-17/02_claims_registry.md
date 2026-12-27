# Phase 2: Claims registry

Paper: arXiv:2610.06016v1, Pilch et al. Page numbers are PDF pages. Checklist item numbers (P-n) refer to `01_checklist_and_references.md`. The paper has no supplementary material, so every entry's supplementary line is "not needed".

## Group A: Sample, excitation and controls

### A-01
- **Text (verbatim):** "⟨100⟩-oriented silicon wafer with resistivity … and a thickness of 0.5 mm"
- **Location:** p. 1, last paragraph of the introduction
- **Type:** method
- **Tier:** 1, standard sample description
- **Headline:** no
- **Evidence offered in the paper:** stated; the dark trace in Fig. 1a is the only check
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-19

### A-02
- **Text (verbatim):** "the trace recorded without optical pump displays no THz third-harmonic oscillations, which confirms the high purity of the intrinsic silicon sample"
- **Location:** p. 2, Fig. 1a bottom trace
- **Type:** observation
- **Tier:** 1, a null control
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (no-pump trace); Fig. 3a (0.2 uJ/cm2 trace)
- **References cited for it:** [24-26]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### A-03
- **Text (verbatim):** "Since silicon has a direct band gap of 3.43 eV, electron-hole pairs across this gap cannot be directly excited by 1.55 eV photons through either linear absorption or second-order nonlinear …"
- **Location:** p. 1, last paragraph
- **Type:** model
- **Tier:** 1, textbook band-structure argument
- **Headline:** no
- **Evidence offered in the paper:** asserted (energy counting)
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-04
- **Text (verbatim):** "which corresponds to the lowest order nonzero nonlinearity since second-order nonlinear responses vanish due to inversion symmetry of silicon"
- **Location:** p. 1, introduction
- **Type:** model
- **Tier:** 1, symmetry argument for bulk silicon
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-05
- **Text (verbatim):** "no excitonic second-harmonic generation was measurable under the same conditions"
- **Location:** p. 3, left column
- **Type:** observation
- **Tier:** 1, a null result
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no trace, spectrum or detection limit shown)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

### A-06
- **Text (verbatim):** "which is consistent with the centrosymmetric structure of silicon and excludes substantial nonlinear effects due to symmetry breaking at the surfaces or field-induced symmetry breaking"
- **Location:** p. 3, left column
- **Type:** interpretation
- **Tier:** 2, an exclusion of an alternative
- **Headline:** no
- **Evidence offered in the paper:** the unreported SHG null (A-05)
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-07
- **Text (verbatim):** "The valence and conduction bands are characterized by nonparabolic dispersion relations, which is crucial for efficient nonlinear THz emission [18]."
- **Location:** Fig. 1 caption, p. 2
- **Type:** citation
- **Tier:** 1, established band-structure fact, with a claim about its role
- **Headline:** no
- **Evidence offered in the paper:** citation to a handbook volume [18]; no calculation
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group B: The two third-harmonic components and the drive-field dependence

### B-01
- **Text (verbatim):** "While the (3f)P traces shift in the time domain following the shifting optical pump with respect to the THz drive pulse, the (3f)E traces remain at the same position."
- **Location:** p. 2, Fig. 1a
- **Type:** observation
- **Tier:** 1, directly visible in the traces
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (t_pd = 20.0 to 309.5 ps)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### B-02
- **Text (verbatim):** "the excitonic third-harmonic emission can be distinguished from the plasma THG with a temporal separation even shorter than 8 ps"
- **Location:** p. 2, Fig. 1a (t_pd = 37.4 ps)
- **Type:** observation
- **Tier:** 1, directly visible
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, 37.4 ps trace
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### B-03
- **Text (verbatim):** "the two traces exhibit a rich set of distinctly different spectral characteristics"
- **Location:** p. 2, Fig. 1f
- **Type:** observation
- **Tier:** 1, a comparison of spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f (three spectra at one fluence, 74.6 uJ/cm2)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-17

### B-04
- **Text (verbatim):** "the plasma THG follows a linear dependence on the THz drive"
- **Location:** p. 3, Fig. 2b
- **Type:** observation
- **Tier:** 1, a fit over a factor of 9 in I_f
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (8 points)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19, P-20

### B-05
- **Text (verbatim):** "the excitonic THG exhibits a nearly perturbative cubic power-law dependence"
- **Location:** p. 3, Fig. 2b (exponent 2.9 +- 0.1)
- **Type:** quantity
- **Tier:** 1, a power-law fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (6 points, one at the noise floor); fit method not stated
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19, P-20, P-22, P-23

### B-06
- **Text (verbatim):** "The linear dependence of the plasma THG is attributed to the photoinduced change in the THz optical conductivity due to the photoexcitation of charge carriers …"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, a mechanism within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; the linear scaling in Fig. 2b
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### B-07
- **Text (verbatim):** "a nonperturbative nonlinear terahertz response"
- **Location:** Abstract 3; Conclusion, p. 4 ("characterized by a nonperturbative power-law THz field dependence")
- **Type:** interpretation
- **Tier:** 2, a classification of the nonlinear response
- **Headline:** no. Settled in Phase 3 (see block): the abstract lists it as one of three features, but the paper's central findings are the excitonic assignment and the density dependence, and this word describes the exponent that B-05 reports. It is a substantial conclusion.
- **Evidence offered in the paper:** Fig. 2b; text p. 3
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-15, P-23

### B-08
- **Text (verbatim):** "we observe a weak third-harmonic signal at negative pump-drive delays, see e.g. tpd = −357.5 ps in Fig. 1(a)"
- **Location:** p. 3, Fig. 1a
- **Type:** observation
- **Tier:** 1, directly visible
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a (one trace); no amplitude vs delay
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

## Group C: Dependence on pump fluence and the Mott picture

### C-01
- **Text (verbatim):** "The maximum excitonic THG is reached around Iop = 12.4 µJ/cm2, which is followed by a continuous decrease towards the highest fluences. In contrast, the plasma THG increases monotonically and tends to saturate above about Iop = 100 µJ/cm2."
- **Location:** p. 3 to p. 4, Fig. 3b
- **Type:** observation
- **Tier:** 2, the central empirical density dependence
- **Headline:** yes. Abstract 3, "a distinct dependence on charge density".
- **Evidence offered in the paper:** Fig. 3b (one scan, no error bars), Fig. 4
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-10, P-19, P-22

### C-02
- **Text (verbatim):** "at different pump-drive delays, the overall THz THG intensity exhibits evidently different dependence on the optical pump fluence"
- **Location:** p. 3 to p. 4, Fig. 4
- **Type:** observation
- **Tier:** 1, directly visible
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (three delays), Fig. 1c-e
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-03
- **Text (verbatim):** "we can estimate the photoexcited electron-hole pair density as n = 3.3 × 1016 cm−3"
- **Location:** p. 4 (with "n ≳ 3 × 1017 cm−3" at 120 µJ/cm2)
- **Type:** quantity
- **Tier:** 1, a standard estimate from fluence and absorption
- **Headline:** no
- **Evidence offered in the paper:** asserted; inputs not stated
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-16, P-26

### C-04
- **Text (verbatim):** "the theoretical Mott density of nMott = 4.4 × 1017 cm−3 at room temperature under thermal equilibrium is not much greater"
- **Location:** p. 4 (extrapolation of [31, 32])
- **Type:** comparison
- **Tier:** 2, a derived benchmark that the Mott interpretation leans on
- **Headline:** no
- **Evidence offered in the paper:** asserted; the extrapolation is not shown
- **References cited for it:** [31, 32]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-14

### C-05
- **Text (verbatim):** "Above a critical charge density, dissociation of excitons occurs due to screening mediated by the enhanced Coulomb interaction."
- **Location:** p. 4 ("Mott phase [17, 30]"); Conclusion: "featuring a Mott crossover behavior"
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes. Abstract 3 and the Conclusion rest on it.
- **Evidence offered in the paper:** Figs. 3b and 4; comparison with n_Mott
- **References cited for it:** [17], [30]
- **Depends on:** C-01, C-03, C-04, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-14, P-24

## Group D: Excitonic assignment, nonthermal character and formation dynamics

### D-01
- **Text (verbatim):** "These features allow us to assign the (3f)P and (3f)E traces as plasma and excitonic THG, respectively."
- **Location:** p. 2, right column
- **Type:** interpretation
- **Tier:** 3, transient bound excitons at room temperature in silicon against the thermal-instability argument the paper itself gives
- **Headline:** yes. The title and Abstract 2 rest on it.
- **Evidence offered in the paper:** drive-locked timing (Fig. 1a), spectra (Fig. 1f), drive-field exponents (Fig. 2b), fluence dependence (Figs. 3b, 4)
- **Depends on:** B-01, B-03, B-04, B-05, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-11, P-12, P-24, P-25, P-27

### D-02
- **Text (verbatim):** "we can identify the formation of transient excitonic states on the picosecond time scale in our high-resolution nonlinear spectroscopic measurements"
- **Location:** Abstract 2
- **Type:** interpretation
- **Tier:** 3, same reason as D-01
- **Headline:** yes
- **Evidence offered in the paper:** as D-01; Fig. 1a delays
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12, P-27

### D-03
- **Text (verbatim):** "picosecond nonthermal many-body charge dynamics in high-purity silicon at room temperature"
- **Location:** Abstract 1 and title; "far from thermal equilibrium", p. 4
- **Type:** interpretation
- **Tier:** 3, a claim about a non-equilibrium state, with no stated measurement of the carrier distribution
- **Headline:** yes
- **Evidence offered in the paper:** the argument that excitons cannot exist in thermal equilibrium at room temperature (p. 1, p. 4); no temperature or distribution is measured
- **Depends on:** D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-28

### D-04
- **Text (verbatim):** "the nonthermal many-body excitonic dynamics feature a characteristic time-dependent evolution"
- **Location:** Abstract 3; Fig. 1a, Fig. 4
- **Type:** observation
- **Tier:** 2, a time dependence within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a (eight delays, one fluence); Fig. 4 (three delays); no formation time or decay time is extracted
- **Depends on:** D-01, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-13, P-21

### D-05
- **Text (verbatim):** "This indicates that excitonic correlations are built up from the electron-hole plasma on a shorter time scale due to the Coulomb interaction which is sensitively probed in our nonlinear spectroscopy, while a fully bound electron-hole pair is formed at later stage which is manifested by the resonant absorption in linear THz probe spectroscopy [27]."
- **Location:** p. 3, left column (with "at least 50 ps" from [15])
- **Type:** interpretation
- **Tier:** 2, a statement about formation order backed by a comparison with a cryogenic linear measurement
- **Headline:** no
- **Evidence offered in the paper:** the appearance of (3f)_E for t_pd of about 30 ps and later (Fig. 1a); the comparison with [15]
- **References cited for it:** [15], [27]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-27, P-28

### D-06
- **Text (verbatim):** "while the nonlinear dependence of excitonic THG arises naturally from band nonparabolicity"
- **Location:** p. 3 to p. 4
- **Type:** interpretation
- **Tier:** 2, a mechanism within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; ref. [18] is a data handbook; no model
- **References cited for it:** [18]
- **Depends on:** D-01, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-23

### D-07
- **Text (verbatim):** "the observed slow dynamics may be most intuitively attributed to trapped carriers due to possible imperfection at the sample surface"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 1, a hedged attribution of a weak background
- **Headline:** no
- **Evidence offered in the paper:** asserted; refs. [19, 20, 29] on slow photocarrier dynamics
- **References cited for it:** [19, 20, 29]
- **Depends on:** B-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-26

## Group E: Context and significance

### E-01
- **Text (verbatim):** "The binding energy of excitons in silicon is about 14.7 meV [14], corresponding to a thermal energy of T = 170 K. Therefore, in thermal equilibrium, excitons in silicon are not stable at room temperature due to strong thermal fluctuations."
- **Location:** p. 1; Abstract 2
- **Type:** citation
- **Tier:** 1, textbook value and a qualitative conclusion
- **Headline:** no
- **Evidence offered in the paper:** [14]; the conversion is arithmetic
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-02
- **Text (verbatim):** "previous THz spectroscopic studies of excitonic dynamics in silicon were performed at liquid-helium temperatures where excitons are thermally stable"
- **Location:** p. 1
- **Type:** comparison
- **Tier:** 1, a statement about prior work
- **Headline:** no
- **Evidence offered in the paper:** citation [15-17]
- **References cited for it:** [15-17]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-03
- **Text (verbatim):** "The observation of the high-order nonlinear response allows us to sensitively track the formation or dissociation of excitons down to picosecond time scales."
- **Location:** p. 1; also p. 3 ("demonstrate the powerfulness of our time-resolved high-harmonic generation spectroscopy")
- **Type:** significance
- **Tier:** 2, a methodological claim for a new probe
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1 to 4, through D-01
- **Depends on:** D-01, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12, P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report time-resolved optical pump-terahertz third-harmonic generation spectroscopy of picosecond nonthermal..." | A-01, A-02, B-01, D-03 |
| Abstract 2: "Although in thermal equilibrium excitons in silicon are unstable..." | E-01, A-03, D-02, D-01 |
| Abstract 3: "In contrast to unbound electron-hole pairs, the nonthermal many-body excitonic dynamics feature..." | D-04, C-01, C-05, B-07, B-05 |
| Conclusion 1: "In conclusion, by using time-resolved optical pump THz third-harmonic generation spectroscopy, we have investigated..." | D-01, D-03 |
| Conclusion 2: "We have shown that under the drive of an intense narrowband THz pulse, both the plasma and excitonic dynamics lead to..." | B-01, B-03, D-01 |
| Conclusion 3: "For plasma, this corresponds to a broadband radiation dominated by a linear THz field dependence..." | B-03, B-04, B-06 |
| Conclusion 4: "In contrast, the driven excitonic third-harmonic emission is narrowband and characterized by a nonperturbative power-law THz field dependence." | B-03, B-05, B-07 |
| Conclusion 5: "Moreover, with increasing charge-carrier density the plasma emission increases monotonically, while the excitonic third-harmonic generation exhibits a maximum at a critical density..." | C-01, C-02, C-05, C-04 |
| Intro, p. 1: "In this work, by using a different spectroscopic technique that goes beyond the linear response..." | E-03, A-04 |
| Intro, p. 1: "Hence, previous THz spectroscopic studies..." | E-02 |
| p. 3: "In addition, we observe a weak third-harmonic signal at negative pump-drive delays" | B-08, D-07 |

## Reading list for Phase 4

High priority in Phase 1: [22], [17], [31], [15]. Main outside support for a headline claim: [16] (the only source on carrier thermalization, which bears on D-03 and D-05) is added. [31] is reachable at abstract level only; [15] at abstract level only.
