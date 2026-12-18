# Phase 2: Claims registry

Sample identifiers (see `00_extraction.md`): B18 (Fig. 1, Fig. S2), B08D (Figs. 2, 3, S1a, S3, S6), B06C (Fig. S4), B59g (non-superconducting, Fig. S5). The checklist items P-n are in `01_checklist_and_references.md`.

## Group A: Samples, structure and methods

### A-01
- **Text (verbatim):** "Our samples exhibit 2212 phase of BSCCO, as seen via X-ray diffraction [fig. 1(b)] and TEM microscopy over multiple regions (see SI)."
- **Location:** Sec. 2, p. 2; Fig. 1b; Fig. S1b
- **Type:** observation
- **Tier:** 1, a standard structural identification
- **Headline:** no
- **Evidence offered in the paper:** XRD pattern (Fig. 1b, indexed (008), (0010), (119), (319)); one TEM/SAED image of B08D (Fig. S1b, d = 0.264 nm)
- **Supplementary material:** partly needed; the "multiple regions" of TEM are not given, only one image
- **Checklist items:** P-15, P-17

### A-02
- **Text (verbatim):** "Transmission electron microscopy (TEM) imaging reveals crystal lattices with incommensurate supermodulation predominantly oriented along the (119) crystallographic axis."
- **Location:** Sec. 2, p. 2; Fig. 1a; Fig. S1b
- **Type:** observation
- **Tier:** 1, a routine microscopy statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a TEM panel; Fig. S1b with SAED rings
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17

### A-03
- **Text (verbatim):** "Thin films of Bi2 Sr2 CaCu2 O8+𝛿 (BSCCO) with thicknesses ranging from 35 nm to 100 nm were deposited using radio-frequency (RF) sputtering."
- **Location:** Sec. 4, p. 7; Tables S1–S3
- **Type:** method
- **Tier:** 1, a statement of procedure
- **Headline:** no
- **Evidence offered in the paper:** Table S3 gives thicknesses of 35, 40, 100 and 120 nm; Fig. S1a gives the AFM step height of B08D
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15

### A-04
- **Text (verbatim):** "Hall resistance was measured in both +𝐵 and −𝐵, so that any spurious even-in-field is eliminated."
- **Location:** Sec. 4, p. 7
- **Type:** method
- **Tier:** 1, a standard procedure
- **Headline:** no
- **Evidence offered in the paper:** the definition R_xy = [R_xy(+B) − R_xy(−B)]/2 given in the same section
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group B: Zero-field transition, fluctuation fit and BKT analysis

### B-01
- **Text (verbatim):** "The combined SF fit yields 𝑇𝑐 = 76.19 K, with extracted scattering time 𝜏 = 2.83 × 10−15 s and phase-coherence time 𝜏𝜙 = 2.06 × 10−9 s."
- **Location:** p. 3; Fig. 1d; Eqs. 1–6
- **Type:** quantity
- **Tier:** 2, a fitted parameter set within an established framework
- **Headline:** no
- **Evidence offered in the paper:** the SF fit curve in Fig. 1d over 78–88 K; no table of fitted values
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-22, P-23

### B-02
- **Text (verbatim):** "The good agreement between experiment and the SF fit indicates that transport in the range 78–100 K is governed primarily by SF."
- **Location:** p. 3; Fig. 1d
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d; the fit window is 78–88 K (text, same page)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10, P-22, P-23, P-26

### B-03
- **Text (verbatim):** "The fitting parameters 𝜏 and 𝜏𝜙 were constrained to physically reasonable ranges reported for disordered conductors and superconductors"
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, a statement of procedure
- **Headline:** no
- **Evidence offered in the paper:** the ranges quoted in the same sentence (τ about 1e-15–1e-14 s; τφ about 1e-11–1e-9 s)
- **References cited for it:** [34], [4], [35], [36]
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-22

