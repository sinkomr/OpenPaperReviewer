# Phase 2: Claims registry

Date: 2026-12-15. 53 claims in six groups. Quotations are from arXiv:2612.16445v1; line breaks and hyphenation introduced by the PDF layout are removed. Supplementary material is inside the supplied PDF; items referred to but absent are listed in `00_extraction.md` section 6.

## Group A: Films: structure and composition

### A-01
- **Text (verbatim):** "Only STA (00l) reflections alongside the STO (00l) substrate peaks are visible, confirming c-axis-oriented epitaxial growth without secondary impurity phases."
- **Location:** Sec. III.A, p. 3; Fig. 1(a)
- **Type:** observation
- **Tier:** 1, standard XRD phase check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a); Fig. S3
- **Supplementary material:** partly needed, available
- **Checklist items:** P-18

### A-02
- **Text (verbatim):** "Reciprocal space mapping (RSM) around the STO/STA (103) reflection [Fig. 1(e)] reveals that the film and substrate share an identical in-plane wavevector component (Qx), verifying coherent strain."
- **Location:** Sec. III.A, p. 4; Fig. 1(e); abstract ("coherently strained films")
- **Type:** observation
- **Tier:** 1, standard RSM reading
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(e); lattice constants 3.908 and 4.046 A; Fig. S4(a)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-18, P-20

### A-03
- **Text (verbatim):** "Because the in-plane lattice parameter of STO is smaller than that of bulk STA, the substrate imparts epitaxial compressive strain (ϵ = (as−a)/a × 100 ≈ −2.5%), resulting in an expanded out-of-plane lattice parameter."
- **Location:** Sec. III.A, p. 3
- **Type:** quantity
- **Tier:** 1, arithmetic from a quoted bulk constant
- **Headline:** no
- **Evidence offered in the paper:** bulk a = 4.007 A from [33]; c from Fig. S4(a)
- **References cited for it:** [33]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "Furthermore, c monotonically decreases as pO2 increases from 3 × 10−5 to 3 × 10−3 torr [Fig. S4(d)]"
- **Location:** Sec. III.A, p. 3; Fig. S4(d)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4(d)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-18

### A-05
- **Text (verbatim):** "or as Td decreases from 750 ◦C to 600 ◦C [Fig. S4(b)]"
- **Location:** Sec. III.A, p. 3 (same sentence as A-04); Fig. S4(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4(b)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-16, P-18

### A-06
- **Text (verbatim):** "reflecting improved crystallinity and stoichiometry at higher deposition temperatures and reduced oxygen pressures."
- **Location:** Sec. III.A, p. 3
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-04, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-07
- **Text (verbatim):** "indicating that the films remain fully strained below the critical thickness for relaxation ∼ 80 nm as demonstrated in earlier studies [30]."
- **Location:** Sec. III.A, p. 3
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4(a); [30]
- **References cited for it:** [30]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-14

### A-08
- **Text (verbatim):** "an exceptionally narrow full width at half maximum (FWHM) of 0.08◦, reflecting high crystalline quality and strong c-axis orientation comparable to best values in the literature [30]."
- **Location:** Sec. III.A, p. 3; Fig. 1(c,f)
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(c), Fig. 1(f), Fig. S4(c)
- **References cited for it:** [30]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-19

### A-09
- **Text (verbatim):** "Surface morphology examined via AFM and SEM reveals smooth, highly uniform films devoid of microstructural defects and pinholes, with homogeneous elemental distribution."
- **Location:** Sec. III.A, p. 4
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b) inset, Fig. S5 (AFM). No SEM image or elemental map is shown.
- **Supplementary material:** partly needed; SEM and elemental data not supplied
- **Checklist items:** P-10, P-18

### A-10
- **Text (verbatim):** "Survey spectra (shown in the Supplementary Material Section S4) confirm the presence of stoichiometric Sr, Ta, and O without extraneous secondary phases."
- **Location:** Sec. III.A, p. 4; Fig. S6(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6(a)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-17

### A-11
- **Text (verbatim):** "As summarized in Fig. 2(d), the Ta4+ fraction decreases monotonically with increasing oxygen partial pressure, demonstrating that pO2 effectively governs oxygen stoichiometry and valence oxidation."
- **Location:** Sec. III.A, p. 4; Fig. 2
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a-d)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-20

### A-12
- **Text (verbatim):** "Consequently, tuning the deposition oxygen pressure offers a precise method to control the Ta4+/Ta5+ ratio and modulate carrier density in STA thin films."
- **Location:** Sec. III.A, p. 4
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d) (Ta4+ fraction only); no carrier density vs pO2
- **Depends on:** A-11
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Zero-field transport

