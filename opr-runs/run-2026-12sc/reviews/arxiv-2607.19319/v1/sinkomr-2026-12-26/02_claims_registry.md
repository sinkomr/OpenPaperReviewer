# Phase 2: Claims registry

## Group A: Detector and calibration

### A-01
- **Text (verbatim):** "we extend this sensitivity down to a 13 meV threshold"
- **Location:** Sec. 1, p.3–4; title; abstract
- **Type:** quantity
- **Tier:** 2, a new detector benchmark
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2, salting simulation, FTS coverage
- **Depends on:** A-02, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "an average analysis efficiency of 65% is achieved at a pair-breaking energy deposit of 13 meV"
- **Location:** p.6; Fig. 2 top
- **Type:** quantity
- **Tier:** 1, a simulation result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 top, salting
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4

### A-03
- **Text (verbatim):** "this conservative assumption already yields the lowest energy threshold in a DM direct detection experiment to date."
- **Location:** p.6
- **Type:** comparison
- **Tier:** 2, a record claim
- **Headline:** no
- **Evidence offered in the paper:** comparison with [10]
- **References cited for it:** [10]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-04
- **Text (verbatim):** "The energy threshold is below 41 meV, which is the highest energy of a single phonon in Al [14]. This fact is suggestive of array sensitivity to single phonons within the inductor."
- **Location:** p.6
- **Type:** interpretation
- **Tier:** 1, hedged
- **Headline:** no
- **Evidence offered in the paper:** threshold, Fig. S1
- **References cited for it:** [14]
- **Depends on:** A-01
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "we estimate readout noise to be 2.8 ± 0.2 meV for photon energies above 7 meV"
- **Location:** p.6
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** salting simulation
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-06
- **Text (verbatim):** "The intrinsic resolutions at 25 and 55 µm are found to be 8.5 ± 1.0 meV and 5.8 ± 1.2 meV, respectively."
- **Location:** p.6, p.15
- **Type:** quantity
- **Tier:** 1, calibration value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 middle; Fig. 7 (pulse shape only)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### A-07
- **Text (verbatim):** "The energy dependence of the total resolution is modeled empirically as a square root sum of an unknown constant and a term linear to energy with an unknown coefficient."
- **Location:** p.6; Eq. 7
- **Type:** model
- **Tier:** 2, carries the limits down to threshold
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 middle, two points
- **Depends on:** A-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-08
- **Text (verbatim):** "the detector-intrinsic resolution in this regime is not Fano-limited but is dominated by an additional, as-yet-uncharacterized broadening."
- **Location:** p.17
- **Type:** interpretation
- **Tier:** 1, consistent with earlier work
- **Headline:** no
- **Evidence offered in the paper:** fitted σF against Fano floor
- **References cited for it:** [11]
- **Depends on:** A-06
- **Supplementary material:** not needed

### A-09
- **Text (verbatim):** "the frequency readout tone of every MKID was recalibrated to the point of highest responsivity, with no observed systematic drift and a maximum fractional frequency change of 3.4×10−7"
- **Location:** p.5
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted with a number
- **Supplementary material:** not needed

### A-10
- **Text (verbatim):** "we examined the average pulse shape of the surviving hits as a function of energy and find that it retains a clear physical pulse profile, well described by a smoothed, stepped exponential, down to 7"
- **Location:** p.14
- **Type:** method
- **Tier:** 1, routine validation
- **Headline:** no
- **Evidence offered in the paper:** asserted; "similar to Fig. 1e"
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Efficiency and signal model

