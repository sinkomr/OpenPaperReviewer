# Phase 2: Claims registry

Page numbers are the printed pages of arXiv:2611.02820v1. Headline claims are those the title, abstract and conclusions depend on (the headline list of `00_extraction.md`, with the changes noted there). Claim texts are quoted from the PDF's text layer; a mathematical symbol or subscript that the text layer splits is quoted as it extracts.

## Group A: Samples, structure and background

### A-01
- **Text (verbatim):** "All peaks in the PXRD pattern are accounted for by the Fm3̄m model, suggesting the absence of any significant quantities of impurity phases."
- **Location:** Sec. 3.1, p. 4; Fig. 3a
- **Type:** interpretation
- **Tier:** 1, routine phase check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (Pawley fit of sample A); no other batch is shown
- **Checklist items:** P-15, P-19

### A-02
- **Text (verbatim):** "The unit cell parameters resulting from Pawley refinement in the Fm3̄m space group of the collected PXRD data for each batch of Co[Cr]2/3 varied only slightly between 10.545 Å and 10.560 Å, which is in accord with the values expected from a sample with high hydration [18]."
- **Location:** Sec. 3.1, p. 4
- **Type:** quantity
- **Tier:** 1, routine value
- **Headline:** no
- **Evidence offered in the paper:** values stated in the text (per-batch values not tabulated); Ref. 18
- **References cited for it:** [18]
- **Checklist items:** P-15, P-19

### A-03
- **Text (verbatim):** "The overall fit accounts for all peaks present in the diffraction pattern, with deviations in intensity originating from the approximations made."
- **Location:** Sec. 3.1, p. 4; Fig. 3b; Table 1
- **Type:** method
- **Tier:** 2, a model used to set the scale of the refined moments
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (fit with difference curve), Table 1 (R$_{wp}$ = 2.05)
- **Checklist items:** P-4, P-14, P-24, P-26

### A-04
- **Text (verbatim):** "We note that a broad diffuse feature was also observed near the (forbidden) (100) reflection position (shown in Fig. 3(c))"
- **Location:** Sec. 3.1, p. 4; Fig. 3c inset
- **Type:** observation
- **Tier:** 1, a plainly visible feature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c inset (one bank, 40 K)
- **Checklist items:** P-9, P-17

### A-05
- **Text (verbatim):** "implying the presence of vacancy correlations"
- **Location:** Sec. 3.3, p. 5–6 (full sentence: "…visit the observation of the broad feature at (100) implying the presence of vacancy correlations to ask whether we might expect these to influence the magnetic behaviour of the Co[Cr]2/3 sample")
- **Type:** interpretation
- **Tier:** 2, a structural interpretation on which the second half of the paper is built
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c inset; Refs. 24, 25, 27, 28, 43; no calculation of the scattering expected from the simulated configurations
- **References cited for it:** [24], [25], [27], [28], [43]
- **Depends on:** A-04
- **Checklist items:** P-7, P-30

### A-06
- **Text (verbatim):** "The diffuse scattering, characteristic of these correlations, is mostly hidden by the orientational averaging in powder diffraction, although it can appear as broad maxima centred at primitive superlattice positions [27, 28]."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, taken from other work
- **Headline:** no
- **Evidence offered in the paper:** Refs. 27, 28
- **References cited for it:** [27], [28]

### A-07
- **Text (verbatim):** "Long-range magnetic order is common in PBAs, owing to magnetic interactions between transition metal ions via bridging cyanide ligands in the structure."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, textbook-level background
- **Headline:** no
- **Evidence offered in the paper:** none in the abstract; Intro cites [16] ("many PBAs displaying magnetic transitions between 10–150 K")
- **References cited for it:** [16]

### A-08
- **Text (verbatim):** "often exhibit local and long-range departures from their cubic parent structure, influencing their functionality."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence in the abstract; Intro cites [9] for vacancies
- **References cited for it:** [9]

## Group B: SQUID magnetometry

