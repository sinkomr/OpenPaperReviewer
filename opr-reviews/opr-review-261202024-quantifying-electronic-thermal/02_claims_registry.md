# Phase 2: Claims registry

42 claims in six groups. Verbatim quotations are taken from the arXiv v1 PDF (pdftotext; mathematical symbols as extracted).

## Group A: Samples and steady-state optical characterization

### A-01
- **Text (verbatim):** "Our samples include 233 nm and 355 nm a-Si:H films on fused silica substrates, which exhibit distinct standing wave patterns."
- **Location:** Sec. II A, p. 2
- **Type:** method
- **Tier:** 1, standard PECVD films; ordinary description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) (233 nm R/T fringes); SM Figs. S5-S6 (355 nm)
- **Supplementary material:** partly needed (355 nm data in SM); available
- **Checklist items:** P-21, P-43, P-44

### A-02
- **Text (verbatim):** "The validity of our εr determination (Fig. 2(b)) was confirmed by comparing the steady-state R and T measurements to TMM calculations (Fig. 2(a))."
- **Location:** Sec. III A, p. 4; Fig. 2(a,b)
- **Type:** method
- **Tier:** 1, routine cross-check of ellipsometric constants
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a); SM Fig. S1
- **References cited for it:** [41]
- **Supplementary material:** partly needed (Fig. S1); available
- **Checklist items:** P-21, P-23, P-24

### A-03
- **Text (verbatim):** "In agreement with commonly reported values, a-Si:H exhibits a bandgap of Eg = 1.72 eV and an Urbach tail of Eu = 0.05 eV"
- **Location:** Sec. III A, p. 4; Table I
- **Type:** quantity
- **Tier:** 1, typical values for device-grade a-Si:H
- **Headline:** no
- **Evidence offered in the paper:** Table I (CL fit), no uncertainties
- **References cited for it:** [41]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-22, P-24

### A-04
- **Text (verbatim):** "We find that the mobility edge is located 0.04 eV above Eg (Fig. 1(b))."
- **Location:** Sec. III A, p. 4; Fig. 1(b); Table I
- **Type:** interpretation
- **Tier:** 2, identifies a fit parameter with a physical electronic threshold
- **Headline:** no
- **Evidence offered in the paper:** Table I: Et - Eg = 1.7624 - 1.7185 eV; asserted identification
- **References cited for it:** [41]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-25

### A-05
- **Text (verbatim):** "At photon energies above the bandgap, the generation profiles reflect a convolution of the exponential decay of E(z) due to strong absorption and the standing wave mode from interference (Fig. 2(d))."
- **Location:** Sec. III A, pp. 4-5; Fig. 2(c,d)
- **Type:** model
- **Tier:** 1, standard TMM result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c,d); Eq. (2)
- **References cited for it:** [26]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-21

## Group B: Transient optical observations

### B-01
- **Text (verbatim):** "The ∆R/R spectra exhibit dispersive-type lineshapes while the ∆T/T spectra exhibit negative signals, indicating that the samples become more opaque after photoexcitation."
- **Location:** Sec. III B, p. 5; Fig. 3(a,b)
- **Type:** observation
- **Tier:** 1, direct description of data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a,b); SM Figs. S2, S5
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-16

### B-02
- **Text (verbatim):** "The positions of these features are relatively constant over the first 10 ps but then systematically blueshift on longer timescales."
- **Location:** Sec. III B, p. 5; Fig. 3
- **Type:** observation
- **Tier:** 1, direct description of data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a); SM Fig. S2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### B-03
- **Text (verbatim):** "The ∆Abs signal is positive over the measured temporal window, indicating increased absorption in the excited state relative to the ground state."
- **Location:** Sec. III B, p. 5; Fig. 3(c)
- **Type:** observation
- **Tier:** 1, direct description of processed data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c); Eq. (3); App. A
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-16

### B-04
- **Text (verbatim):** "The ∆Abs spectrum is modulated at the spectral positions of the steady-state Fabry–Pérot fringes, which supports the assignment that these peaks originate in part from photonic effects."
- **Location:** Sec. III B, p. 5; Figs. 2(a), 3(c), 5(e)
- **Type:** interpretation
- **Tier:** 1, standard thin-film optics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c), Fig. 5(e,f) green traces
- **References cited for it:** [29], [31]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-30