### B-01
- **Text (verbatim):** "Across all synthesized STA films, resistivity decreases monotonically with decreasing temperature down to 2 K, confirming metallic behavior (∂ρ/∂T > 0)."
- **Location:** Sec. III.B, p. 4; Fig. 3(a-c); also p. 6 "complete absence of any low-temperature resistivity upturns"
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a-c)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-02
- **Text (verbatim):** "As shown in Fig. 3(a), reducing pO2 drives a massive five-order-of-magnitude reduction in overall resistivity"
- **Location:** Sec. III.B, p. 4; Fig. 3(a) and its caption
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-03
- **Text (verbatim):** "increases by two orders of magnitude—from 31 to 3897—as pO2 is lowered."
- **Location:** Sec. III.B, p. 4; Fig. 3(a)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "Optimizing both parameters yields the lowest overall resistivity and an exceptionally high RRR of ∼ 3897 at pO2 = 3 × 10−5 torr and Td = 750 ◦C, comparable to values previously reported for high-quality STA thin films [37]."
- **Location:** Sec. III.B, p. 4; with p. 4 "RRR ... serves as a metric for crystalline defect concentration"
- **Type:** interpretation
- **Tier:** 2, reads the RRR as a film-quality figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a,b)
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-28

### B-05
- **Text (verbatim):** "our STA/STO thin films achieve nominal low-temperature (2 K) resistivities four orders of magnitude smaller, reaching approximately 10−8 Ω·cm, which matches the same order of magnitude previously reported for STA thin films [37]."
- **Location:** Sec. III.B, p. 5; Fig. 3(c)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c), Table S1
- **References cited for it:** [37]
- **Supplementary material:** partly needed, available
- **Checklist items:** P-15, P-17

### B-06
- **Text (verbatim):** "As displayed in Fig. 3(d), the overall film resistivity decreases as the STA layer thickness is reduced from 56.8 nm down to 8.3 nm, while the RRR demonstrates a non-monotonic upward trend with decreasing thickness."
- **Location:** Sec. III.B, p. 5; Fig. 3(d)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d)
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-20

### B-07
- **Text (verbatim):** "This anomaly strongly suggests that electrical transport cannot be fully accounted for by intrinsic conduction through the bulk STA layer alone. Instead, parallel conduction channels—specifically the STO/STA interfacial 2DEG and an oxygen-deficient bulk STO substrate—must be taken into account."
- **Location:** Sec. III.B, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d); [37]
- **References cited for it:** [37]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-28

### B-08
- **Text (verbatim):** "The extracted values for residual resistivity ρ0 (0.102 µΩ·cm) and the coefficients A (5.54 × 10−6 µΩ·cm·K−2) and B (5.54×10−8 µΩ·cm·K−3) are consistent with prior findings for related correlated oxides such as SrNbO3 [41]."
- **Location:** Sec. III.B, p. 6; Eq. (1); Fig. S7; Table S1
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7, Table S1
- **References cited for it:** [41]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-16, P-17

### B-09
- **Text (verbatim):** "Because the electron-phonon coefficient B is found to be orders of magnitude smaller than the electron-electron coefficient A, the resistivity follows a dominant T2 dependence. This confirms that low-temperature transport is primarily governed by electron-electron interactions"
- **Location:** Sec. III.B, p. 6
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Table S1
- **References cited for it:** [42]
- **Depends on:** B-08
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-17

## Group C: Magnetoresistance and weak antilocalization

### C-01
- **Text (verbatim):** "We observe a giant positive magnetoresistance approaching 1200% at 2 K (9 T) in the coherently strained films deposited under optimized oxygen-deficient conditions."
- **Location:** Abstract; Sec. III.B, p. 7; Fig. 4(a)
- **Type:** observation
- **Tier:** 2, large but not unprecedented MR on STO
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a)
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-20

### C-02
- **Text (verbatim):** "Quite remarkably, the thinnest 11.4-nm STA film [Fig. 4(a)] displays an enormous, order-of-magnitude enhancement in MR—reaching up to 1200% at 2 K under a maximum applied field of 9 T. This represents a tenfold increase compared to thicker films."
- **Location:** Sec. III.B, p. 7; Fig. 4 and caption
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a-d)
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### C-03
- **Text (verbatim):** "This pronounced, thickness-dependent positive MR is consistent with values previously reported for high-purity STA and isostructural (4d1 oxide films) SrNbO3 thin films [43]."
- **Location:** Sec. III.B, p. 7
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [43]
- **References cited for it:** [43]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-04
- **Text (verbatim):** "At high temperatures (T > 50 K), the magnetoresistance exhibits a classical parabolic dependence on the magnetic field (MR ∝ B2), characteristic of Lorentz-force-driven orbital magnetoresistance as described by Kohler's rule"
- **Location:** Sec. III.B, p. 7
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (Fig. 4 shows 2-50 K only)
- **References cited for it:** [44]
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-18

