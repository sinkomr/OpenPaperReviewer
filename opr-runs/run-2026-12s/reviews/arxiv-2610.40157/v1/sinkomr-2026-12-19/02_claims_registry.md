# Phase 2: Claims registry

Claim texts are quoted from the paper's text file; locations are paper pages (SI pages are 23-30 of the PDF). Quotes of at most 60 words; ellipses mark trims.

## Group A: Samples, structure and composition

### A-01
- **Text (verbatim):** "Zn1-xMnxTe single crystals at well-separated compositions x (x=0, 0.12, 0.37, 0.51, 0.67) are grown from the melt by mixing high-purity ZnTe (5N quality) with Mn (2N quality) using the Bridgman method."
- **Location:** Methods, Samples, p. 10
- **Type:** method
- **Tier:** 1, standard crystal growth
- **Headline:** no
- **Evidence offered in the paper:** description only; Raman data for all five compositions (Fig. 2c)
- **References cited for it:** [1], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-20

### A-02
- **Text (verbatim):** "The zb-structure is attested throughout by powder X-ray diffraction either done at ambient pressure in laboratory conditions using the 1.541 Å Cu Kα line and/or at nearly ambient pressure at the PSICHÉ beamline of synchrotron SOLEIL using the 0.3738 Å radiation (Fig. S1)."
- **Location:** Methods, Samples, p. 10; Fig. S1a, p. 26; SI p. 23
- **Type:** observation
- **Tier:** 1, routine structural check
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1a (x = 0.12, 0.37); x = 0.67 "(not shown)"
- **Depends on:** A-01
- **Supplementary material:** partly needed; available for two of five samples
- **Checklist items:** P-9, P-20

### A-03
- **Text (verbatim):** "The lattice parameter a depends linearly on x (Fig. S1) measured (with accuracy better than 1 at.%) by inductively coupled plasma-optical emission spectroscopy, as expected in case of a regular Zn↔Mn substitution on the cationic site."
- **Location:** Methods, Samples, p. 10; Fig. S1b, p. 26
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1b (three points from this work and the literature line)
- **References cited for it:** [47], [48], [15]
- **Depends on:** A-02
- **Supplementary material:** needed; available
- **Checklist items:** P-3, P-5, P-20

### A-04
- **Text (verbatim):** "a large crystal (~75 mm3) with homogeneous composition (the Raman shifts across the sample surface are less than 1 cm-1)"
- **Location:** Methods, INS, p. 10
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** the parenthetical statement only
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-26

## Group B: Premise and framing

### B-01
- **Text (verbatim):** "Besides, the lattice mismatch hits minimum (Δa/a~2.75%, Mn-Te being the long species – cf. infra) while the bond covalency hits maximum"
- **Location:** Introduction, p. 3; Abstract ("Being nearly lattice-matched ... sets a benchmark to test the sensitivity of lattice vibrations to minimum lattice/bond distortions")
- **Type:** quantity
- **Tier:** 2, framing premise of the test
- **Headline:** yes
- **Evidence offered in the paper:** Ref. 15; Fig. S1b; Fig. 2b (computed bond lengths)
- **References cited for it:** [15], [16]-[18]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-19, P-20, P-21

### B-02
- **Text (verbatim):** "The percolation model successfully applied to all tested SCA so far, with cubic (zincblende, diamond) and hexagonal (wurtzite) structures, suggesting its universality."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 2, a claim of generality imported from earlier work
- **Headline:** no
- **Evidence offered in the paper:** Refs. 6, 13, 14
- **References cited for it:** [6], [13], [14]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-03
- **Text (verbatim):** "the parent-like Zn-Te and Mn-Te bond lengths (l) are preserved at any x (within error bars), as in most zb-SCAs, and also the nominal tetrahedron angle (109.8°) of the regular zb-structure, even at maximum alloying (x~0.5)."
- **Location:** Introduction, p. 3
- **Type:** citation
- **Tier:** 1, routine, taken from the EXAFS literature
- **Headline:** no
- **Evidence offered in the paper:** Ref. 22 (EXAFS), Ref. 21
- **References cited for it:** [21], [22]
- **Supplementary material:** not needed
- **Checklist items:** P-19