### B-01
- **Text (verbatim):** "the Curie temperature, T C , was determined to be ∼28 K from the ZFC and FC data assuming high hydration, which is close to the ΘCW values of 32.8(2) K and 30.8(7) K using the ZFC and FC data respectively."
- **Location:** Sec. 3.2.1, p. 5; Fig. 4, Table 2
- **Type:** quantity
- **Tier:** 1, a routine value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, Table 2; criterion "temperature at which a discontinuity is observed in the gradient of the molar susceptibility"
- **Checklist items:** P-3, P-10, P-27

### B-02
- **Text (verbatim):** "The positive value of ΘCW implies the presence of dominant ferromagnetic interactions [45]."
- **Location:** Sec. 3.2.1, p. 5
- **Type:** interpretation
- **Tier:** 1, textbook
- **Headline:** no
- **Evidence offered in the paper:** Table 2, Fig. 4a
- **References cited for it:** [45]
- **Depends on:** B-01

### B-03
- **Text (verbatim):** "For the ZFC and FC data, f is close to 1, indicating that Co[Cr]2/3 is not frustrated."
- **Location:** Sec. 3.2.1, p. 5; Eq. (3)
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Eq. (3), Table 2, T$_C$ ≈ 28 K
- **References cited for it:** [46], [47]
- **Depends on:** B-01
- **Checklist items:** P-16

### B-04
- **Text (verbatim):** "providing supporting evidence that the PBA synthesised is the correct compound [18]."
- **Location:** Sec. 3.2.1, p. 5
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** T$_C$ and $\Theta_{CW}$ compared with Ref. 18; PXRD phase purity
- **References cited for it:** [18]
- **Depends on:** B-01, A-01

### B-05
- **Text (verbatim):** "chosen to reflect reported hydration values for the refined lattice parameter and in accord with peach appearance [18]"
- **Location:** Sec. 3.2.1, p. 4 (the assumption of 5 H2O)
- **Type:** method
- **Tier:** 1, assumption stated by the authors
- **Headline:** no
- **Evidence offered in the paper:** lattice parameter of the PXRD (A-02); colour; Ref. 18; no thermogravimetric or elemental analysis
- **References cited for it:** [18]
- **Depends on:** A-02
- **Checklist items:** P-3, P-4, P-15, P-27

## Group C: Neutron magnetic order and ordered moments

### C-01
- **Text (verbatim):** "The temperature-subtracted data (1.5 K − 40 K) show increased Bragg peak intensity at 1.5 K compared to 40 K, consistent with magnetic Bragg scattering (Fig. 5(b))."
- **Location:** Sec. 3.2.3, p. 5; Fig. 5b,c
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b (one bank, difference pattern), Fig. 5c (√I(200) vs T)
- **Checklist items:** P-6, P-8, P-9, P-18, P-23

### C-02
- **Text (verbatim):** "The absence of additional magnetic reflections that do not align with the nuclear unit cell indicates that the magnetic and nuclear unit cells are commensurate, supporting either ferromagnetic or ferrimagnetic order."
- **Location:** Sec. 3.2.3, p. 5; Fig. 5b
- **Type:** interpretation
- **Tier:** 1, a standard inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b (one bank shown; no statement of the d-range searched for extra peaks)
- **Depends on:** C-01

### C-03
- **Text (verbatim):** "The best fit was obtained using a magnetic unit cell with Co and Cr moments constrained parallel to the same lattice direction (Fig. 5(b)), supporting long-range ferromagnetic order."
- **Location:** Sec. 3.2.3, p. 5; Fig. 5b
- **Type:** model
- **Tier:** 2, a refinement result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b; no fit statistics for the alternatives
- **Depends on:** C-01, C-02
- **Checklist items:** P-7, P-24, P-25

### C-04
- **Text (verbatim):** "Here we report the magnetic structure of cobalt (II) hexacyanochromate, Co[Cr(CN)6 ]2/3 .zH2 O, determined using neutron powder diffraction."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 2, a new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Sec. 3.2.3, Fig. 5; limit stated on p. 5: "we do not have any direct sensitivity to the magnetisation direction; nor can we assign the relevant magnetic space group"
- **Depends on:** C-03
- **Checklist items:** P-13, P-24