### C-05
- **Text (verbatim):** "Near zero magnetic field, a sharp linear dip emerges in the low-temperature MR"
- **Location:** Sec. III.B, p. 7; Fig. 4(b-d)
- **Type:** observation
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-18

### C-06
- **Text (verbatim):** "Furthermore, low-field magnetoresistance measurements exhibit a pronounced weak antilocalization (WAL) effect."
- **Location:** Abstract; Sec. III.B, pp. 7-8; Figs. 4, 5(a), S8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(a), Fig. S8, Eq. (2)
- **References cited for it:** [45]
- **Depends on:** C-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-13, P-15, P-24, P-25

### C-07
- **Text (verbatim):** "We estimated α (∼ 10^6) to be a large magnitude commonly observed in multi-channel 3D conductors due to the contributions of numerous parallel conduction channels."
- **Location:** Sec. III.B, p. 8
- **Type:** method
- **Tier:** 3, a prefactor about 10^6 times the theory's value
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no citation
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-24

### C-08
- **Text (verbatim):** "The complete expression accurately fits the experimental MC data at all temperatures below 50 K, as highlighted in Fig. 5(a)."
- **Location:** Sec. III.B, p. 8; Fig. 5(a), Fig. S8
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a), Fig. S8
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11, P-22

### C-09
- **Text (verbatim):** "Below 50 K, BSO significantly exceeds Bϕ, indicating that spin-orbit scattering dominates the overall relaxation rate in this regime."
- **Location:** Sec. III.B, p. 8; Fig. 5(b,c)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(b,c)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-10
- **Text (verbatim):** "The observation that lϕ exceeds the physical thickness of the STA film confirms the exceptional structural and electronic quality of our epitaxial films."
- **Location:** Sec. III.B, p. 8; Fig. 5(e)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(e)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-11
- **Text (verbatim):** "Above 10 K, the phase coherence length (lϕ) exhibits a power-law temperature dependence, lϕ ∝ T−p, with an extracted exponent of p = 1/2 [see Fig. 5(e)]. This scaling indicates that electron-electron (e–e) scattering, rather than electron-phonon (e–ph) scattering, is the dominant dephasing mechanism"
- **Location:** Sec. III.B, pp. 8-9; Fig. 5(e)
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(e)
- **References cited for it:** [58]
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group D: Spin-orbit coupling and the Rashba parameter

### D-01
- **Text (verbatim):** "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model yields a giant interfacial Rashba spin-orbit coupling parameter of αR ≈ 1.2×10−12 eV·m"
- **Location:** Abstract; Sec. III.B, p. 9; Sec. IV
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(c,f); relation alphaR = hbar^2/(2 m l_SO)
- **References cited for it:** [45]
- **Depends on:** C-06, D-02
- **Supplementary material:** partly needed; effective mass and fit parameters not supplied
- **Checklist items:** P-3, P-4, P-17, P-24, P-26

### D-02
- **Text (verbatim):** "Using the extracted spin-orbit length, we estimated the Rashba coupling parameter (αR) via the relation: αR = ℏ2/(2mlSO)"
- **Location:** Sec. III.B, p. 9
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no mechanism test, m not stated)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### D-03
- **Text (verbatim):** "Giant Rashba-type spin splitting ... at the SrTaO3/SrTiO3 heterointerface"
- **Location:** Title; abstract ("we report the observation of giant Rashba spin splitting")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** WAL analysis (Fig. 5)
- **Depends on:** C-06, D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-14, P-26, P-28

### D-04
- **Text (verbatim):** "comparable to the αR = 1.0 × 10−12 eV·m reported for epitaxial films of the isostructural oxide SrNbO3 [30, 59]."
- **Location:** Sec. III.B, p. 9
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [30], [59]
- **References cited for it:** [30], [59]
- **Supplementary material:** not needed

### D-05
- **Text (verbatim):** "ranking among the highest reported for oxide heterointerfaces."
- **Location:** Abstract; also Fig. 5(d) caption and p. 9 ("one of the largest αR values observed among oxide interfaces to date")
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(d)
- **References cited for it:** [30], [32], [46]-[54]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-23