### B-04
- **Text (verbatim):** "Zn1-xMnxTe is a special case in that the small-Rc substituent, i.e., Zn, is the heavy one, vibrating a low frequency. This points towards a three-TO {2 × (Zn − Te), 1 × (Mn − Te)} percolation scheme."
- **Location:** Results, p. 4
- **Type:** model
- **Tier:** 2, a prediction of the percolation scheme applied to a new system
- **Headline:** no
- **Evidence offered in the paper:** rule stated from Refs. 6 and 14
- **References cited for it:** [6], [14]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-28

## Group C: Ab initio calculation

### C-01
- **Text (verbatim):** "An isolated Mn atom in a large (64-atom) zb-ZnTe supercell (x~0) generates a local compression because Mn-Te is longer than Zn-Te. The Zn-Te bonds near Mn are thus shorter than the matrix-like Zn-Te bonds (Fig. 2b)"
- **Location:** Results, Pure-mTO Γ-like ab initio calculations, p. 4; Fig. 2a,b, p. 19
- **Type:** model
- **Tier:** 1, routine DFT result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, bond-length distributions
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-29

### C-02
- **Text (verbatim):** "Small as it is (~5 cm-1), the mTO^Mn_Zn-Te − mTO^Zn_Zn-Te frequency gap is a priori visible by RS (~0.3 cm-1) and possibly also by INS away from Γ (~13 cm-1 at ~160 cm-1~20 meV), thanks to the high spectral resolutions of both techniques"
- **Location:** Results, p. 4; Fig. 2a, p. 19
- **Type:** model
- **Tier:** 2, a computed gap and a visibility argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a; resolution figures in brackets
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-26, P-29

## Group D: Backward Raman scattering (mTO regime)

### D-01
- **Text (verbatim):** "Pure-mTO zb-Zn1-xMnxTe backward-RS spectra display separate Zn-Te (lower) and Mn-Te (upper) MREI-like signals (Fig. 2c)."
- **Location:** Results, p. 4; Fig. 2c, p. 19
- **Type:** observation
- **Tier:** 1, routine; consistent with the literature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c, Fig. S2
- **References cited for it:** [27]
- **Depends on:** A-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-24

### D-02
- **Text (verbatim):** "The Zn-Te duo and the Mn-Te mode are genuine mTO modes at any x, as was verified by symmetry analysis in crossed/parallel polarizations (Figs. 2d-S2), further attesting the high vibrational quality of our crystal series."
- **Location:** Results, p. 4; Fig. 2d, p. 19; SI pp. 23-24, Fig. S2, p. 27
- **Type:** observation
- **Tier:** 2, needed to identify the duo as TO
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d (x = 0.37, "main ZnTe-like peak"), Fig. S2 panels g, h
- **Depends on:** D-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-24, P-20, P-23

### D-03
- **Text (verbatim):** "Looking closely, the Zn-Te signal around maximum zb-alloying (x=0.51, 0.67) seems bimodal."
- **Location:** Results, p. 4; Fig. 2c
- **Type:** observation
- **Tier:** 2, the observation on which the duo claim starts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; no fit values
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-25

### D-04
- **Text (verbatim):** "According to the ab initio insight (Fig. 2a), the lower and upper modes are assigned as mTO^Zn_Zn-Te and mTO^Mn_Zn-Te, respectively. The Raman intensities scale as ~2:1 at x=0.51 and ~1:1 at x=0.67, indicating a sensitivity to homo (pure-Zn + Zn/Mn-mixed) and hetero (pure-Mn) environments up to second-neighbors, assuming a random Zn/Mn substitution."
- **Location:** Results, p. 4
- **Type:** interpretation
- **Tier:** 3, assigns a sub-structure of a band to atomic environments, with no direct measurement of the environment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (single-Mn supercell), oscillator fractions on p. 12
- **References cited for it:** [9], [29]
- **Depends on:** C-01, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11, P-21

### D-05
- **Text (verbatim):** "The Zn-Te duo nevertheless persists in the form of a slightly asymmetrical Zn-Te lineshape at x~0.3 (the intensity ratio is ~6:1) but disappears at x~0.1 (~50:1). This is consistent with the only reported pure-mTO Zn1-xMnxTe RS spectrum in the literature, taken by Peterson et al. at x=0.19 (Fig. 2b therein), showing no trace of the Zn-Te duo."
- **Location:** Results, p. 4-5
- **Type:** comparison
- **Tier:** 1, a consistency remark
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c; Ref. 27
- **References cited for it:** [27]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-21