### C-05
- **Text (verbatim):** "The values of µCo and µCr were refined to 2.70(3) µB and 3.13(4) µB respectively at 1.5 K"
- **Location:** Sec. 3.2.3, p. 5; Fig. 5c
- **Type:** quantity
- **Tier:** 2, quantity depending on a constrained nuclear model for its scale
- **Headline:** no
- **Evidence offered in the paper:** values stated; the scale from "a constrained Rietveld refinement" (Sec. 2.4)
- **Depends on:** C-03, A-03
- **Checklist items:** P-3, P-4, P-14, P-25, P-26

### C-06
- **Text (verbatim):** "which are close to the expected value of 3 µB for an ion with three unpaired spins at 0 K (neglecting possible impacts from covalency or unquenched orbital angular momentum)."
- **Location:** Sec. 3.2.3, p. 5
- **Type:** comparison
- **Tier:** 1, a routine comparison
- **Headline:** no
- **Evidence offered in the paper:** C-05
- **Depends on:** C-05

### C-07
- **Text (verbatim):** "The total moment for Co[Cr]2/3 of 4.79(5) µB closely matches the literature value of 4.7 µB [18]."
- **Location:** Sec. 3.2.3, p. 5
- **Type:** comparison
- **Tier:** 1, a routine comparison
- **Headline:** no
- **Evidence offered in the paper:** C-05; Ref. 18
- **References cited for it:** [18]
- **Depends on:** C-05
- **Checklist items:** P-16

### C-08
- **Text (verbatim):** "The T C value obtained from this approach was 26(1) K, which is in alignment with the T C recorded via SQUID magnetometry."
- **Location:** Sec. 3.2.3, p. 5; Fig. 5c
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c fit of M = α(1 − T/T$_C$)$^β$; β, α and range not given
- **Depends on:** C-03, B-01
- **Checklist items:** P-3, P-10

### C-09
- **Text (verbatim):** "This measurement provides evidence of long-range magnetic order in Co[Cr]2/3"
- **Location:** Sec. 4, p. 7 (full sentence continues "which has been absent in previous neutron diffraction work [25]"; that half is judged as C-10)
- **Type:** interpretation
- **Tier:** 2, a new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** C-01
- **Depends on:** C-01

### C-10
- **Text (verbatim):** "no magnetic Bragg peaks were observed [25]."
- **Location:** Sec. 1, p. 2 (full sentence: "Whilst Co[Cr]2/3, a ferromagnetic PBA with a Curie temperature of 28 K at high hydration, has previously been characterised at low temperature using neutron diffraction, no magnetic Bragg peaks were observed [25].")
- **Type:** citation
- **Tier:** 1, taken from other work
- **Headline:** no
- **Evidence offered in the paper:** Ref. 25
- **References cited for it:** [25]

### C-11
- **Text (verbatim):** "It has been suggested that the absence of magnetic Bragg intensity in the neutron diffraction patterns of Co[Cr]2/3 below its magnetic ordering temperature is related to diffuse scattering from disordered water and vacancies [25]."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, taken from other work
- **Headline:** no
- **Evidence offered in the paper:** Ref. 25
- **References cited for it:** [25]

### C-12
- **Text (verbatim):** "One such broad feature was observed for Cu0.49 Mn0.51 [Fe(CN)6 ]2/3 , but magnetic Bragg peaks were still visible at low temperature [24]."
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, taken from other work
- **Headline:** no
- **Evidence offered in the paper:** Ref. 24
- **References cited for it:** [24]

### C-13
- **Text (verbatim):** "The refined magnetic unit cell supports the presence of long-range ferromagnetic order, matching expectations from magnetometry measurements recorded in both this study and previous work [18, 29, 25, 20]."
- **Location:** Sec. 4, p. 7
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** C-03; Fig. 4; Refs. 18, 20, 25, 29
- **References cited for it:** [18], [29], [25], [20]
- **Depends on:** C-03, B-02

## Group D: Magnetostriction and proton conduction

### D-01
- **Text (verbatim):** "No meaningful variations in the unit cell parameter are observed with increasing temperature."
- **Location:** Sec. 3.2.2, p. 5; Fig. 5a
- **Type:** observation
- **Tier:** 2, the null result at the centre of the abstract
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a (15 temperatures, 1.5–40 K, error bars ≈ ± 0.0005 Å)
- **Checklist items:** P-10, P-22