### D-06
- **Text (verbatim):** "The estimated Rashba parameter (αR ∼ 1.2 × 10−12 eV · m) exceeds values reported in other metallic oxide thin films"
- **Location:** Sec. I, pp. 2-3
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-23

## Group E: Hall effect and multi-carrier analysis

### E-01
- **Text (verbatim):** "At these high temperatures, the Hall resistance displays a perfectly linear dependence on the magnetic field with a negative slope."
- **Location:** Sec. III.B, p. 8; Fig. 6(b), Fig. S9(a)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b), Fig. S9(a)
- **Supplementary material:** partly needed, available

### E-02
- **Text (verbatim):** "The extracted carrier density (Supplementary Fig. S9(c)) is roughly temperature-independent at n ≈ 2 × 1021 cm−3."
- **Location:** Sec. III.B, p. 8; Fig. S9(c)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9(c), Fig. 6(b)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-3, P-17

### E-03
- **Text (verbatim):** "This experimental value is consistent with previously reported values for STA/STO heterostructures and is in reasonable agreement with the theoretical limit of ntheory ≈ 1.55 × 1022 cm−3"
- **Location:** Sec. III.B, p. 8
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [28], [29]
- **References cited for it:** [28], [29]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-04
- **Text (verbatim):** "Based on these high-temperature transport characteristics, we deduce that conduction is overwhelmingly dominated by the intrinsic bulk STA layer, with parallel conduction channels such as the STA/STO interfacial 2DEG and the oxygen-deficient STO substrate playing a negligible role in this high temperature regime."
- **Location:** Sec. III.B, pp. 8-9; Fig. 6(b), Fig. S9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b), Fig. S9
- **Depends on:** E-01, E-02
- **Supplementary material:** fully needed, available
- **Checklist items:** P-6, P-8, P-15, P-28

### E-05
- **Text (verbatim):** "The emergence of this non-linear Hall response provides clear evidence for multi-channel conduction involving coexisting hole- and electron-like charge carriers."
- **Location:** Sec. III.B, p. 9; Fig. 6(a); abstract ("Non-linear Hall effect measurements at low temperatures reveal multi-channel conduction")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6(a)
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### E-06
- **Text (verbatim):** "nSTA and µSTA were fixed to the values extracted from our room-temperature Hall measurements (see Supplementary Material Section S7), where conduction occurs predominantly through the bulk STA layer. Additionally, the low-temperature STO substrate mobility was fixed at µSTO ≈ 1000 cm2V−1s−1, consistent with established literature values for oxygen-deficient STO [28, 62]."
- **Location:** Sec. III.B, p. 10
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9; [28], [62]
- **References cited for it:** [28], [62]
- **Depends on:** E-04
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-11, P-27

### E-07
- **Text (verbatim):** "As shown in Fig. 6(a), Eq. 3 reproduces the experimental Hall data with high accuracy."
- **Location:** Sec. III.B, p. 10; Fig. 6(a)
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a)
- **Supplementary material:** not needed
- **Checklist items:** P-22

### E-08
- **Text (verbatim):** "The fitting yields an estimated substrate carrier concentration of nSTO ≈ 1016 cm−3, which matches with values reported for oxygen-deficient STO in prior literature (1016 − 1020 cm−3) [28, 63, 64]."
- **Location:** Sec. III.B, p. 10
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** three-carrier fit (Fig. 6(a)); no parameter table
- **References cited for it:** [28], [63], [64]
- **Depends on:** E-06
- **Supplementary material:** partly needed; fit parameters not supplied
- **Checklist items:** P-3, P-9, P-27

### E-09
- **Text (verbatim):** "uncovering the presence of a high-mobility hole-like interfacial two-dimensional gas (2DEG) with an exceptionally high carrier mobility of ∼ 3000 cm2 V−1 s−1, conducting in parallel with the electron-like STA bulk and oxygen-deficient STO substrate."
- **Location:** Abstract; Sec. III.B, p. 10; Fig. 6(c,d); Sec. IV
- **Type:** interpretation
- **Tier:** 3, a hole-like channel at an interface whose charge transfer puts electrons into STO
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6(a,c,d)
- **References cited for it:** [28], [60], [61]
- **Depends on:** E-05, E-06
- **Supplementary material:** partly needed; fit parameters not supplied
- **Checklist items:** P-3, P-6, P-8, P-12, P-13, P-15, P-27, P-28