### B-04
- **Text (verbatim):** "The extracted amplitudes 𝐴AL , 𝐴MT , and 𝐴DOS are consistent with previously reported analyses of SF conductivity in disordered superconductors, where the AL, MT, and DOS contributions are found to be of comparable magnitude"
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 1, a comparison with routine values
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; the amplitudes are not reported
- **References cited for it:** [37], [27], [38]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-22

### B-05
- **Text (verbatim):** "Applying this model over ≈ 68–78 K yields"
- **Location:** p. 3–4 (continues "𝑇BKT = 66.85 K"); Eq. 7; Fig. 1d
- **Type:** quantity
- **Tier:** 2, a fitted transition temperature within an established framework
- **Headline:** no
- **Evidence offered in the paper:** the HN fit curve in Fig. 1d; T_BKT for B18 is 66.85 K in the text, 66.15 K in Fig. S2 text, "67" in Table S3, and the arrow in Fig. 1d is at about 72 K
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-17, P-28

### B-06
- **Text (verbatim):** "An excellent fit to the model implies that the transition is because of vortex-antivortex pairing and unbinding"
- **Location:** p. 4; Fig. 1d
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d; no goodness-of-fit
- **References cited for it:** [40]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-21, P-28

### B-07
- **Text (verbatim):** "The transport measurements performed on the BSCCO thin films exhibit this characteristic power-law scaling in the 𝐼–𝑉 curves, consistent with the theoretical predictions of the BKT transition"
- **Location:** p. 4; Fig. 1e–f
- **Type:** observation
- **Tier:** 2, a measurement within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (log–log I–V, B18 only) and Fig. 1f
- **References cited for it:** [41], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-29

### B-08
- **Text (verbatim):** "The intersection of the experimentally determined 𝛼(𝑇) curve with the universal line 𝛼 = 3 yields a BKT transition"
- **Location:** p. 4 (continues "temperature of T_BKT^α ≈ 66.06 K"); Fig. 1f
- **Type:** quantity
- **Tier:** 2, a measured transition temperature within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f; α(T) points 0.5–1 K apart; no uncertainty
- **References cited for it:** [41], [24]
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-29

### B-09
- **Text (verbatim):** "This value is in close agreement with 𝑇BKT = 66.85 K obtained independently from the resistive transition measurements, further confirming the occurrence of a BKT transition in the BSCCO thin films."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 2, a comparison of two values from one sample
- **Headline:** no
- **Evidence offered in the paper:** B-05 and B-08; both for sample B18 only
- **Depends on:** B-05, B-08
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12, P-19, P-29

### B-10
- **Text (verbatim):** "This minor temperature discrepancy (≈ 0.8 K) between the two experimental approaches originates from fundamental differences in the vortex excitation mechanisms inherent to each measurement protocol"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, a routine explanation of a small difference
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** B-09
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-11
- **Text (verbatim):** "The BKT analysis of the 𝑅(𝑇) data yields a transition temperature of 𝑇BKT ≈ 39.9 K (see SI)."
- **Location:** p. 6; Fig. S3c; Table S3 (33 K)
- **Type:** quantity
- **Tier:** 2, a fitted transition temperature within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3c: HN fit over 55–65 K, where R is 0–24 Ω
- **References cited for it:** [39]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-15, P-28

### B-12
- **Text (verbatim):** "Closer to the transition (𝑇BKT ), we observe signatures consistent with Berezinskii–Kosterlitz–Thouless (BKT) correlations"
- **Location:** Abstract; pp. 3–4; Fig. 1d–f; Fig. S3c
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1d–f for B18; Fig. S3c for B08D; Fig. S4a for B06C
- **Depends on:** B-05, B-08, B-09, B-11
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-12, P-19, P-28, P-29

## Group C: Magnetoconductance in the fluctuation regime (68–80 K)

### C-01
- **Text (verbatim):** "A pronounced low-field cusp in the magnetoconductance (MC) is observed across a broad temperature range, spanning the superconducting transition region and persisting to temperatures well above 𝑇𝑐 ."
- **Location:** p. 4; Fig. 2a–g
- **Type:** observation
- **Tier:** 1, a routine observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (normalized R(B), 27–78 K); Fig. 2b–g
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-17