## Group C: Extended three-temperature model and its outputs

### C-01
- **Text (verbatim):** "In Eq. (4), we use previously reported parameters [19, 23, 44–58] except for the recombination coefficients B and C."
- **Location:** Sec. III C, p. 6; SM II, III
- **Type:** method
- **Tier:** 2, defines which model inputs are free
- **Headline:** no
- **Evidence offered in the paper:** SM Sec. II A-D, III A
- **References cited for it:** [19], [23], [44]-[58]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-31, P-36

### C-02
- **Text (verbatim):** "We restrict our diffusion model for carrier transport (Eq. (4a)) and thermal transport (Eq. (4d)) to one dimension (along the depth of the film) since the charge carrier density is uniform in the lateral direction within the probing region and carrier diffusion lengths are significantly smaller than the spot size of the probe"
- **Location:** Sec. III C, p. 6
- **Type:** method
- **Tier:** 1, standard geometric approximation
- **Headline:** no
- **Evidence offered in the paper:** Spot sizes, Sec. II D; Fig. 6(b)
- **References cited for it:** [34], [35], [39]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-03
- **Text (verbatim):** "we find that the effective charge carrier lifetime (τc−1 = A + BN + CN2) is approximately 10 ps near the surface for a fluence of 50 µJ · cm−2 in a 233 nm film (Fig. 4(a))."
- **Location:** Sec. III C, p. 6; Fig. 4(a)
- **Type:** model
- **Tier:** 2, derived from the extracted B, C
- **Headline:** no
- **Evidence offered in the paper:** Table II; Fig. 4(a)
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### C-04
- **Text (verbatim):** "As expected, our modeling indicates that this process primarily occurs within the first picosecond due to strong coupling with the phonon subsystem (Gep)."
- **Location:** Sec. III C, p. 6; Fig. 4(b)
- **Type:** model
- **Tier:** 1, reproduces an input time constant
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b), Fig. 6(a); SM II A (tau_ep = 0.3 ps)
- **References cited for it:** [23], [45], [47]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-28, P-38

### C-05
- **Text (verbatim):** "Importantly, the electronic temperature remains elevated over a timescale of 100 ps due to the relatively slow rate of decay of the optical phonon population [63]."
- **Location:** Sec. III E, p. 9; Fig. 6(a)
- **Type:** model
- **Tier:** 2, model statement about hot carriers on long times
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a); SM II A-B
- **References cited for it:** [63]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-31

### C-06
- **Text (verbatim):** "Hence, we observe a time-dependent diffusion coefficient (D), directly linked to the carrier mobility."
- **Location:** Sec. III C, p. 6; Fig. 6(b)
- **Type:** interpretation
- **Tier:** 2, presented as an observation of transport
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b); SM II C, IV
- **References cited for it:** [11], [12], [59]
- **Depends on:** C-05
- **Supplementary material:** fully needed; available
- **Checklist items:** P-6, P-12, P-31

### C-07
- **Text (verbatim):** "the calculated carrier density-dependent diffusion length LD = √(Dτc) [33, 35] exhibits a rapid initial decay due to carrier cooling over the first picosecond, then increases in time as the carrier density and the effective recombination rate decrease (Fig. 6(b))."
- **Location:** Sec. III E, p. 9; Fig. 6(b)
- **Type:** model
- **Tier:** 2, model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b)
- **References cited for it:** [33], [35]
- **Depends on:** C-06, E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15

### C-08
- **Text (verbatim):** "We find that the optical phonon dynamics evolve on 1–10 ps timescales (Fig. 4(c)), and that lattice heating effects dominate on timescales longer than 100 ps (Fig. 4(d))."
- **Location:** Sec. III C, p. 6; Fig. 4(c,d), 6(a)
- **Type:** model
- **Tier:** 1, follows from literature input constants
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c,d), Fig. 6(a); SM II B
- **References cited for it:** [19], [46]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-31

## Group D: Spectral functions, fit quality and extracted optical parameters

### D-01
- **Text (verbatim):** "The frequency-dependent ∆εr can be reconstructed, largely from first principles, following the partitioning of energy into subsystems with a well-defined temporal evolution."
- **Location:** Sec. III D, p. 7
- **Type:** method
- **Tier:** 2, characterizes the nature of the model
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (5)-(8); SM III
- **Depends on:** C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-31, P-36