### E-10
- **Text (verbatim):** "In the 2–20 K range, n2DEG remains nearly temperature-independent, showing only a slight decrease with cooling as expected for a metallic channel."
- **Location:** Sec. III.B, p. 10; Fig. 6(d)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(d)
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-11
- **Text (verbatim):** "This high mobility is consistent with previous reports on epitaxial STA thin films and is comparable to values observed in other 5d TMOs [29, 65]."
- **Location:** Sec. III.B, p. 10
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [29], [65]
- **References cited for it:** [29], [65]
- **Depends on:** E-09
- **Supplementary material:** not needed

### E-12
- **Text (verbatim):** "Furthermore, similar to isostructural SrNbO3, this interfacial mobility is an order of magnitude higher than that of conventional oxide 2DEGs such as the LaAlO3/SrTiO3 (LAO/STO) heterointerface [14, 30, 31]."
- **Location:** Sec. III.B, p. 10; Sec. IV ("an order of magnitude higher than canonical oxide interfaces such as LAO/STO")
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** [14], [30], [31]
- **References cited for it:** [14], [30], [31]
- **Depends on:** E-09
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-23

## Group F: Framing and significance

### F-01
- **Text (verbatim):** "Remarkably, depositing STA on STO generates a high-mobility two-dimensional electron gas (2DEG) at the STA/STO interface via interfacial charge transfer [28]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [28]
- **References cited for it:** [28]
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "Nevertheless, experimental quantification of its Rashba SOC strength and spin-to-charge conversion efficiency has been reported in only a limited number of studies [30]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [30]
- **References cited for it:** [30]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "These results establish STA/STO as a high-mobility platform with exceptionally strong spin-orbit coupling, offering new pathways for oxide-based spin-orbitronic devices."
- **Location:** Abstract; Sec. IV
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** the results above
- **Depends on:** D-01, E-09, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Heterointerfaces of 5d transition metal oxides offer..." | motivation; no result claimed. Its "major experimental challenge" premise is not tested here |
| Abstract 2: "In this work, we report the observation of giant Rashba spin splitting..." | D-03, E-09 |
| Abstract 3: "We observe a giant positive magnetoresistance approaching 1200%..." | C-01, A-02 |
| Abstract 4: "Non-linear Hall effect measurements at low temperatures reveal..." | E-04, E-05, E-06, E-09 |
| Abstract 5: "Furthermore, low-field magnetoresistance measurements exhibit..." | C-05, C-06 |
| Abstract 6: "Analysis of the WAL data using the Hikami-Larkin-Nagaoka model..." | C-07, D-01, D-02, D-05 |
| Abstract 7: "These results establish STA/STO as a high-mobility platform..." | F-03 |
| Conclusions: "Structural characterization confirms that the STA films are coherently strained..." | A-02, A-09 |
| Conclusions: "Chemical analysis via XPS reveals the coexistence of Ta4+ and Ta5+..." | A-11 |
| Conclusions: "...giant, thickness-dependent positive magnetoresistance, reaching up to 1200%..." | C-01, C-02 |
| Conclusions: "Detailed analysis of the non-linear Hall effect ... required a three-carrier transport model..." | E-05, E-06, E-09 |
| Conclusions: "...an order of magnitude higher than canonical oxide interfaces such as LAO/STO." | E-12 |
| Conclusions: "...low-field magnetoresistance measurements revealed a pronounced weak antilocalization effect." | C-06 |
| Conclusions: "...extract a giant interfacial Rashba spin-orbit coupling parameter..." | D-01 |
| Conclusions: "By simultaneously hosting ultra-high carrier mobility and exceptionally strong spin-orbit coupling..." | F-03 |

## Reading list for Phase 4

High priority from Phase 1, plus main outside support for headline claims: [28]=[37] (Zhang, Small Science), [30] (Okuma, APEX), [31] (Ohtomo and Hwang), [45] (HLN), [59] (Okuma, PRM), [29] (X. Zhang, PRB), [62] (Reagor and Butko), [63] (Spinelli), [49] (Kwon). Also [56] (Caviglia), as the benchmark for standard WAL/Rashba practice, and [43] (J. Zhang, SNO/STO MR).

## Note to the user after Phase 2 (automated run: recorded here and in the final report)

53 claims in six groups (A structure 12, B zero-field transport 9, C MR/WAL 11, D Rashba 6, E Hall 12, F framing 3); 10 are headline claims. Cards: the seven core cards only (no technique cards installed in this ablation); ad hoc items P-24 to P-28 for WAL and multi-carrier Hall analysis. Reading list as above. Supplementary material is inside the PDF; SEM/elemental data, three-carrier and HLN fit parameters, and the effective mass used for alphaR are not supplied.