### C-02
- **Text (verbatim):** "The superconducting transition temperature obtained from the 𝑅(𝑇) measurements is approximately 𝑇𝑐 ≈ 66.5 K."
- **Location:** p. 6; Fig. 2h; Fig. S3b
- **Type:** quantity
- **Tier:** 2, a fitted parameter within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3b: SF fit over 72–80 K for B08D
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-15, P-23

### C-03
- **Text (verbatim):** "the corresponding 𝐷 was constrained to the range of 10−4 –10−6 m2 /s during the fitting procedure."
- **Location:** p. 6; Eq. 13
- **Type:** method
- **Tier:** 1, a statement of procedure
- **Headline:** no
- **Evidence offered in the paper:** Eq. 13; the justification Bc2(0) of 50–150 T
- **References cited for it:** [48], [49]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14, P-16, P-24

### C-04
- **Text (verbatim):** "Overall, the experimental MC in the temperature range of 68 K– 78 K is well described by the SF model."
- **Location:** p. 6; Fig. 2b–d
- **Type:** observation
- **Tier:** 2, a fit result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b–d (68, 72, 78 K); four free parameters (Tc, C, τφ, D), none of C and D reported
- **References cited for it:** [47], [5]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-10, P-21, P-24

### C-05
- **Text (verbatim):** "The extracted dephasing time, 𝜏𝜙 , increases from approximately 4 × 10−11 s to 4 × 10−10 s as the temperature approaches 𝑇𝑐 ."
- **Location:** p. 6
- **Type:** quantity
- **Tier:** 2, a fitted parameter within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; no table or figure of τφ(T)
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-16, P-24

### C-06
- **Text (verbatim):** "𝓁𝜙 increases with decreasing temperature, reaching approximately 278 nm at 68 K, indicating the development of long-range phase coherence as the system approaches 𝑇𝑐 ."
- **Location:** p. 6; Fig. 2b–d; Eq. 18
- **Type:** quantity
- **Tier:** 2, a derived quantity within an established framework
- **Headline:** no
- **Evidence offered in the paper:** ℓφ values printed on Fig. 2b–d (277.81, 135.69, 28.00 nm)
- **Depends on:** C-03, C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-14, P-16

### C-07
- **Text (verbatim):** "the MC is well described by the SF model, indicating that fluctuation-induced Cooper pairs provide the dominant contribution to the conductivity."
- **Location:** p. 6; Fig. 2b–d
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b–d; no alternative model fitted
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-24

## Group D: WAL-like cusp (80–90 K) and controls

### D-01
- **Text (verbatim):** "The ∆𝐺(𝐵) curves in the temperature range of 90–82 K are well described by the HLN model, as shown in Figs. 2(g) and 2(f), yielding excellent agreement with the experimental data."
- **Location:** p. 5; Fig. 2f–g; Fig. S6
- **Type:** observation
- **Tier:** 2, a fit result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f (82 K), 2g (90 K) over ±0.8 T; Fig. S6 residual at 82 K; two free parameters (α′, ℓφ)
- **References cited for it:** [43]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-10, P-21, P-25

### D-02
- **Text (verbatim):** "The extracted prefactor 𝛼 ′ remains below unity (0.85 at 82 K, 0.15 at 90 K) throughout this temperature range"
- **Location:** p. 5; Fig. 2e–g
- **Type:** quantity
- **Tier:** 2, a fitted parameter within an established framework
- **Headline:** no
- **Evidence offered in the paper:** values printed on Fig. 2e–g (80 K: 3.76; 82 K: 0.85; 90 K: 0.15)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-25

### D-03
- **Text (verbatim):** "consistent with transport dominated by weak antilocalization (WAL)."
- **Location:** p. 5 (the end of the sentence that begins at D-02)
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** D-01 and D-02; no parallel-field or other discriminating measurement
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25, P-26, P-27