### D-02
- **Text (verbatim):** "For carriers with excess kinetic energy that are populated at delay times ∆τ ≤ 1 ps (Fig. 5(a), blue), the optical response is approximately Drude-like (CS = 0)"
- **Location:** Sec. III D, p. 7; Fig. 5(a)
- **Type:** model
- **Tier:** 2, model regime statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a); SM III A
- **References cited for it:** [22], [25], [29], [31], [32]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-14, P-28

### D-03
- **Text (verbatim):** "We find that after a delay time of approximately 5 ps the data can be fit with a constant Smith parameter (CS ∼ −0.4)"
- **Location:** Sec. III D, p. 7; Conclusions, p. 9
- **Type:** quantity
- **Tier:** 2, new parameter value within an established model
- **Headline:** yes
- **Evidence offered in the paper:** Asserted; SM III A gives the CS functional form
- **References cited for it:** [60]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-14, P-25, P-32

### D-04
- **Text (verbatim):** "consistent with carrier relaxation into the tail states (Fig. 1(b))"
- **Location:** Sec. III D, p. 7; Conclusions, p. 9
- **Type:** interpretation
- **Tier:** 2, physical reading of a phenomenological parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b) schematic
- **References cited for it:** [12], [31], [60]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-25

### D-05
- **Text (verbatim):** "We verified that this approximation had minimal effect on the accuracy of our model."
- **Location:** Sec. III D, p. 8
- **Type:** method
- **Tier:** 1, robustness statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** partly needed; not in SM
- **Checklist items:** P-10

### D-06
- **Text (verbatim):** "We determine the bandgap temperature coefficient dEg /dT = −(8 ± 1) × 10−4 eV K−1 by adjusting the magnitude of ∆EBG such that the contributions from ∆εBG are appropriate to reproduce the transient optical spectra at late times for several values of Tp."
- **Location:** Sec. III D, p. 8; Conclusions, p. 9
- **Type:** quantity
- **Tier:** 2, value extracted from model fit
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5(b,f); SM III B, Figs. S4, S7
- **References cited for it:** [36]
- **Depends on:** C-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-32, P-37

### D-07
- **Text (verbatim):** "Our result is consistent with previous findings on the temperature dependence of the optical absorption edge of a-Si [36]."
- **Location:** Sec. III D, p. 8
- **Type:** comparison
- **Tier:** 1, comparison with a known range
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [36]
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-42

### D-08
- **Text (verbatim):** "Importantly, our functional form for ∆εr reproduces the experimentally measured ∆R/R, ∆T/T, and ∆Abs as the dominant terms evolve from early (Fig. 5(e)) to late times (Fig. 5(f)) without additional adjustment."
- **Location:** Sec. III E, p. 8; Fig. 5(e,f)
- **Type:** method
- **Tier:** 2, fit quality of the central model
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(e,f); SM Figs. S2, S3 (parameters fixed)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-20, P-34, P-36

### D-09
- **Text (verbatim):** "The calculated εr (z, λ, t) is able to simultaneously reproduce the distinct functional forms of ∆R/R, ∆T/T, and ∆Abs for all measured wavelengths and times [44]."
- **Location:** Sec. III E, p. 8; SM Figs. S2-S7
- **Type:** method
- **Tier:** 2, fit quality of the central model across data sets
- **Headline:** yes
- **Evidence offered in the paper:** SM Figs. S2-S7
- **References cited for it:** [44]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-20, P-34, P-17, P-19

## Group E: Recombination coefficients and comparison with the literature

### E-01
- **Text (verbatim):** "we determine B and C using a set of transient optical measurements over which the fluence is varied from 12.5 to 50 µJ · cm−2."
- **Location:** Sec. III C, p. 6
- **Type:** method
- **Tier:** 2, defines the evidence for the rate constants
- **Headline:** no
- **Evidence offered in the paper:** No fluence series shown; SM shows 50 uJ/cm2 (233 nm) and 21 uJ/cm2 (355 nm) only
- **Supplementary material:** fully needed; not in SM
- **Checklist items:** P-19, P-26, P-29