### D-02
- **Text (verbatim):** "Fm3̄m was an appropriate space group at all recorded temperatures, indicating that there are no anisotropic changes to the unit cell."
- **Location:** Sec. 3.2.2, p. 5
- **Type:** interpretation
- **Tier:** 2, symmetry inference from a powder fit
- **Headline:** no
- **Evidence offered in the paper:** asserted; no lower-symmetry fit or peak-width analysis shown
- **Checklist items:** P-7, P-10

### D-03
- **Text (verbatim):** "Overall, this neutron experiment provides no evidence of magnetostriction which is in contrast to the study of V[Cr]2/3 [26]."
- **Location:** Sec. 3.2.2, p. 5; Abstract (similar)
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a; Ref. 26
- **References cited for it:** [26]
- **Depends on:** D-01, D-02, D-07

### D-04
- **Text (verbatim):** "We note that the degree of magnetostriction reported in [26] is two orders of magnitude greater than the resolution-limited uncertainty in our own measurements."
- **Location:** Sec. 3.2.2, p. 5
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a error bars; Ref. 26 (value not given in the paper)
- **References cited for it:** [26]
- **Depends on:** D-01
- **Checklist items:** P-3, P-16

### D-05
- **Text (verbatim):** "This suggests that the proposed mechanism of a change in unit cell volume at a magnetic ordering transition impacting proton conductivity [26] is not applicable to Co[Cr]2/3 ."
- **Location:** Sec. 4, p. 7 (Sec. 3.2.2, p. 5: "the evidence does not support the mechanism of magnetostriction influencing proton conductivity in Co[Cr]2/3")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** D-01 to D-03; no proton-conductivity measurement on this sample
- **References cited for it:** [26]
- **Depends on:** D-03
- **Checklist items:** P-7, P-12, P-13

### D-06
- **Text (verbatim):** "suggesting the ‘spin-ionic’ coupling behaviour may not be applicable to the wider hexacyanochromate PBA family."
- **Location:** Sec. 3.2.2, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** D-05 only
- **References cited for it:** [26]
- **Depends on:** D-05
- **Checklist items:** P-11, P-13

### D-07
- **Text (verbatim):** "The latter is reported to exhibit magnetostriction at its Curie temperature (313 K) accompanied by an increase in the activation energy for proton conductivity"
- **Location:** Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, taken from other work
- **Headline:** no
- **Evidence offered in the paper:** Ref. 26
- **References cited for it:** [26]

## Group E: Vacancy-correlation model set-up

### E-01
- **Text (verbatim):** "The A and logB values assigned to Co[Co]2/3 in Ref. 27 (1 and 0.25 respectively) were therefore assumed to reflect potential parameter values for Co[Cr]2/3 ."
- **Location:** Sec. 3.3.2, p. 7
- **Type:** method
- **Tier:** 2, the parameter choice on which the correlated-vacancy results rest
- **Headline:** no
- **Evidence offered in the paper:** Ref. 27; "Comparison of PBAs with a common P cation suggests that they have similar A values"; no data for Co[Cr] used
- **References cited for it:** [27]
- **Depends on:** A-05
- **Checklist items:** P-30

### E-02
- **Text (verbatim):** "The final configuration was recorded after a total of 360 × number of P sites moves, which was determined to be sufficient to reach equilibrium."
- **Location:** Sec. 2.5.1, p. 3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Checklist items:** P-2

### E-03
- **Text (verbatim):** "Second nearest neighbours and beyond are excluded from these simulations due to the greater through-bond distance between the magnetic sites [16]."
- **Location:** Sec. 2.5.2, p. 3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Ref. 16
- **References cited for it:** [16]

### E-04
- **Text (verbatim):** "All spins were approximated to share the same magnitude as this applies for the spin-only magnetic moments in Co[Cr]2/3 , where S = 23 for both CoII and CrIII ."
- **Location:** Sec. 2.5.2, p. 3
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** stated; consistent with the refined moments (C-05)