## Group E: Inelastic neutron scattering

### E-01
- **Text (verbatim):** "The Zn-Te mTO-duo, while compact when probed by RS near the BZC (λ~10²×a, Fig. 2e, bottom curve), broadens in INS data acquired along [001̄] at ~10% of the BZsize (λ~10×a, central curve) and eventually divides into a distinct duo near the BZB (λ → a, top curve), as expected."
- **Location:** Results, INS, p. 5; Fig. 2e, p. 19
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, two- and three-Gaussian fits
- **References cited for it:** [14], [30]
- **Depends on:** A-04, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-15, P-26

### E-02
- **Text (verbatim):** "Small error bars due to large neutron-counting times (six hours per spectrum) ascertain the trends, clarified by two- (~BZC) and three-Gaussian (BZB) fits (solid curves) of the neutron data (symbols)."
- **Location:** Results, p. 5; Methods p. 10; Fig. 2e
- **Type:** method
- **Tier:** 1, a statement on data quality
- **Headline:** no
- **Evidence offered in the paper:** error bars in Fig. 2e (√counts)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-25, P-26

### E-03
- **Text (verbatim):** "Even if an obstacle for a reliable study of the acoustic modes, this is not so critical for the currently studied mTO modes that are nearly dispersionless."
- **Location:** Methods, INS, p. 10
- **Type:** interpretation
- **Tier:** 2, justifies using a twinned, multi-grain crystal
- **Headline:** no
- **Evidence offered in the paper:** assertion; Refs. 32, 33 for the dispersion of ZnTe
- **References cited for it:** [32], [33]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### E-04
- **Text (verbatim):** "The mTO signal is specifically probed at ~10% of the BZsize, near the intense Bragg peak (331), i.e., at (330.9), and exactly at the BZB, i.e., (330)."
- **Location:** Methods, INS, p. 10; Fig. 2e caption, p. 19 ("near the BZB-(330) (at 90% of the BZsize")
- **Type:** method
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-22

## Group F: Forward Raman scattering and the phonon-polariton regime

### F-01
- **Text (verbatim):** "At any x, cross-polarized zb-Zn1-xMnxTe forward-RS spectra taken with the 632.8 nm laser line manifest three novel features (Figs. S3-S4), absent in backward-RS. The three consist of genuine PPs since they disperse and strengthen/collapse by changing θ."
- **Location:** Results, p. 5; Figs. 4a, S3a, S4
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (x = 0.37), Fig. S3a (x = 0.67), Fig. S4 (θ ~ 0°, x = 0.12, 0.37, 0.67)
- **Depends on:** D-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-24, P-27

### F-02
- **Text (verbatim):** "Altogether, the three PPs support an effective change of paradigm from MREI/2-mode to percolation/3-mode for zb-Zn1-xMnxTe (x ≤0.7)."
- **Location:** Results, p. 5; Conclusion, p. 8 ("The Zn-Te duo splits off, supporting an effective MREI-{1 × (Zn − Te), 1 × (Mn − Te)} → percolation-{2 × (Zn − Te), 1 × (Mn − Te)} shift of paradigm")
- **Type:** interpretation
- **Tier:** 3, would replace the accepted two-mode picture of the system with a three-mode one
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, S3, S4
- **References cited for it:** [6], [27]
- **Depends on:** F-01, B-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-16, P-17, P-28

### F-03
- **Text (verbatim):** "First (anomaly 1), the high-frequency (superscript) PP^int+ (probed at θmin ~0°) and LO+ (θ-independent) modes are sharper than their native Zn-Te and Mn-Te mTO modes (probed at θmax ~180°)."
- **Location:** PP-coupling, p. 6; Fig. 4a
- **Type:** observation
- **Tier:** 1, directly visible
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a, Fig. S3a
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### F-04
- **Text (verbatim):** "Second (anomaly 2), at θmin PP^int− and PP^int+ emerge at lower frequencies than predicted by theory (PP-RCS) even in perfect forward-RS (θ=0°, Fig. 4 – double-arrows). This happens to such extent that PP^int− even disperses (slightly) outside the Zn-Te mTO duo/band, and not inside it (anomaly 3)."
- **Location:** PP-coupling, p. 6; Fig. 4a,b, p. 21
- **Type:** comparison
- **Tier:** 2, a model-data discrepancy the paper builds an explanation on
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 double-arrows; no numerical values
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-27