### E-02
- **Text (verbatim):** "we extract recombination coefficients of B = (1.3 ± 0.5) × 10−9 cm3 s−1 and C = (1.5 ± 0.5) × 10−27 cm6 s−1"
- **Location:** Conclusions, p. 9; Table II; p. 6
- **Type:** quantity
- **Tier:** 2, new rate constants within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Table II; p. 6 (range reproducing both films); SM III B, Figs. S2-S7
- **Depends on:** E-01
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-4, P-26, P-29, P-32, P-35, P-37

### E-03
- **Text (verbatim):** "second-order free carrier recombination with B = (1.3 ± 0.5) × 10−9 cm3 s−1 contributes comparably to third-order Auger recombination, and it dominates the decay kinetics once the carrier density falls below N∗ = B/C ≈ 9 × 1017 cm−3."
- **Location:** Sec. III E, p. 9
- **Type:** quantity
- **Tier:** 2, derived crossover density
- **Headline:** no
- **Evidence offered in the paper:** Table II arithmetic
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-15

### E-04
- **Text (verbatim):** "Our model retains both the second- and third-order terms and shows that, in the density range studied here, the dominant recombination order depends on the injected carrier density."
- **Location:** Sec. III E, p. 9
- **Type:** interpretation
- **Tier:** 2, resolves a literature disagreement
- **Headline:** yes
- **Evidence offered in the paper:** Table II; densities 8.6e17 and 3.3e18 cm-3
- **References cited for it:** [21], [24]
- **Depends on:** E-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-35

### E-05
- **Text (verbatim):** "Our value of B is lower than the reported value by Esser et al. of (6 ± 0.5) × 10−9 cm3 s−1 [21, 31, 32], whose fit was constrained to early delay times of less than ∼ 20 ps."
- **Location:** Sec. III E, p. 9
- **Type:** comparison
- **Tier:** 2, comparison with earlier measurement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [21], [31], [32]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-42

### E-06
- **Text (verbatim):** "Scholz et al. concluded that third-order recombination was the dominant mechanism, with a rate constant of (2.3 ± 0.6) × 10−29 cm6 s−1 at carrier densities of 1019 – 1020 cm−3, approximately 65 times lower than ours."
- **Location:** Sec. III E, p. 9
- **Type:** citation
- **Tier:** 1, report of a published value plus a ratio
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [24]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-42

### E-07
- **Text (verbatim):** "In our model, evolving the Smith parameter (CS ) to account for the effect of carrier localization captures the essential physics of cooling and avoids overestimation of decay rates."
- **Location:** Sec. III E, p. 8
- **Type:** interpretation
- **Tier:** 2, claims a bias in other analyses
- **Headline:** no
- **Evidence offered in the paper:** asserted; no constant-CS comparison
- **Depends on:** D-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-35

### E-08
- **Text (verbatim):** "This addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, claims resolution of a literature disagreement
- **Headline:** yes
- **Evidence offered in the paper:** Sec. III E, p. 9
- **References cited for it:** [21], [24]
- **Depends on:** E-02, E-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-42

## Group F: Headline framing, homogenization and generality

### F-01
- **Text (verbatim):** "we use hydrogenated amorphous silicon (a-Si:H) as a model system to develop a transferable model capable of separating electronic, thermal, and photonic contributions to the ultrafast optical response of amorphous semiconductor films."
- **Location:** Abstract; Conclusions, p. 9
- **Type:** method
- **Tier:** 2, new analysis framework within established physics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 5, 6; SM Figs. S2-S7
- **Depends on:** D-08, D-09
- **Supplementary material:** fully needed; available
- **Checklist items:** P-12, P-31, P-32, P-39

### F-02
- **Text (verbatim):** "our model accounts for progressive carrier localization in time and thermally driven changes to electronic structure near the absorption edge, allowing us to properly extract the temporal and depth-resolved evolution of charge carriers."
- **Location:** Abstract
- **Type:** model
- **Tier:** 2, depth-resolved carrier dynamics inferred from integrated optics
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5(c,d), 6(c)
- **Depends on:** F-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12, P-32

### F-03
- **Text (verbatim):** "determine that both higher-order recombination and carrier diffusion lead to homogenization of carrier density within 100 ps."
- **Location:** Abstract; Sec. III E, p. 9; Conclusions
- **Type:** model
- **Tier:** 2, headline physical conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6(c), Fig. 4(a)
- **Depends on:** E-02, C-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-12