### B-01
- **Text (verbatim):** "the efficiency with which the microlens couples incident power onto the absorber along with unquantified efficiencies in the system ηo = 0.46 ± 0.06 [11] also contribute to the total detection efficiency."
- **Location:** p.5–6
- **Type:** citation
- **Tier:** 2, a key number
- **Headline:** no
- **Evidence offered in the paper:** Ref. [11]
- **References cited for it:** [11]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "Multiplying all efficiencies shown in Fig. 2 (top), we calculate the total detection efficiency of hidden photon-induced photons ηtot , which ranges from 1 to 23% in the energy range considered."
- **Location:** p.6
- **Type:** quantity
- **Tier:** 2, carries the hidden-photon limits
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 top
- **Depends on:** A-02, B-01, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "Over this range, the relative uncertainty of total efficiency is δη = (18 ± 2)%."
- **Location:** p.6
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** component bands in Fig. 2
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-04
- **Text (verbatim):** "We choose a 0.35 mm offset, giving an expected geometric filling factor of 0.82 and with an uncertainty of 0.06."
- **Location:** p.11
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "The model reproduces the position and depth of the interference fringes across the band, validating its use for the on-substrate anti-reflection coating transmittance ηc ."
- **Location:** Fig. 6 caption
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [26], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-06
- **Text (verbatim):** "Rγ,det (mγ ′ ) = 4 photons/hour ×"
- **Location:** Eq. 1, p.4
- **Type:** model
- **Tier:** 1, textbook formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-07
- **Text (verbatim):** "A detector at the geometric focus can therefore collect the converted photons from across the entire surface."
- **Location:** p.4
- **Type:** citation
- **Tier:** 1, established geometry
- **Headline:** no
- **Evidence offered in the paper:** Refs.
- **References cited for it:** [2], [16]
- **Supplementary material:** not needed

## Group C: Background and selection

### C-01
- **Text (verbatim):** "The off-focus channels show an agreement in the shape of signal-like hit spectra, with variation from 10% to 25% across the energy range of interest."
- **Location:** p.8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 band
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-02
- **Text (verbatim):** "a per-hour analysis finds the < 40 meV rate fluctuates well above Poisson expectation (Fano factor F ≈ 12), whereas the > 40 meV rate is consistent with constant."
- **Location:** p.8
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-03
- **Text (verbatim):** "these unlensed detectors record essentially only the photon background from outside the lens acceptance cone, disentangling it from the in-cone background measured by the lensed pixels."
- **Location:** p.5
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** collection-area argument
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-04
- **Text (verbatim):** "All the aforementioned data selection criteria are developed using the off-focus channels only, and the on-focus channels are blinded in the analysis [28]."
- **Location:** p.8
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** statement
- **References cited for it:** [28]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-05
- **Text (verbatim):** "We find that extending the window beyond 0.2 ms adds only coincident signal-like hits consistent with random Poisson pile-up rather than genuine substrate events"
- **Location:** p.14
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-06
- **Text (verbatim):** "ongoing studies already show that a different housing of the same array reduces the signal-like hit rate by ≈ 10×."
- **Location:** p.10
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Group D: Hidden-photon search

### D-01
- **Text (verbatim):** "After unblinding, we find no significant excess: the local discovery significance peaks at 1.33σ at 82 meV"
- **Location:** p.9; abstract
- **Type:** observation
- **Tier:** 1, a null result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-02
- **Text (verbatim):** "the on-focus spectra agree with the background model within its uncertainty (Fig. 3)."
- **Location:** p.9
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-03
- **Text (verbatim):** "setting the strongest constraints on the hidden photon kinetic mixing parameter χ over the mass range of 13–90 meV/c2"
- **Location:** abstract; p.9
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 left
- **References cited for it:** [10], [35], [36]
- **Depends on:** B-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-9

### D-04
- **Text (verbatim):** "reaching 1.5 × 10−12 at 50 meV/c2"
- **Location:** abstract; Fig. 4
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4, Eqs. 1, 8, 9
- **Depends on:** B-02, B-03, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-10

### D-05
- **Text (verbatim):** "We also advance the limit above 90 meV by more than 20× compared to existing terrestrial experiments [10]."
- **Location:** p.9
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [10]
- **Depends on:** B-02
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "This makes it the first terrestrial experiment with discovery potential to sub-keV hidden-photon DM, rather than one able to set only upper limits."
- **Location:** p.4
- **Type:** significance
- **Tier:** 2, a priority claim
- **Headline:** no
- **Evidence offered in the paper:** on/off-focus design
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-07
- **Text (verbatim):** "Within the range of sensitivity, the coverage of our statistics has been examined, and the coverage shows agreement, within statistical uncertainty at Ntoy = 1001, with the designed confidence level"
- **Location:** p.18
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; code [63]
- **Supplementary material:** not needed
- **Checklist items:** P-10