### F-05
- **Text (verbatim):** "To our view, anomaly 1 reflects an intramode transfer of oscillator strength mediated by E_T. This presupposes some fine structuring of the native mTO modes of the PPs. The fine structure originates from local x-fluctuations inherent to alloying, impacting the Raman frequencies."
- **Location:** PP-coupling, p. 6; Fig. 3, p. 20
- **Type:** interpretation
- **Tier:** 2, explanation within an established dielectric framework, using an assumed sub-structure
- **Headline:** no
- **Evidence offered in the paper:** simulation with "arbitrarily" three equally spaced sub-oscillators (30%-40%-30%), Fig. 3 top
- **References cited for it:** [39], [40]
- **Depends on:** F-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-27

### F-06
- **Text (verbatim):** "the slight homo/hetero difference in local lattice distortions around the Zn-Te bonds, at the origin of the mTO^Zn_Zn-Te − mTO^Mn_Zn-Te percolation mTO-duo, suffices to prevent an effective E_T-coupling between the related PP− and PP^int− modes."
- **Location:** PP-decoupling, p. 7
- **Type:** interpretation
- **Tier:** 3, a departure from the standard macroscopic-field coupling of oscillators in one dielectric function
- **Headline:** yes
- **Evidence offered in the paper:** assertion; Fig. 4b (truncated 2-mode curves), "attempts ... (not shown)"
- **Depends on:** F-04, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-16, P-28

### F-07
- **Text (verbatim):** "The Zn1-xMnxTe PP-RCS at θmin =0° calculated for the 632.8 nm laser line by assuming a Zn-Te sensitivity to homo/hetero environments to second-neighbors (methods) fairly support the PP-uncoupling at x=0.37 and x=0.67 (Fig. 4)."
- **Location:** PP-decoupling, p. 8; Fig. 4b, S3b
- **Type:** comparison
- **Tier:** 2, a model-data comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, Fig. S3b
- **Depends on:** F-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-28

### F-08
- **Text (verbatim):** "Remarkably, θc is also critical with respect to the PP^int+ mode, subject to a broad↔sharp transition (linewidth aspect) at this limit (Fig. S3). This cannot be merely fortuitous, proving on an experimental basis that the latter transition can be traced back to the crossing of the photon-like asymptotes."
- **Location:** SI, Forward-RS, p. 24; Fig. S3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3a (θ values per spectrum), Fig. 4a
- **Depends on:** F-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-4, P-27

### F-09
- **Text (verbatim):** "The accurate θ value per forward-RS spectrum was derived from the criteria that the experimentally probed q(ω) dispersion (referred to as the Raman scan line in Fig. 3), would cross the zb-Zn1-xMnxTe branches q(ω) PP dispersions exactly at the experimentally observed PP frequencies."
- **Location:** Methods, Raman, p. 12
- **Type:** method
- **Tier:** 2, enters every comparison of PP frequencies with the model
- **Headline:** no
- **Evidence offered in the paper:** assertion; Ref. 15 for n(ω); Ref. 41 for Δθ
- **References cited for it:** [15], [41]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-27

### F-10
- **Text (verbatim):** "Notably, just beyond the S-like extinction, PP^int+ is fast (photon-like), well-supported by the lattice (phonon-like, attested by a significant Raman efficiency) and has a long lifetime (sharp). This is interesting for photonics in view to transfer information at high velocity through the lattice in the THz."
- **Location:** PP-coupling, p. 6
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** assertion
- **Depends on:** F-03
- **Supplementary material:** not needed
- **Checklist items:** P-18

## Group G: LO coupling and model inputs

### G-01
- **Text (verbatim):** "The last three values were adjusted in this work so as to best fit the experimental data. CFH for MnTe, not available in the literature, was adjusted so as to fairly replicate the experimental intensity ratio between the well-resolved Zn-Te and Mn-Te mTO backward-RS signals showing up with comparable intensities at x=0.67 (not shown)."
- **Location:** Methods, Raman, pp. 11-12
- **Type:** method
- **Tier:** 1, routine disclosure
- **Headline:** no
- **Evidence offered in the paper:** statement; no fit shown
- **Supplementary material:** needed; not supplied ("not shown")
- **Checklist items:** P-3, P-7, P-13

