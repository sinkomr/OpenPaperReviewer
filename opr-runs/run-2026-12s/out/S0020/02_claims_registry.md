# Phase 2: Claims registry

Page numbers refer to the 9-page arXiv PDF. Quotes are as extracted by `pdftotext` (so "28 Si" and "T2 *" carry the PDF's spacing).

## Group A: Growth and composition

### A-01
- **Text (verbatim):** "Secondary-ion mass spectrometry (SIMS) confirms an epilayer 28 Si isotopic purity of 99.997%, with 29 Si suppressed below 30 ppm."
- **Location:** Abstract; Sec. II.A p. 2; Fig. 1a p. 3
- **Type:** quantity
- **Tier:** 2: a new value within an established framework (below the 99.992 % CVD value of an earlier industrial report, per its title)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a SIMS depth profile; precursor mass-spectrometry values (p. 2); statement that "nominal values calibrated against standard samples; the relative uncertainty increases near the SIMS detection limit"
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-17, P-23, P-24, P-25

### A-02
- **Text (verbatim):** "Mass-spectrometry analysis confirmed that the 28 Si isotopic abundance of the precursor reached 99.99772% ± 0.00025%"
- **Location:** Sec. II.A p. 2
- **Type:** quantity
- **Tier:** 1: routine assay of a gas
- **Headline:** no
- **Evidence offered in the paper:** asserted; no spectrum, instrument or method
- **References cited for it:** [4], [10]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### A-03
- **Text (verbatim):** "This sharp concentration gradient reflects a well-defined, diffusion-limited interface formed during growth."
- **Location:** Sec. II.A p. 2; Fig. 1a
- **Type:** interpretation
- **Tier:** 1: standard SIMS profile feature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, rise of 29Si and 30Si between ≈ 83 and ≈ 92 nm
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### A-04
- **Text (verbatim):** "the high-contrast compositional modulation confirms atomically abrupt interfaces and excellent growth-control precision [12]"
- **Location:** Sec. II.A p. 3; Fig. 1b
- **Type:** interpretation
- **Tier:** 2: a stronger statement than SIMS depth resolution normally allows
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b SIMS profile of the superlattice
- **References cited for it:** [12]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-18, P-26

### A-05
- **Text (verbatim):** "The atomic-force-microscopy (AFM) inset shows an atomically smooth surface with a root-mean-square (RMS) roughness of only 0.07 nm."
- **Location:** Sec. II.A p. 2; Fig. 1a inset
- **Type:** observation
- **Tier:** 1: routine AFM of an epitaxial surface
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a inset (10 µm scan), Fig. 1b inset 0.08 nm
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-06
- **Text (verbatim):** "The atomically flat, strain-free, defect-free interfaces revealed by AFM and HRTEM confirm that isotopic engineering at this purity does not compromise crystalline perfection"
- **Location:** Discussion p. 7; Sec. II.A p. 3; Fig. 2
- **Type:** interpretation
- **Tier:** 2: absence of defects over a device-relevant volume needs more than a nanometre-scale field of view
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b–d HRTEM with FFT insets (1 nm scale bars); Fig. 1 AFM insets
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-18

### A-07
- **Text (verbatim):** "Here we report the epitaxial growth of high-purity 28 Si on float-zone silicon using an industrial reduced-pressure chemical vapour deposition (RPCVD) system."
- **Location:** Abstract; Sec. II.A p. 2; Methods p. 8
- **Type:** method
- **Tier:** 1: standard epitaxy
- **Headline:** no
- **Evidence offered in the paper:** growth conditions (650 °C, 28SiH4 from enriched SiF4) and Fig. 1
- **References cited for it:** [4], [10]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-20

## Group B: Thermal stability and annealing

### B-01
- **Text (verbatim):** "Upon increasing the temperature to 950 °C (Fig. 3(c)), the RMS roughness rises slightly to 0.26 nm and numerous nanoscale dark pits nucleate on the surface (blue arrows)."
- **Location:** Sec. II.B p. 3–4; Fig. 3
- **Type:** observation
- **Tier:** 1: routine AFM of annealed surfaces
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–f with RMS values
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### B-02
- **Text (verbatim):** "This evolution path therefore validates the classical defect-mediated oxide-decomposition model (Tromp et al., 1985) [14]."
- **Location:** Sec. II.B p. 4
- **Type:** interpretation
- **Tier:** 2: assignment of a mechanism in a known framework
- **Headline:** no
- **Evidence offered in the paper:** AFM images only (Fig. 3); no oxide thickness, chemistry or cross-section
- **References cited for it:** [14]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### B-03
- **Text (verbatim):** "we map the defect-mediated decomposition of the native oxide and the injection of non-equilibrium vacancies"
- **Location:** Abstract; Sec. II.B p. 3–4; Fig. 3c caption; Discussion p. 7
- **Type:** interpretation
- **Tier:** 2: a vacancy-injection mechanism needs a vacancy-sensitive measurement
- **Headline:** no
- **Evidence offered in the paper:** AFM pits; the sentence "The injected non-equilibrium vacancies may additionally be captured by interstitial oxygen to form stable vacancy–oxygen (Si-A) centres [15]"; no measurement of vacancies or oxygen
- **References cited for it:** [14], [15]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### B-04
- **Text (verbatim):** "we identify a thermal-budget window below 950 °C within which the thin-layered structure of 28 Si remains intact"
- **Location:** Abstract; Sec. II.B p. 4–6; Fig. 3, 4; Discussion p. 7
- **Type:** quantity
- **Tier:** 2: a new process limit; must reflect the device thermal steps it is meant to bound
- **Headline:** yes
- **Evidence offered in the paper:** AFM at 850 °C and 950 °C (5 min) and SIMS of a 10 nm/10 nm superlattice at 850, 950, 1050, 1150 °C (Fig. 3, 4)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6, P-13, P-20, P-21, P-26, P-27

### B-05
- **Text (verbatim):** "indicating that long-range bulk diffusion has driven vigorous intermixing between the ultra-thin 10-nm layers."
- **Location:** Sec. II.B p. 5; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SIMS of the 1050 °C, 5 min sample (Fig. 4); AFM RMS 2.58 nm (Fig. 3d)
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### B-06
- **Text (verbatim):** "Rather, the 1150 °C thermal budget triggers morphological disintegration through Rayleigh capillary instability [18], causing the continuous 10 nm films to rupture and dewet into isolated 3D hemispherical islands."
- **Location:** Sec. II.B p. 5; Fig. 3e,f; Fig. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** AFM of the 1150 °C samples (islands, RMS 21.6 and 23.1 nm) and SIMS flat at natural abundance
- **References cited for it:** [18]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### B-07
- **Text (verbatim):** "in a temperature window where the vacancy and self-interstitial mechanisms make comparable contributions to silicon self-diffusion [16,17]"
- **Location:** Sec. II.B p. 5
- **Type:** citation
- **Tier:** 1: textbook-level statement taken from the literature
- **Headline:** no
- **Evidence offered in the paper:** cited only
- **References cited for it:** [16], [17]
- **Supplementary material:** not needed
- **Checklist items:** P-26

## Group C: Low-temperature magnetotransport

### C-01
- **Text (verbatim):** "The mobility peaks at ∼12,858 cm2 V-1 s-1 near n ≈ 1.3 × 1012 cm-2"
- **Location:** Abstract ("At ∼1.5 K"); Sec. II.C p. 4–5; Fig. 5c
- **Type:** quantity
- **Tier:** 2: a new device value within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c; device described p. 4; temperature "10 mK to 2700 mK" (p. 4)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-18, P-19, P-20

### C-02
- **Text (verbatim):** "Dingle analysis yields a quantum scattering time τ q = 0.659 ps"
- **Location:** Abstract; Sec. II.C p. 5–6; Fig. 5d
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d (SdH trace); the Dingle plot is not shown
- **References cited for it:** [19], [20]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-9, P-10, P-16, P-17, P-28

### C-03
- **Text (verbatim):** "The resulting single-particle level broadening, Γ = 498 µeV, is in excellent agreement with the classically reported value (480 µeV) [21]."
- **Location:** Sec. II.C p. 6; Abstract (499 µeV)
- **Type:** comparison
- **Tier:** 1: arithmetic comparison with a stated source
- **Headline:** no
- **Evidence offered in the paper:** cited value [21]
- **References cited for it:** [21]
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-29

### C-04
- **Text (verbatim):** "yields an electron effective mass of m* = 0.1872 m0 , in excellent agreement with the transverse effective mass of bulk single-crystal silicon."
- **Location:** Sec. II.C p. 5–6
- **Type:** quantity
- **Tier:** 1: standard LK analysis against a known value
- **Headline:** no
- **Evidence offered in the paper:** asserted; no temperature-dependent amplitudes shown
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-15

### C-05
- **Text (verbatim):** "a transport relaxation time τ t = 1.48 ps (derived from the Hall mobility)"
- **Location:** Sec. II.C p. 6
- **Type:** quantity
- **Tier:** 1: τt = µ m*/e
- **Headline:** no
- **Evidence offered in the paper:** stated; µ and m* are given elsewhere in the same section
- **Depends on:** C-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### C-06
- **Text (verbatim):** "These oscillations onset at the very low field Beff ≈ 0.5 T (Fig. 5(d)), confirming the low disorder within the enriched channel."
- **Location:** Sec. II.C p. 5; Fig. 5d
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d arrow labelled B_eff
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### C-07
- **Text (verbatim):** "place the induced 2DEG among the cleanest reported for MOS-gated silicon [21]"
- **Location:** Discussion p. 7
- **Type:** comparison
- **Tier:** 2: a ranking against the literature
- **Headline:** no
- **Evidence offered in the paper:** cited [21] only
- **References cited for it:** [21]
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-29

### C-08
- **Text (verbatim):** "strongly demonstrate that the RPCVD-grown enriched 28 Si film provides a promising material platform for constructing high-coherence spin-qubit devices"
- **Location:** Sec. II.C p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no (the abstract's version of this conclusion is E-01)
- **Evidence offered in the paper:** Hall-bar results (C-01 to C-06) at n ≈ 10^12 cm^-2
- **Depends on:** C-01, C-02, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group D: Spin-qubit demonstration

### D-01
- **Text (verbatim):** "a lateral double quantum dot was fabricated on the enriched 28 Si-MOS structure [40]"
- **Location:** Sec. II.D p. 5–6; Fig. 6a
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a charge-stability diagram; no gate layout, wafer or SIMS of this wafer
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-20, P-32

### D-02
- **Text (verbatim):** "displaying the characteristic chevron pattern that confirms coherent Rabi oscillations"
- **Location:** Sec. II.D p. 6; Fig. 6b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-03
- **Text (verbatim):** "a dephasing time T2 * = 616.6 ± 24.5 ns is extracted by fitting a stretched-exponential envelope with a damped cosine. A Hahn-echo measurement (Fig. 6(d)) suppresses quasi-static noise and yields a coherence time T2 Hahn = 28.8 ± 0.9 µs"
- **Location:** Abstract; Sec. II.D p. 6; Fig. 6c,d
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6c (Ramsey) and 6d (Hahn echo) with fits; uncertainties are fit standard errors
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-20, P-23

### D-04
- **Text (verbatim):** "a more than forty-fold enhancement over T2 *, consistent with the efficient refocusing of slowly fluctuating nuclear-spin and charge noise."
- **Location:** Sec. II.D p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the ratio of D-03 values; no noise spectroscopy, no CPMG, no comparison device
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-30

### D-05
- **Text (verbatim):** "interleaved benchmarking of the X and Y (π) gates yields single-qubit average gate fidelities of 99.91% and 99.90%, respectively (i.e., up to ∼99.9%; 95% confidence interval)"
- **Location:** Abstract; Sec. II.D p. 6; Fig. 6e
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6e (16 points per curve, no error bars); formula F = 1 − (1 − p_inter/p_ref)/2
- **References cited for it:** [24], [25]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-4, P-9, P-11, P-23, P-31

### D-06
- **Text (verbatim):** "These figures are competitive with early single-qubit demonstrations on laboratory-grown 28 Si [7,26]"
- **Location:** Discussion p. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** cited [7], [26] only
- **References cited for it:** [7], [26]
- **Depends on:** D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-30

## Group E: Interpretation, background and significance

### E-01
- **Text (verbatim):** "Our results establish industrial RPCVD as a promising route toward high-coherence, high-fidelity silicon spin qubits."
- **Location:** Abstract (last sentence); Discussion p. 7
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** A-01, B-04, C-01 to C-08, D-03 to D-05
- **Depends on:** A-01, B-04, D-03, D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14, P-15, P-30, P-32

### E-02
- **Text (verbatim):** "We have demonstrated that an industrial RPCVD system can grow 28 Si epilayers with an isotopic purity of 99.997% (29 Si ≤ 30 ppm) — approaching the level of specialized laboratory enrichment [7,8,10] — directly on high-resistivity FZ-Si substrates."
- **Location:** Discussion p. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** no (it restates A-01 and A-07 with a comparison)
- **Evidence offered in the paper:** A-01; Fig. 1a photo of a wafer marked "200 mm"; the Discussion itself states "wafer-level uniformity, thickness control, and integration with 300-mm CMOS substrates remain to be demonstrated"
- **References cited for it:** [7], [8], [10], [11]
- **Depends on:** A-01, A-07
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-15

### E-03
- **Text (verbatim):** "this high-purity isotopic material platform has previously enabled an ultrafast coherent qubit operation in a collaborating group"
- **Location:** Sec. II.C p. 4
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence or citation
- **Supplementary material:** not needed
- **Checklist items:** P-1

### E-04
- **Text (verbatim):** "≈ 1 µs in natural silicon) [6]"
- **Location:** Introduction p. 1 (sentence: "...one of the core mechanisms limiting qubit coherence (T2 * ≈ 1 µs in natural silicon) [6]")
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cited only
- **References cited for it:** [6]
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-30

### E-05
- **Text (verbatim):** "the residual 29 Si nuclear spins in natural silicon impose a hyperfine dephasing limit that must be lifted by isotopic purification"
- **Location:** Abstract; Introduction p. 1
- **Type:** citation
- **Tier:** 1: established background
- **Headline:** no
- **Evidence offered in the paper:** cited background [4–9]
- **References cited for it:** [4], [5], [7]–[9]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Silicon quantum-dot spin qubits are among the most promising routes…" | E-05 |
| Abstract 2: "Here we report the epitaxial growth of high-purity 28 Si…" | A-07 |
| Abstract 3: "Secondary-ion mass spectrometry (SIMS) confirms…" | A-01 |
| Abstract 4: "Through a systematic vacuum annealing matrix (850–1150 °C)…" | B-01, B-02, B-03, B-04 |
| Abstract 5: "At ∼1.5 K, magneto-transport reveals…" | C-01, C-02 |
| Abstract 6: "A double quantum dot fabricated on this platform exhibits…" | D-01, D-03, D-05 |
| Abstract 7: "Our results establish industrial RPCVD…" | E-01 |
| Conclusion/Discussion 1: "We have demonstrated that an industrial RPCVD system can grow…" | E-02, A-01 |
| Discussion 2: "The atomically flat, strain-free, defect-free interfaces…" | A-06 |
| Discussion 3: "Our systematic annealing study establishes a clear thermal-budget window…" | B-04, B-03, B-06 |
| Discussion 4: "The transport and qubit results close the loop…" | C-01, C-02, C-07, D-03, D-05 |
| Discussion 5: "These figures are competitive with early single-qubit demonstrations…" | D-06 |
| Discussion 6: "Industrial-scale isotopic enrichment and CMOS-compatible RPCVD growth make this platform compatible…" | E-02 (the limitation is stated by the paper) |
| Discussion 7: "Further reductions in 29 Si concentration…" (outlook, no result claimed) | none (forward-looking, no testable result) |
| Sec. II.A, "A steep isotopic transition…" | A-03 |
| Sec. II.A, "…confirms atomically abrupt interfaces…" | A-04 |
| Sec. II.A, "The atomic-force-microscopy (AFM) inset…" | A-05 |
| Sec. II.A, "Mass-spectrometry analysis confirmed…" | A-02 |
| Sec. II.B, "…long-range bulk diffusion has driven vigorous intermixing…" | B-05 |
| Sec. II.C, "…a transport relaxation time τ t = 1.48 ps…" | C-05 |
| Sec. II.C, "These oscillations onset at the very low field…" | C-06 |
| Sec. II.C, "…these excellent magnetotransport metrics…" | C-08 |
| Sec. II.C, "Importantly, this high-purity isotopic material platform…" | E-03 |
| Sec. II.D, "Coherent spin manipulation…" | D-02 |
| Introduction, "…(T2 * ≈ 1 µs in natural silicon) [6]" | E-04 |

## Reading list for Phase 4

[21] (sole outside benchmark for C-03, C-07; opened in full), [6] (source for E-04, benchmark for D-04, E-01; opened in full), [26] (D-06; opened in full), [11] (E-02; record only), [14] and [16] (B-02, B-07; records only: content not reachable in this run).