### D-04
- **Text (verbatim):** "The genesis of WAL may be attributed to spin orbit coupling arising from heavy Bi atoms and the broken inversion symmetry at the film surface and the film/SrTiO3 interface."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no spin–orbit length is extracted
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-05
- **Text (verbatim):** "The quadratic model fails to reproduce the measured field dependence adequately, whereas the Hikami–Larkin–Nagaoka (HLN) expression provides a better description."
- **Location:** p. 5; Fig. 2e–g
- **Type:** comparison
- **Tier:** 2, a model comparison within an established framework
- **Headline:** no
- **Evidence offered in the paper:** dashed −B² curves in Fig. 2e–g; no goodness-of-fit numbers
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-21, P-25

### D-06
- **Text (verbatim):** "These observations suggest a narrow crossover region around 80 K, where SF and WAL coexist and contribute simultaneously to the observed MC."
- **Location:** p. 6; Fig. 2e
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e at 80 K: SF-only and HLN-only curves, neither of which fits; the sum of Eq. 8 is not fitted
- **Depends on:** C-04, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-24

### D-07
- **Text (verbatim):** "The residual is randomly distributed about zero and does not exhibit any systematic trend or discernible feature"
- **Location:** SI Sec. 6, p. 16; Fig. S6b
- **Type:** observation
- **Tier:** 1, a routine description of a residual
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6b, 82 K only
- **Supplementary material:** fully needed; available
- **Checklist items:** P-21

### D-08
- **Text (verbatim):** "Measurements on non-superconducting control samples show no WAL-like features"
- **Location:** Abstract, p. 1; Introduction, p. 2 (p. 5 words it "Non-superconducting control films show no such cusp"); Fig. S5, p. 15
- **Type:** observation
- **Tier:** 2, a control observation within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. S5: one sample (B59g), R(T) and R(B) at 2 K only
- **Supplementary material:** fully needed; available
- **Checklist items:** P-6, P-12, P-19

### D-09
- **Text (verbatim):** "indicating that the WAL over narrow temperature window, emerges only in conjunction with superconducting fluctuations."
- **Location:** Abstract, p. 1 (Introduction, p. 2, words it "these signatures arise specifically in conjunction with superconducting correlations"); Sec. 5 of the SI, p. 15
- **Type:** interpretation
- **Tier:** 3, would change the accepted reading of cusps in cuprate films
- **Headline:** yes
- **Evidence offered in the paper:** D-08 only
- **Depends on:** D-03, D-08
- **Supplementary material:** fully needed; available
- **Checklist items:** P-6, P-7, P-11, P-12

### D-10
- **Text (verbatim):** "Above 100 K, superconducting fluctuations are absent; however, a narrow crossover region between 100 and 110K still exhibits a low-field cusp in the MC, which is well described by the WAL model"
- **Location:** SI Sec. 2, p. 12; Fig. S2a, f
- **Type:** observation
- **Tier:** 2, a fit result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2a (110 K, HLN fit); Fig. S2f (105 K, no fit)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-10, P-15, P-18, P-26

## Group E: Hall effect

### E-01
- **Text (verbatim):** "In marked contrast, the superconducting BSCCO films exhibit a strong temperature dependence in the slope of the Hall resistance."
- **Location:** p. 6; Fig. 3a
- **Type:** observation
- **Tier:** 1, a routine observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (B08D only)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-19

### E-02
- **Text (verbatim):** "This behavior is most clearly evidenced by the temperature at which 𝑅𝑥𝑦 undergoes a sign reversal [Fig. 3(b)]."
- **Location:** p. 6; Fig. 3b
- **Type:** observation
- **Tier:** 1, a routine observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; points about 5 K apart
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-19

### E-03
- **Text (verbatim):** "Notably, in the vicinity of the superconducting transition temperature, the Hall carrier concentration changes sign from hole-like to electron-like."
- **Location:** p. 6; Fig. 3
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; no carrier density is computed
- **References cited for it:** [51]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-30

### E-04
- **Text (verbatim):** "Hall measurements further reveal a concomitant sign reversal of the dominant carrier response"
- **Location:** Abstract, p. 1; Fig. 3 and text, p. 6
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, sample B08D
- **Depends on:** E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-19, P-30