## Group F: Monte Carlo results

### F-01
- **Text (verbatim):** "On cooling, a magnetic ordering transition is observed; the transition temperature (T C ) is reduced for higher vacancy concentrations."
- **Location:** Sec. 3.3.1, p. 6; Fig. 6
- **Type:** model
- **Tier:** 1, expected behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (colour map)

### F-02
- **Text (verbatim):** "Increasing vacancy fractions leads to a linear decrease in average coordination number, so T C could also be expected to decrease linearly."
- **Location:** Sec. 3.3.1, p. 6
- **Type:** model
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** asserted; Ref. 16
- **References cited for it:** [16]
- **Checklist items:** P-16

### F-03
- **Text (verbatim):** "The site percolation threshold in this case is 0.136, which corresponds to a vacancy fraction of 0.864 [50]."
- **Location:** Sec. 3.3.1, p. 6
- **Type:** citation
- **Tier:** 1, a literature value
- **Headline:** no
- **Evidence offered in the paper:** Ref. 50
- **References cited for it:** [50]

### F-04
- **Text (verbatim):** "The lack of consideration of percolation in mean field theory accounts for the non-linear relationship between vacancy concentration and T C ."
- **Location:** Sec. 3.3.1, p. 6
- **Type:** interpretation
- **Tier:** 1, a side explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6; no mean-field curve is computed
- **Depends on:** F-01, F-03
- **Checklist items:** P-7, P-16

### F-05
- **Text (verbatim):** "There is essentially no difference between the random and correlated vacancies cases"
- **Location:** Sec. 3.3.2, p. 7; Fig. 7a,b
- **Type:** model
- **Tier:** 2, central simulation result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7a,b (A = 1, logB = 0.25, x$_{vac}$ = 1/3, 30 runs)
- **Depends on:** E-01
- **Checklist items:** P-20, P-21, P-28

### F-06
- **Text (verbatim):** "suggesting that vacancy distribution does not impact magnetic order for Co[Cr]2/3 ."
- **Location:** Sec. 3.3.2, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** F-05 only
- **Depends on:** F-05, A-05
- **Checklist items:** P-7, P-11

### F-07
- **Text (verbatim):** "For all values of A tested, the difference between the onset of magnetic order observed for random and correlated vacancies remains small, with the only notable differences seen near the transition (Fig. 7(c))."
- **Location:** Sec. 3.3.2, p. 7; Fig. 7c
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7c (A = 0.25–1.5 at logB = 0.25)
- **Depends on:** E-01
- **Checklist items:** P-20, P-28

### F-08
- **Text (verbatim):** "This suggests that magnetic ordering behaviour in PBAs at the transition may be impacted (if only extremely weakly) by the specific vacancy distribution and is therefore related to the PBA chemistry."
- **Location:** Sec. 3.3.2, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7c right panel; no T$_C$, no uncertainty
- **Depends on:** F-07
- **Checklist items:** P-20, P-28

### F-09
- **Text (verbatim):** "The robustness of behaviour we observe is likely due to the high connectivity of superexchange pathways through the lattice that persists whether or not vacancies are present."
- **Location:** Sec. 3.3.2, p. 7; Sec. 4, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument by coordination counts (each R coordinated to six P, connecting to at most 18 further R); no test
- **Depends on:** F-05
- **Checklist items:** P-7

### F-10
- **Text (verbatim):** "This model shows that magnetic ordering is robust to the extent and nature of vacancy correlations, with only minor effects noticeable in the critical region"
- **Location:** Abstract; Sec. 4 p. 7–8
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7; A varied at one logB; no logB variation shown; no T$_C$
- **Depends on:** F-05, F-07, E-01
- **Checklist items:** P-13, P-20, P-28

## Group G: Generalisation and significance

### G-01
- **Text (verbatim):** "suggesting that PBAs with the same composition but different vacancy correlations might be expected to show similar magnetic behaviour."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** F-10 only
- **Depends on:** F-10
- **Checklist items:** P-11, P-12, P-13