### D-08
- **Text (verbatim):** "The experimental design, with on- and off-focus pixels for the hidden photon search, allows for a data-driven background model, giving the experiment discovery potential."
- **Location:** abstract
- **Type:** method
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 3
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group E: Dark-matter scattering

### E-01
- **Text (verbatim):** "These data also yield among the first terrestrial limits on dark matter scattering off nuclei and electrons, down to 5 MeV/c2 and 20 keV/c2 , respectively."
- **Location:** abstract; Fig. 5
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** A-01, A-02, A-07, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### E-02
- **Text (verbatim):** "with a total exposure of 1.33 ng · day."
- **Location:** p.9
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-03
- **Text (verbatim):** "New parameter spaces below the overburden limits [42, 43] are excluded for electronic scattering with a light mediator and nuclear scattering with a heavy mediator"
- **Location:** p.11
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [42], [43]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### E-04
- **Text (verbatim):** "this work breaks the terrestrial record for the lowest mass searched, reaching 5 MeV (nuclear) and 20 keV (electronic), below its respective floors of 18 MeV and 30 keV."
- **Location:** p.11
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **References cited for it:** [10]
- **Depends on:** E-01, E-03
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "the optimal interval method enabled by the MKIDs' energy reconstruction capability sets a stronger limit by a factor up to 5 for certain DM mass range."
- **Location:** p.9–11
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "For a 30 meV threshold (the energy scale that dominates our limit) the two calculations agree to within a factor of two across our full mass range of interest"
- **Location:** p.13
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [56]
- **Supplementary material:** not needed

## Group F: Implications and outlook

### F-01
- **Text (verbatim):** "To our knowledge, this is the lowest-energy LEE spectrum measured to date, probing the excess at single-phonon energies (below Al's ∼ 41 meV maximum [14]) roughly an order of magnitude below the previous LEE reach [20]."
- **Location:** p.11
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [20]
- **Depends on:** A-01, A-10
- **Supplementary material:** not needed
- **Checklist items:** P-5

### F-02
- **Text (verbatim):** "The low threshold also enables future study of the low-energy excess limiting cryogenic detectors"
- **Location:** abstract
- **Type:** significance
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** A-01
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "as we project, will allow for a terahertz-scale QCD axion search with a magnetic field."
- **Location:** abstract; p.11; Fig. 4 right
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 right
- **References cited for it:** [47]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-04
- **Text (verbatim):** "this measurement accesses energies that are well below prior LEE characterizations [20], and is approaching the fundamental limit of pure-Al superconducting sensors"
- **Location:** p.4–5; Sec. S1
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1
- **References cited for it:** [14], [20]
- **Depends on:** A-01
- **Supplementary material:** partly needed, available

### F-05
- **Text (verbatim):** "should such DM interact with Standard Model (SM) particles, it would deposit typically tens of meV of energy under Standard Halo Model assumptions [6]."
- **Location:** p.2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [6]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Many well-motivated…" | F-05 |
| Abstract 2: "Here we report…" | A-01 |
| Abstract 3: "The experimental design…" | D-08 |
| Abstract 4: "A blind analysis…" | D-01, D-03, D-04, C-04 |
| Abstract 5: "These data also yield…" | E-01 |
| Abstract 6: "The low threshold also enables…" | F-02, F-03 |
| p.9: results paragraph | D-01 to D-05 |
| p.9–11: scattering paragraphs | E-01 to E-05 |
| p.10–11: projection and outlook | F-03, C-06, F-01 |

## Reading list

[11], [10], [36], [12], [43], [42], and, for the projection and rate formula, [47], [15], [45].