### E-05
- **Text (verbatim):** "Such a Hall sign reversal near the superconducting transition indicates a breakdown of simple single-band transport and points to the participation of additional transport channels or collective excitations"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3; the citation
- **References cited for it:** [51]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-30

### E-06
- **Text (verbatim):** "pointing to a substantial reorganization of transverse transport coincident with the onset of superconductivity."
- **Location:** Abstract, p. 1 (pp. 2 and 7 make the same point in other words)
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13

### E-07
- **Text (verbatim):** "Together, the correlated appearance of WAL-like MC and Hall sign reversal indicates a profound restructuring of the transport landscape in the vicinity of the superconducting transition"
- **Location:** p. 7
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h (WAL band 80–90 K) and Fig. 3b (sign change about 78 K)
- **Depends on:** D-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13

## Group F: Regime map and headline conclusions

### F-01
- **Text (verbatim):** "Upon cooling below ∼ 90 K, the transport enters a WAL regime spanning approximately 80 K to 90 K."
- **Location:** p. 6; Fig. 2h
- **Type:** observation
- **Tier:** 2, a result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h (B08D); for B18 the SI gives 100–110 K as the WAL window
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-20

### F-02
- **Text (verbatim):** "The temperature range between 𝑇BKT and 𝑇𝑐 corresponds to the BKT regime."
- **Location:** p. 6; Fig. 2h
- **Type:** interpretation
- **Tier:** 2, a result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2h; T_BKT = 39.9 K and Tc = 66.5 K
- **Depends on:** B-11, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-28

### F-03
- **Text (verbatim):** "the BSCCO thin film can be treated as a quasi two-dimensional superconductor."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, a framework choice that the analysis depends on
- **Headline:** no
- **Evidence offered in the paper:** ℓφ ≈ 277 nm against the film thickness, BKT behavior in R(T) and I–V, and τφ ≫ τ
- **Depends on:** B-09, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-27

### F-04
- **Text (verbatim):** "Furthermore, the results demonstrate a quasi two-dimensional transport as observed via the BKT transition in our thin films."
- **Location:** Conclusion, p. 7
- **Type:** interpretation
- **Tier:** 2, a result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** B-09 (B18) and F-03
- **Depends on:** B-09, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13, P-27

### F-05
- **Text (verbatim):** "establish SF as the dominant mechanism governing MC across the transition regime."
- **Location:** Abstract, p. 1 (the Conclusion, p. 7, says "governed primarily by SF rather than by only quantum interference")
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b–d, Fig. S2b–e; Figs. 1d, S3b
- **Depends on:** B-02, C-04, C-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-12, P-24, P-26

### F-06
- **Text (verbatim):** "In the narrow temperature window well above 𝑇𝑐 where SF does not exist, a cusp in MC can be attributed to WAL-like signature well described by the Hikami–Larkin–Nagaoka (HLN) framework."
- **Location:** Abstract, p. 1 (the Conclusion, p. 7, words it differently); Fig. 2e–g
- **Type:** interpretation
- **Tier:** 2, a mechanism claim within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2e–g (82, 90 K for B08D); Fig. S2a (110 K for B18)
- **Depends on:** D-01, D-03, D-09
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-10, P-24, P-25, P-26

### F-07
- **Text (verbatim):** "Together, these observations establish that magnetotransport in BSCCO thin films near the superconducting transition is primarily governed by superconducting-fluctuation and vortex-dynamics physics, with quantum interference playing at most a subordinate, non-universal role confined to a narrow precursor regime."
- **Location:** Abstract, p. 1 (the Conclusion, p. 7, makes a weaker statement in other words)
- **Type:** interpretation
- **Tier:** 3, would change how cuprate magnetotransport near Tc is read
- **Headline:** yes
- **Evidence offered in the paper:** F-05, F-06, B-12, D-09, E-04
- **Depends on:** B-12, D-09, E-04, F-05, F-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11, P-12, P-13