### F-04
- **Text (verbatim):** "after a delay time of 100 ps, the carrier density near the surface has decayed by a factor of ∼ 4, even though the spatially integrated carrier density decays by a smaller factor of 2.4."
- **Location:** Sec. III E, p. 9; Fig. 6(c)
- **Type:** model
- **Tier:** 1, numbers read from model output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c)
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

### F-05
- **Text (verbatim):** "As a consequence, we observe that the local carrier density in this region instead exhibits a net rise after 100 ps."
- **Location:** Sec. III E, p. 9
- **Type:** model
- **Tier:** 1, local model detail
- **Headline:** no
- **Evidence offered in the paper:** asserted; no time trace at that depth
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-16

### F-06
- **Text (verbatim):** "Our results demonstrate that interpreting single-wavelength decay kinetics to infer carrier dynamics without explicit consideration of a temporally evolving effective carrier mobility and temperature-dependent changes near the absorption edge can lead to erroneous conclusions."
- **Location:** Sec. III E, p. 8
- **Type:** significance
- **Tier:** 2, methodological criticism of earlier analyses
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(a,b)
- **References cited for it:** [21], [24], [29]
- **Depends on:** D-03, D-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-11

### F-07
- **Text (verbatim):** "Hence, our approach is applicable to various thin films of different thickness and grown under different conditions."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 2, generality claim
- **Headline:** no
- **Evidence offered in the paper:** two films of one recipe
- **Depends on:** F-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-39, P-40, P-41

### F-08
- **Text (verbatim):** "Furthermore, this methodology can be extended to treat more complex photonic systems such as nanoresonators and multilayer heterostructures."
- **Location:** Conclusions, p. 9; Sec. I, p. 2
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [40]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-11
## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Understanding the microscopic optoelectronic properties…" | background, no claim |
| Abstract 2: "Time-resolved optical methods can provide…" | background, no claim |
| Abstract 3: "However, amorphous semiconductors in the thin film limit…" | B-04, C-08, A-05 |
| Abstract 4: "Here, we use hydrogenated amorphous silicon…" | F-01, F-07 |
| Abstract 5: "In addition to carrier recombination, our model accounts…" | F-02, D-03, D-04, D-06 |
| Abstract 6: "We use this approach to quantify the carrier dynamics in a 233 nm…" | F-03, F-04, E-02 |
| Abstract 7: "This addresses long-standing uncertainties…" | E-08, E-04 |
| Conclusions 1: "We have shown that broadband pump-probe spectroscopy techniques…" | F-01, D-08 |
| Conclusions 2: "We have demonstrated that, using an eTTM…" | F-01, D-09 |
| Conclusions 3: "At carrier densities of ∼ 10^18 cm−3, we extract recombination coefficients…" | E-02, D-06, D-03, D-04 |
| Conclusions 4: "Both higher-order recombination and carrier diffusion homogenize…" | F-03 |
| Conclusions 5: "Because these parameters depend on the deposition conditions…" | F-07 |
| Conclusions 6: "This allows us to quantify essential optoelectronic properties…" | F-01, F-07 |
| Conclusions 7: "Furthermore, this methodology can be extended…" | F-08 |

## Reading list for Phase 4

High priority from Phase 1, plus the main outside support for headline claims:

- [21] Esser et al., PRB 41, 2879 (1990): E-05, E-08, E-04.
- [32] Esser et al., JAP 73, 1235 (1993): E-05 (delay range of Esser's fits).
- [24] Scholz et al., ACS Appl. Electron. Mater. 1, 2396 (2019): E-06, E-08.
- [36] Park and Han, JAP 65, 4456 (1989): D-07, D-06.
- [41] Ferlauto et al., JAP 92, 2424 (2002): A-03, A-04.
- [60] Cocker et al., PRB 96, 205439 (2017): D-03, D-04.

## Note to the user (after Phase 2)

42 claims in six groups (A 5, B 4, C 8, D 9, E 8, F 8); 11 marked headline. Cards: the seven core cards plus optical spectroscopy, ultrafast spectroscopy, model fitting, reproducibility across samples and thin-film growth. Reading list: refs. [21], [32], [24], [36], [41], [60]. The Supplemental Material is available as an arXiv ancillary file and was read; the fluence series (12.5-50 uJ/cm2) that the text says constrains B and C is not shown in the paper or the SM.