### G-02
- **Text (verbatim):** "Detailed characterisation of vacancy correlations may therefore be unnecessary when interpreting magnetism in PBAs, increasing confidence when comparing experimental magnetic data between PBAs sharing the same composition across literature."
- **Location:** Sec. 4, p. 8
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** F-10; Sec. 4 discussion of limits of the model
- **Depends on:** G-01, F-10
- **Checklist items:** P-11, P-12, P-13

### G-03
- **Text (verbatim):** "This conclusion should also apply to ferrimagnetic PBAs, in addition to ferromagnetic PBAs such as Co[Cr]2/3 ."
- **Location:** Sec. 4, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument that a first-neighbour model has the same connectivity for ferro and antiferro coupling; no simulation
- **Depends on:** F-10

### G-04
- **Text (verbatim):** "Overall, vacancy ordering changes the relative occupation of the two magnetic sublattices in [Gua]Mn1−x Fe2x/3 □ x/3 (HCOO)3 leading to the onset of ferrimagnetic order, whereas in PBAs vacancies are rearranged within a single magnetic sublattice, leaving the ground-state magnetisation unchanged."
- **Location:** Sec. 4, p. 8
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Refs. 53, 54; MC result F-05
- **References cited for it:** [53], [54]
- **Depends on:** F-05

### G-05
- **Text (verbatim):** "This situation contrasts with the strong dependence of mass transport on vacancy distributions [27], which may arise from differences in the connectivity of pore and magnetic-site networks."
- **Location:** Sec. 4, p. 8
- **Type:** interpretation
- **Tier:** 1, a hedged comparison
- **Headline:** no
- **Evidence offered in the paper:** Ref. 27; coordination argument
- **References cited for it:** [27]

### G-06
- **Text (verbatim):** "to our knowledge, the relationship between vacancy correlations and magnetism has not been explored."
- **Location:** Sec. 1, p. 2
- **Type:** significance
- **Tier:** 1, a hedged novelty statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Checklist items:** P-13