### F-08
- **Text (verbatim):** "Our results motivate theoretical treatments that prioritize the interplay between superconducting correlations and collective pairing excitations over quasiparticle interference in describing quantum-coherent transport in cuprate superconductors."
- **Location:** Abstract; Conclusion, p. 7 (worded there as "prioritize the interplay between SF and interference corrections, rather than treating the two on equal footing")
- **Type:** significance
- **Tier:** 2, an implication of the results
- **Headline:** no (a recommendation to theorists that follows from F-07, not a result the title or abstract stands on; settled in Phase 3)
- **Evidence offered in the paper:** F-07
- **Depends on:** F-07
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group G: Imported claims, reproducibility and significance

### G-01
- **Text (verbatim):** "In superconductors, the persistence of a cusp in MC well beyond this expected window is therefore more naturally understood as a signature of superconducting fluctuations that grow in strength as 𝑇 → 𝑇𝑐 , rather than as an intrinsic weak anti-localization effect."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 2, a framing statement that bears on how the 80–90 K cusp is read
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence at this point; the results later assign the 80–90 K cusp to WAL
- **References cited for it:** [9], [10], [11] for the preceding sentence
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13

### G-02
- **Text (verbatim):** "A crossover from WAL/WL-like feature to a rapidly growing SFs contribution has been reported in ultra-thin conventional 𝑠-wave superconductors such as NbN [24], TiN [5] and Sn1−𝑥 In𝑥 Te [7]."
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 1, a statement taken from other work
- **Headline:** no
- **Evidence offered in the paper:** the citations
- **References cited for it:** [24], [5], [7]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### G-03
- **Text (verbatim):** "SFs are indeed reported in BSCCO, however, the measurement methods are spectroscopic rather than via electronic transport [25, 26], our work aims to address this lacunae."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 1, a statement of novelty
- **Headline:** no
- **Evidence offered in the paper:** the citations
- **References cited for it:** [25], [26]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### G-04
- **Text (verbatim):** "The results for sample B08D are in excellent agreement with those obtained for sample B18, demonstrating that the evolution of the transport mechanisms across the superconducting transition is highly reproducible across different samples."
- **Location:** SI Sec. 3, p. 13; Table S3
- **Type:** comparison
- **Tier:** 2, a reproducibility claim for a headline result
- **Headline:** no
- **Evidence offered in the paper:** Table S3 and Figs. 1, 2, S2, S3: T_BKT 67 and 33 K (Table S3), Tc0 79 and 74 K, SF regime 78–100 K and 66.5–80 K, WAL regime 100–110 K and 80–90 K
- **Depends on:** B-12, F-05, F-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15, P-19

### G-05
- **Text (verbatim):** "The observation of the same evolution of the MC in sample B06C further confirms that the transport behavior across the superconducting transition is highly reproducible across multiple samples."
- **Location:** SI Sec. 4, p. 14; Fig. S4
- **Type:** comparison
- **Tier:** 2, a reproducibility claim for a headline result
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4b–f: R(B) traces at 90–72 K, no fits
- **Depends on:** G-04
- **Supplementary material:** fully needed; available
- **Checklist items:** P-10, P-19

### G-06
- **Text (verbatim):** "Hall sign reversal has previously been reported in cuprate superconductors and has been attributed to vortex dynamics governed by the Lorentz force and pinning effects"
- **Location:** p. 6
- **Type:** citation
- **Tier:** 1, a statement taken from other work
- **Headline:** no
- **Evidence offered in the paper:** the citation
- **References cited for it:** [52]
- **Supplementary material:** not needed
- **Checklist items:** P-30

### G-07
- **Text (verbatim):** "Moreover, superconducting fluctuations and vortex-like excitations are known to strongly modify transverse transport coefficients above and near 𝑇𝑐 , giving rise to anomalous Hall responses"
- **Location:** pp. 6–7
- **Type:** citation
- **Tier:** 1, a statement taken from other work
- **Headline:** no
- **Evidence offered in the paper:** the citation
- **References cited for it:** [53]
- **Supplementary material:** not needed
- **Checklist items:** P-30