### G-02
- **Text (verbatim):** "So, in first approximation a MREI model of two {LO^Zn_Zn-Te, LO_Mn-Te} E_L-coupled harmonic oscillators (Fig. S5, bottom) suffices to describe the inter-bond LO coupling, as proposed for zb-Cd1-xZnxTe and zb-Ga1-xInxAs."
- **Location:** LO phonon regime, p. 8; Fig. S5
- **Type:** model
- **Tier:** 1, standard model
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1, S5; LO frequencies in Fig. 1
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-21

### G-03
- **Text (verbatim):** "Remarkably, zb-Zn1-xMnxTe achieves a higher bond-mixing (τmax~0.5 at x~0.10) than zb-Cd1-xZnxTe and zb-Ga1-xInxAs (τmax~0.4 at x~0.05)"
- **Location:** LO phonon regime, p. 8; SI p. 25; Fig. S5d
- **Type:** comparison
- **Tier:** 1, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5d; Ref. 29 for the comparison values
- **References cited for it:** [29]
- **Depends on:** G-02, G-01
- **Supplementary material:** needed; available
- **Checklist items:** P-3, P-4, P-21

## Group H: Overall conclusions

### H-01
- **Text (verbatim):** "The short Zn-Te bond is found to exhibit a compact optical-duo distinguishing homo from hetero local bond environments (1-bond→2-mode), as explained by the percolation model."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, would revise the accepted two-mode description of the system on the strength of a few-cm-1 sub-structure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c (shoulder), Fig. 2e (INS), Figs. 3-4 and S3-S4 (forward RS), Fig. 2a (ab initio)
- **References cited for it:** [6], [27]
- **Depends on:** D-02, D-04, E-01, F-02, C-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-16, P-17, P-18

### H-02
- **Text (verbatim):** "A Zn-Te TO-duo marking a difference in lattice relaxation around Zn-Te depending on its local homo/hetero environment, in the spirit of the percolation model, is evidenced in the mTO regime. However, the mTO-duo is so compact and the mTO regime so dispersionless across the BZ that the duo can hardly be resolved ab initio or experimentally"
- **Location:** Conclusion, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (changed in Phase 7: the abstract's version of this claim is H-01; this conclusion sentence carries its own caveat)
- **Evidence offered in the paper:** Figs. 2a, 2c, 2e
- **Depends on:** D-03, D-04, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-18

### H-03
- **Text (verbatim):** "So, the test is positive, reinforcing the status of the percolation scheme as a robust decryptor of (even small) lattice distortions induced by alloying through the lattice dynamics."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, a general statement on a model's status, resting on one alloy
- **Headline:** yes
- **Evidence offered in the paper:** all of the above
- **Depends on:** H-01, B-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-18, P-28

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Alloying offers a convenient route…" | B-03 (background; no separate claim) |
| Abstract 2: "Being nearly lattice-matched and moreover highly resistant…" | B-01 |
| Abstract 3: "We explore experimentally the two transverse optical regimes…" | A-01, D-01, E-01, F-01 |
| Abstract 4: "The short Zn-Te bond is found to exhibit a compact optical-duo…" | H-01, D-04, F-02 |
| Abstract 5: "This deviates from the historical Zn1-xMnxTe MREI…" | H-01, F-02 |
| Abstract 6: "So, the test is positive, reinforcing the status…" | H-03 |
| Conclusion 1: "Cubic-Zn1-xMnxTe (x ≤0.7) offers a benchmark…" | B-01 |
| Conclusion 2: "A Zn-Te TO-duo marking a difference in lattice relaxation…" | H-02, D-04 |
| Conclusion 3: "The situation clarifies on entry to the highly-dispersive PP regime…" | F-02, F-01 |
| Conclusion 4: "Odd attributes (linewidth, frequency, intensity)…" | F-03, F-04, F-05, F-06 |
| Conclusion 5: HEA paragraph "Along with disordered (high-entropy) semiconductor alloys…" | none: speculative perspective, no testable result in the paper; B-02 is the nearest claim |