### G-07
- **Text (verbatim):** "any vacancy correlations present do not impact the observed magnetic behaviour."
- **Location:** Sec. 1, p. 2 (full sentence: "Our paper concludes that bulk ferromagnetism is observable via neutron diffraction for Co[Cr]2/3 and any vacancy correlations present do not impact the observed magnetic behaviour.")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** F-05, F-10; the experiments (NPD, SQUID) include one sample type and no comparison between samples with different vacancy correlations
- **Depends on:** F-10, A-05
- **Checklist items:** P-6, P-11, P-12, P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Prussian blue analogues (PBAs) are versatile…" | A-08 |
| Abstract 2: "Long-range magnetic order is common in PBAs…" | A-07 |
| Abstract 3: "Here we report the magnetic structure of cobalt (II) hexacyanochromate…" | C-04, C-01, C-03 |
| Abstract 4: "No evidence for magnetostriction at the magnetic ordering temperature…" | D-01, D-02, D-03 |
| Abstract 5: "Following experimental characterisation of the magnetic order of this PBA, we employ a simple Monte Carlo model…" | E-01, E-02, E-03, E-04 |
| Abstract 6: "This model shows that magnetic ordering is robust to the extent and nature of vacancy correlations…" | F-10, F-05, F-07, G-01 |
| Sec. 1 p. 2: "Whilst Co[Cr]2/3, a ferromagnetic PBA…, no magnetic Bragg peaks were observed [25]" | C-10 |
| Sec. 1 p. 2: "The latter is reported to exhibit magnetostriction at its Curie temperature…" | D-07 |
| Sec. 1 p. 2: "It has been suggested that the absence of magnetic Bragg intensity…" | C-11 |
| Sec. 1 p. 2: "The diffuse scattering, characteristic of these correlations… One such broad feature…" | A-06, C-12 |
| Sec. 1 p. 2: "…to our knowledge, the relationship between vacancy correlations and magnetism has not been explored." | G-06 |
| Sec. 1 p. 2: "In this study, we show that the emergence of bulk ferromagnetism… is indeed accompanied by magnetic Bragg scattering…" | C-01, C-03 |
| Sec. 1 p. 2–3: "…suggest that there is no significant variation in unit cell dimensions…" | D-01, D-02 |
| Sec. 1 p. 3: "We also introduce a simple Monte Carlo (MC) model… any changes to magnetic ordering are minimal, although small deviations are present close to the transition temperature." | F-10, F-07 |
| Sec. 1 p. 3: "Our paper concludes that bulk ferromagnetism is observable via neutron diffraction… and any vacancy correlations present do not impact the observed magnetic behaviour." | C-01, G-07 |
| Sec. 3.1: "All peaks in the PXRD pattern are accounted for…" ; "varied only slightly between 10.545 Å and 10.560 Å" ; "The overall fit accounts for all peaks…" ; "a broad diffuse feature was also observed near the (forbidden) (100)" | A-01, A-02, A-03, A-04 |
| Sec. 3.2.1: Curie–Weiss, T$_C$, f, identity, hydration choice | B-01 to B-05 |
| Sec. 3.2.2: "No meaningful variations…" ; "Overall, this neutron experiment provides no evidence of magnetostriction…" ; "two orders of magnitude…" ; "the evidence does not support the mechanism…" ; "'spin-ionic' coupling…" | D-01 to D-06 |
| Sec. 3.2.3: temperature-subtracted data; commensurate; best fit parallel; moments; total moment; T$_C$ = 26(1) K | C-01 to C-08 |
| Sec. 3.3 p. 5–6: "…the observation of the broad feature at (100) implying the presence of vacancy correlations…" | A-05 |
| Sec. 3.3.1: transition vs vacancy fraction; coordination; percolation | F-01 to F-04 |
| Sec. 3.3.2: A and logB assumed; no difference random vs correlated; A-dependence; robustness | E-01, F-05 to F-09 |
| Sec. 4: "First, there is no evidence of magnetostriction…" ; "This suggests that the proposed mechanism… is not applicable to Co[Cr]2/3." | D-03, D-05 |
| Sec. 4: "Second, magnetic Bragg scattering was observed… evidence of long-range magnetic order… absent in previous neutron diffraction work [25]." | C-01, C-09 |
| Sec. 4: "The refined magnetic unit cell supports the presence of long-range ferromagnetic order…" | C-03, C-13 |
| Sec. 4: "It is possible that magnetic Bragg peaks could have been present in the work by Bhatt et al." | C-09 (hedged possibility; not registered separately) |
| Sec. 4: "Overall, the MC results suggest that local vacancy distribution has no clear effect…" | F-10 |
| Sec. 4: "This conclusion should also apply to ferrimagnetic PBAs…" ; "The magnetic MC model considers only first-nearest-neighbour interactions…" | G-03 |
| Sec. 4: "Although correlated vacancy order appears to have limited impact…" ; "Overall, vacancy ordering changes the relative occupation…" | G-04 |
| Sec. 4: "The absence of any effect of vacancy distributions on magnetisation in the MC model suggests…" ; "Detailed characterisation of vacancy correlations may therefore be unnecessary…" | G-01, G-02 |
| Sec. 4: "This situation contrasts with the strong dependence of mass transport…" | G-05 |
| Sec. 4: "Whilst this simple MC model can describe PBAs demonstrating only one type of magnetic coupling, it does not accommodate more complex behaviour…" (a limit the paper states) | recorded in F-10, G-02 (limit applies) |

## Reading list for Phase 4

High priority from Phase 1 and main outside support of a headline claim:

- [25] Bhatt et al. 2013 (C-09, C-10, C-11, A-05; headline C-09)
- [26] Ohkoshi et al. 2010 (D-03, D-04, D-05, D-06, D-07; headlines D-03, D-05, D-06)
- [27] Simonov et al. 2020 (A-05, A-06, E-01, F-10; basis of the MC)
- [18] Ohkoshi et al. 2004 (B-04, B-05, C-07, A-02 numbers)

Also to be read, because a finding now depends on them: [50] Gawron 1991 (F-03), [24] Kumar et al. 2008 (C-12), [29] Sato et al. 2003 (E-03/G-02 limits; abstract was read in Phase 1), and [54] Bulled et al. 2024 (G-04; abstract only).