### G-08
- **Text (verbatim):** "the large-area films synthesized and used in the experiments here are readily suitable for nano-fabrication, while the relatively straightforward growth technique offers a practical route toward realizing functional cryogenic devices [54, 55, 56] at high temperatures."
- **Location:** Conclusion, p. 7
- **Type:** significance
- **Tier:** 1, an implication
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no device is made
- **References cited for it:** [54], [55], [56]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting fluctuations (SF), arising from Cooper-pair-driven interactions..." | G-01, G-02 |
| Abstract 2: "In some systems, this fluctuation-dominated regime is preceded by a narrow window..." | G-02 |
| Abstract 3: "Here, we report magnetotransport measurements on thin films..." | F-05, B-02, C-07 |
| Abstract 4: "In the narrow temperature window well above Tc where SF does not exist..." | F-06, D-01, D-03 |
| Abstract 5: "Closer to the transition (TBKT), we observe signatures consistent with..." | B-12, B-06, B-09 |
| Abstract 6: "Measurements on non-superconducting control samples show no WAL-like features..." | D-08, D-09 |
| Abstract 7: "Hall measurements further reveal a concomitant sign reversal..." | E-04, E-06, E-02, E-03 |
| Abstract 8: "Together, these observations establish that magnetotransport..." | F-07 |
| Abstract 9: "Our results motivate theoretical treatments..." | F-08 |
| Conclusion 1: "In summary, our magnetotransport study of large-area BSCCO thin films demonstrates..." | F-05, F-07 |
| Conclusion 2: "While a WAL-like correction to the MC is observed, it is confined to a narrow temperature window..." | F-06, F-01, D-06 |
| Conclusion 3: "Furthermore, the results demonstrate a quasi two-dimensional transport..." | F-04, F-03 |
| Conclusion 4: "This motivates future theoretical treatments..." | F-08 |
| Conclusion 5: "In addition, the large-area films synthesized and used in the experiments here are readily suitable..." | G-08, A-03 |
| Introduction last paragraph: "In this work, we report a smooth crossover from WAL-like MC to an SF-dominated regime..." | F-05, F-06, F-01, D-06 |
| Introduction: "We demonstrate that the appearance of WAL-like features is confined to a narrow temperature window..." | F-01, F-06 |
| Intro: "Measurements on non-superconducting control samples show no WAL-like features, indicating..." | D-08, D-09 |
| Sec. 2: "Our samples exhibit 2212 phase of BSCCO..." | A-01, A-02 |
| Sec. 2: "The combined SF fit yields Tc = 76.19 K..." | B-01, B-03, B-04, B-02 |
| Sec. 2: "Applying this model over ≈ 68–78 K yields TBKT = 66.85 K..." | B-05, B-06 |
| Sec. 2: "The intersection of the experimentally determined α(T) curve with the universal line..." | B-07, B-08, B-09, B-10 |
| Sec. 2: "Since the phase coherence length extracted from the MC analysis at 68 K..." | F-03 |
| Sec. 2: "The ∆G(B) curves in the temperature range of 90–82 K are well described by the HLN model..." | D-01, D-02, D-03, D-04, D-05 |
| Sec. 2: "This expression was used to fit the MC data in the temperature range of 68–80 K..." | C-03, C-04, C-05, C-06, C-07 |
| Sec. 2: "Figure 2(h) summarizes the different transport regimes..." | F-01, F-02, B-11, C-02 |
| Sec. 2: "We next examine the temperature dependence of the Hall resistance..." | E-01, E-02, E-03, E-05, G-06, G-07, E-07 |
| SI Secs. 1–6 and Table S3 | A-01, A-03, D-07, D-10, G-04, G-05, D-08 |

## Reading list for Phase 4

Every reference given high priority in Phase 1: [8]/[43] (HLN), [47], [5], [39], [41], [52], [53], [48], [49], [34]. The main outside support for the headline and tier-3 claims is: [41] for the I–V part of B-12 and F-04; [47] and [5] for F-05 and F-06; [52] and [53] for E-04; [8] for F-06. No further reference is added.
