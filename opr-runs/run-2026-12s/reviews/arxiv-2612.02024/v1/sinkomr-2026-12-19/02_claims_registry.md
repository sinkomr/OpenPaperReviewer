# Phase 2: Claims registry

Page numbers refer to the arXiv PDF; "SM" is the Supplemental Material PDF. Headline claims are those the title and abstract depend on. Types and tiers follow the rubric.

## Group A: Samples, optical constants and steady-state optics

### A-01
- **Text (verbatim):** "Our samples include 233 nm and 355 nm a-Si:H films on fused silica substrates, which exhibit distinct standing wave patterns."
- **Location:** Methods A, p.2
- **Type:** method
- **Tier:** 1, routine sample statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (233 nm steady-state spectra); SM Figs. S5–S7 (355 nm transient spectra, features at different wavelengths); 355 nm steady-state spectra not shown
- **Supplementary material:** partly needed; available
- **Checklist items:** P-16, P-20

### A-02
- **Text (verbatim):** "In agreement with commonly reported values, a-Si:H exhibits a bandgap of Eg = 1.72 eV and an Urbach tail of Eu = 0.05 eV"
- **Location:** Sec. III A, p.4; Table I
- **Type:** quantity
- **Tier:** 1, standard values for device-grade a-Si:H
- **Headline:** no
- **Evidence offered in the paper:** Table I, Fig. 2a,b, SM Fig. S1 (ellipsometry fit)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-31

### A-03
- **Text (verbatim):** "The validity of our εr determination (Fig. 2(b)) was confirmed by comparing the steady-state R and T measurements to TMM calculations (Fig. 2(a))."
- **Location:** Sec. III A, p.4; Fig. 2
- **Type:** method
- **Tier:** 1, standard optical modelling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (R, T data with TMM lines)
- **Checklist items:** P-3, P-18, P-31

### A-04
- **Text (verbatim):** "We find that the mobility edge is located 0.04 eV above Eg (Fig. 1(b))."
- **Location:** Sec. III A, p.4; Fig. 1b; Table I (E_t)
- **Type:** interpretation
- **Tier:** 2, new identification within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Table I (E_t = 1.7624 eV, E_g = 1.7185 eV)
- **References cited for it:** [41]
- **Depends on:** A-02
- **Checklist items:** P-31

### A-05
- **Text (verbatim):** "However, the absorptance of the sample, defined as A = 1 − R − T , is negligible for wavelengths longer than 620 nm."
- **Location:** Sec. III A, p.4; Fig. 2a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a (A trace)
- **Checklist items:** P-18

### A-06
- **Text (verbatim):** "photoexcitation will generate a highly non-uniform charge distribution along the depth of the film"
- **Location:** Sec. III A, p.4; Fig. 2c,d
- **Type:** model
- **Tier:** 1, standard thin-film optics (TMM)
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c,d, Eq. (2)
- **References cited for it:** [26]
- **Depends on:** A-03
- **Checklist items:** P-17, P-18

## Group B: Transient measurements

### B-01
- **Text (verbatim):** "The ∆Abs signal is positive over the measured temporal window, indicating increased absorption in the excited state relative to the ground state."
- **Location:** Sec. III B, p.5; Fig. 3c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; Eq. (3), App. A
- **Checklist items:** P-9, P-18

### B-02
- **Text (verbatim):** "The ∆R/R spectra exhibit dispersive-type lineshapes while the ∆T /T spectra exhibit negative signals, indicating that the samples become more opaque after photoexcitation."
- **Location:** Sec. III B, p.5; Fig. 3a,b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b; SM Figs. S2, S5
- **Checklist items:** P-18

### B-03
- **Text (verbatim):** "The ∆Abs spectrum is modulated at the spectral positions of the steady-state Fabry–Pérot fringes, which supports the assignment that these peaks originate in part from photonic effects."
- **Location:** Sec. III B, p.5; Figs. 3c, 5e
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, Fig. 5e, Fig. 2a
- **Depends on:** B-01, A-05
- **Checklist items:** P-8

### B-04
- **Text (verbatim):** "The positions of these features are relatively constant over the first 10 ps but then systematically blueshift on longer timescales."
- **Location:** Sec. III B, p.5; Fig. 3a,b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Checklist items:** P-18

## Group C: Model construction and inputs

### C-01
- **Text (verbatim):** "In Eq. (4), we use previously reported parameters [19, 23, 44–58] except for the recombination coefficients B and C."
- **Location:** Sec. III C, p.6; SM Secs. II–III
- **Type:** method
- **Tier:** 1, a statement about how inputs were obtained
- **Headline:** no
- **Evidence offered in the paper:** SM Secs. II.A–C, III.A (sources for each parameter)
- **References cited for it:** [19, 23, 44–58]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-22, P-26

### C-02
- **Text (verbatim):** "we determine B and C using a set of transient optical measurements over which the fluence is varied from 12.5 to 50 µJ · cm−2."
- **Location:** Sec. III C, p.6; Methods D, p.4
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; data shown only for 233 nm at 50 μJ cm⁻² and 355 nm at 21 μJ cm⁻² (SM Figs. S2–S7)
- **Supplementary material:** partly needed; the fluence series was not supplied
- **Checklist items:** P-1, P-10, P-22, P-24

### C-03
- **Text (verbatim):** "carrier diffusion lengths are significantly smaller than the spot size of the probe [34, 35, 39]"
- **Location:** Sec. III C, p.6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** pump and probe spot sizes (Methods D, p.4); Fig. 6b (L_D)
- **References cited for it:** [34, 35, 39]
- **Checklist items:** P-17

### C-04
- **Text (verbatim):** "The first-order recombination coefficient, while negligible at the injected carrier densities presented here, was set to 1 × 105 s−1 , corresponding to a trapped carrier lifetime of 10 µs."
- **Location:** Sec. III C, p.6; Table II
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no source or fit for A
- **Checklist items:** P-4, P-6, P-24

### C-05
- **Text (verbatim):** "The hot carrier thermalization was captured through the electron-optical phonon coupling term Gep (Te − Tp ), with the hot electron lifetime τep = Ce /Gep ≈ 0.3 ps [2] correlated to the electron-phonon coupling factor of 1.44 · 1017 W m−3 K−1 [3]."
- **Location:** SM II.A, SM p.2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SM refs [2] (White et al. 1998) and [3] (Liu et al. 2025)
- **References cited for it:** SM [2], SM [3] (paper [23], [47])
- **Supplementary material:** needed; available
- **Checklist items:** P-4, P-15, P-26

### C-06
- **Text (verbatim):** "The anharmonic optical to acoustic phonon decay was captured using the optical-acoustic phonon coupling term Gpl (Tp −Tl ), with an effective optical phonon lifetime of τpl = Cp /Gpl ≈ 10 ps [4, 5]."
- **Location:** SM II.B, SM p.2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SM refs [4] (Atta-Fynn et al.), [5] (Prokofiev et al.)
- **References cited for it:** SM [4, 5] (paper [19], [46])
- **Supplementary material:** needed; available
- **Checklist items:** P-4, P-26

### C-07
- **Text (verbatim):** "The value of the extended state mobility has been reported as µe > 5 cm2 V−1 s−1 , while the reported drift mobility of localized charge carriers is µd ∼ 0.1–1 cm2 V−1 s−1 [11, 12, 59]."
- **Location:** Sec. III C, p.6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** refs [11, 12, 59]
- **References cited for it:** [11, 12, 59]
- **Checklist items:** P-26

### C-08
- **Text (verbatim):** "The dynamics of charge-carrier cooling, as shown in Fig. 4(b), are directly linked to the decrease in carrier mobility (Fig. 1(b))… Hence, we observe a time-dependent diffusion coefficient (D), directly linked to the carrier mobility."
- **Location:** Sec. III C, p.6; Fig. 6b; SM II.C
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 6b; SM II.C mobility law μ_e = μ_d + a(T_e − T_l); no measurement of D
- **Depends on:** C-05
- **Supplementary material:** needed; available
- **Checklist items:** P-4, P-8, P-26, P-30

### C-09
- **Text (verbatim):** "We find that after a delay time of approximately 5 ps the data can be fit with a constant Smith parameter (CS ∼ −0.4), consistent with carrier relaxation into the tail states (Fig. 1(b))."
- **Location:** Sec. III D, p.7; SM III.A
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; SM III.A (prescription C_S = −0.4(1 − ΔT_p,norm)); no fit of C_S shown
- **References cited for it:** [60]
- **Supplementary material:** needed; available
- **Checklist items:** P-21, P-22, P-28

## Group D: Recombination results

### D-01
- **Text (verbatim):** "At carrier densities of ∼ 1018 cm−3 , we extract recombination coefficients of B = (1.3 ± 0.5) × 10−9 cm3 s−1 and C = (1.5 ± 0.5) × 10−27 cm6 s−1"
- **Location:** Conclusions, p.9; Table II
- **Type:** quantity
- **Tier:** 2, new values within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Table II; Figs. 5, S2–S7 (model–data comparison); fluence series not shown
- **Depends on:** C-02, C-04, C-01, A-06
- **Supplementary material:** partly needed; the fits for B and C are not supplied
- **Checklist items:** P-3, P-4, P-6, P-10, P-21, P-24, P-25

### D-02
- **Text (verbatim):** "the effective charge carrier lifetime (τc−1 = A + BN + CN 2 ) is approximately 10 ps near the surface for a fluence of 50 µJ · cm−2 in a 233 nm film (Fig. 4(a))"
- **Location:** Sec. III C, p.6
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table II, Fig. 4a
- **Depends on:** D-01
- **Checklist items:** P-17

### D-03
- **Text (verbatim):** "second-order free carrier recombination with B = (1.3 ± 0.5) × 10−9 cm3 s−1 contributes comparably to third-order Auger recombination, and it dominates the decay kinetics once the carrier density falls below N ∗ = B/C ≈ 9 × 1017 cm−3 ."
- **Location:** Sec. III E, p.9
- **Type:** model
- **Tier:** 1, arithmetic consequence of B and C
- **Headline:** no
- **Evidence offered in the paper:** Table II
- **Depends on:** D-01
- **Checklist items:** P-17

### D-04
- **Text (verbatim):** "shows that, in the density range studied here, the dominant recombination order depends on the injected carrier density."
- **Location:** Sec. III E, p.9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Table II and N* = B/C; no comparison of fits with a single order
- **Depends on:** D-01, D-03
- **Checklist items:** P-6, P-8, P-24

### D-05
- **Text (verbatim):** "Our value of B is lower than the reported value by Esser et al. of (6 ± 0.5) × 10−9 cm3 s−1 [21, 31, 32], whose fit was constrained to early delay times of less than ∼ 20 ps."
- **Location:** Sec. III E, p.9
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; refs [21, 31, 32]
- **References cited for it:** [21, 31, 32]
- **Depends on:** D-01
- **Checklist items:** P-15

### D-06
- **Text (verbatim):** "Scholz et al. concluded that third-order recombination was the dominant mechanism, with a rate constant of (2.3 ± 0.6) × 10−29 cm6 s−1 at carrier densities of 1019 –1020 cm−3 , approximately 65 times lower than ours."
- **Location:** Sec. III E, p.9
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; ref. [24]
- **References cited for it:** [24]
- **Depends on:** D-01
- **Checklist items:** P-15

### D-07
- **Text (verbatim):** "This addresses long-standing uncertainties concerning the dominant order and rate of recombination in a-Si:H films."
- **Location:** Abstract, last sentence
- **Type:** significance
- **Tier:** 3, would resolve a discrepancy that has stood for decades
- **Headline:** yes
- **Evidence offered in the paper:** Table II; Sec. III E discussion of refs [21, 24]
- **References cited for it:** [21, 24, 29]
- **Depends on:** D-01, D-04, D-05, D-06
- **Checklist items:** P-12, P-13, P-14, P-15, P-24

### D-08
- **Text (verbatim):** "Our results demonstrate that interpreting single-wavelength decay kinetics to infer carrier dynamics without explicit consideration of a temporally evolving effective carrier mobility and temperature-dependent changes near the absorption edge can lead to erroneous conclusions."
- **Location:** Sec. III E, p.8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no. The Phase 0 map listed it among candidate headline claims, but neither the abstract nor the conclusions rest on it; it is judged as a substantial conclusion of Sec. III E.
- **Evidence offered in the paper:** asserted; no single-wavelength analysis of these data is shown
- **References cited for it:** [21, 24, 29]
- **Depends on:** C-09, E-02
- **Checklist items:** P-6, P-8, P-13

## Group E: Spectral model, thermal terms and separation of contributions

### E-01
- **Text (verbatim):** "we are able to separate the electronic, thermal, and photonic contributions to the transient optical response."
- **Location:** Conclusions, p.9; abstract; Sec. III D, Fig. 5a,b
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a,b (spectral contributions), Fig. 5e,f, SM Figs. S2–S7
- **Depends on:** C-09, E-02, E-03, E-04, A-06
- **Checklist items:** P-6, P-8, P-11, P-13, P-21, P-28

### E-02
- **Text (verbatim):** "our functional form for ∆εr reproduces the experimentally measured ∆R/R, ∆T /T , and ∆Abs as the dominant terms evolve from early (Fig. 5(e)) to late times (Fig. 5(f)) without additional adjustment."
- **Location:** Sec. III E, p.8; Fig. 5e,f; SM Figs. S3, S6
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5e,f; SM Figs. S2–S7
- **Depends on:** C-09, E-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17, P-21, P-22, P-23

### E-03
- **Text (verbatim):** "We verified that this approximation had minimal effect on the accuracy of our model."
- **Location:** Sec. III D, p.8 (band-filling term at constant E_F and temperature)
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** partly needed; SM III.A gives parameters but no test
- **Checklist items:** P-11

### E-04
- **Text (verbatim):** "We determine the bandgap temperature coefficient dEg /dT = −(8 ± 1) × 10−4 eV K−1 by adjusting the magnitude of ∆EBG … at late times for several values of Tp . Our result is consistent with previous findings on the temperature dependence of the optical absorption edge of a-Si [36]."
- **Location:** Sec. III D, p.8; Conclusions p.9
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b,f, SM Figs. S3, S4, S6, S7; ref. [36]
- **References cited for it:** [36]
- **Depends on:** C-01, E-02
- **Checklist items:** P-3, P-4, P-27, P-29

### E-05
- **Text (verbatim):** "the thermal contributions that shift the band edge are concentrated close to the surface (Fig. 5(d)) where absorption is highest."
- **Location:** Sec. III E, p.8; Fig. 5d
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d, Fig. 4d
- **Depends on:** A-06
- **Checklist items:** P-17

### E-06
- **Text (verbatim):** "lattice heating effects dominate on timescales longer than 100 ps (Fig. 4(d))."
- **Location:** Sec. III C, p.6; Figs. 4d, 6a
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4d, 5b, 6a
- **Checklist items:** P-17, P-18

## Group F: Carrier profiles, diffusion and transport

### F-01
- **Text (verbatim):** "both higher-order recombination … lead to homogenization of carrier density within 100 ps"
- **Location:** Abstract; Conclusions p.9. Judged here for the recombination part ("higher-order recombination … homogenization of carrier density within 100 ps"); the diffusion part is F-02.
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6c; text p.9
- **Depends on:** D-01
- **Checklist items:** P-6, P-8

### F-02
- **Text (verbatim):** "carrier diffusion lead to homogenization of carrier density within 100 ps"
- **Location:** Abstract; Conclusions p.9. Judged here for the diffusion part.
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b,c; D(t) from Einstein relation and μ(T_e) (SM II.C, IV); no test with D = 0
- **Depends on:** C-08, C-07, D-01
- **Checklist items:** P-6, P-8, P-30

### F-03
- **Text (verbatim):** "Importantly, the electronic temperature remains elevated over a timescale of 100 ps due to the relatively slow rate of decay of the optical phonon population [63]."
- **Location:** Sec. III E, p.9; Fig. 6a
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a; ref. [63]
- **References cited for it:** [63]
- **Depends on:** C-05, C-06
- **Checklist items:** P-26

### F-04
- **Text (verbatim):** "the calculated carrier-density-dependent diffusion length LD = √Dτc [33, 35] exhibits a rapid initial decay due to carrier cooling over the first picosecond, then increases in time as the carrier density and the effective recombination rate decrease (Fig. 6(b))."
- **Location:** Sec. III E, p.9; Fig. 6b
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b, Table II
- **Depends on:** C-08, D-01
- **Checklist items:** P-17

### F-05
- **Text (verbatim):** "after a delay time of 100 ps, the carrier density near the surface has decayed by a factor of ∼ 4, even though the spatially integrated carrier density decays by a smaller factor of 2.4."
- **Location:** Sec. III E, p.9; Fig. 6c
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c
- **Depends on:** D-01, A-06
- **Checklist items:** P-17, P-18

### F-06
- **Text (verbatim):** "At a depth of 200 nm, the initial carrier density is more than an order of magnitude lower than near the surface, resulting in a much longer effective τc . As a consequence, we observe that the local carrier density in this region instead exhibits a net rise after 100 ps."
- **Location:** Sec. III E, p.9; Fig. 6c
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6c
- **Depends on:** F-02
- **Checklist items:** P-17, P-18

### F-07
- **Text (verbatim):** "our model accounts for progressive carrier localization in time and thermally driven changes to electronic structure near the absorption edge, allowing us to properly extract the temporal and depth-resolved evolution of charge carriers."
- **Location:** Abstract; Sec. III E
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4a, 5, 6c; no independent depth-sensitive measurement
- **Depends on:** C-09, E-01, E-02, D-01, F-02
- **Checklist items:** P-6, P-8, P-13, P-14

## Group G: Generality and significance

### G-01
- **Text (verbatim):** "amorphous semiconductors in the thin film limit pose several challenges that preclude a straightforward interpretation of transient data since they exhibit enhanced thermal effects due to non-radiative decay of charge carriers and electromagnetic interference effects that modulate the initial carrier distribution."
- **Location:** Abstract
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c,d, Fig. 4; refs [23–25]
- **References cited for it:** [23–25]
- **Checklist items:** P-13

### G-02
- **Text (verbatim):** "develop a transferable model capable of separating electronic, thermal, and photonic contributions to the ultrafast optical response of amorphous semiconductor films."
- **Location:** Abstract; Introduction p.2 ("applicable to various thin films of different thickness and grown under different conditions")
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** two films of one stated recipe (233, 355 nm); SM Figs. S5–S7
- **Depends on:** E-01, D-01
- **Checklist items:** P-13, P-14, P-16, P-20

### G-03
- **Text (verbatim):** "However, these aspects have not been integrated into a unified model or validated on a set of device-relevant thin-film structures."
- **Location:** Introduction, p.2
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** literature statement; refs [34–39]
- **References cited for it:** [24, 25, 34–39]
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "Furthermore, this methodology can be extended to treat more complex photonic systems such as nanoresonators and multilayer heterostructures."
- **Location:** Conclusions, p.9; Introduction p.2
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; ref. [40]
- **References cited for it:** [40]
- **Checklist items:** P-13, P-14

### G-05
- **Text (verbatim):** "This allows us to quantify essential optoelectronic properties of amorphous semiconductors relevant to thin-film PV and PEC devices."
- **Location:** Conclusions, p.9
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Table II, Fig. 6b
- **Depends on:** D-01, F-04
- **Checklist items:** P-14

### G-06
- **Text (verbatim):** "Time-resolved optical methods can provide high-throughput, contactless probing of charge carrier relaxation and transport by detecting transient changes in a material’s optical constants."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** background; ref. [18]
- **References cited for it:** [18]
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Understanding the microscopic optoelectronic properties…" | background; no claim (motivation) |
| Abstract 2: "Time-resolved optical methods can provide…" | G-06 |
| Abstract 3: "However, amorphous semiconductors in the thin film limit…" | G-01, A-06 |
| Abstract 4: "Here, we use hydrogenated amorphous silicon (a-Si:H) as a model system…" | G-02, E-01 |
| Abstract 5: "In addition to carrier recombination, our model accounts for…" | F-07, C-09, E-04 |
| Abstract 6: "We use this approach to quantify the carrier dynamics in a 233 nm thin film…" | F-01, F-02, D-01, A-01 |
| Abstract 7: "This addresses long-standing uncertainties…" | D-07, D-04, D-05, D-06 |
| Conclusions 1: "We have shown that broadband pump-probe spectroscopy techniques can be a powerful way…" | B-01, B-02, B-03, E-02 |
| Conclusions 2: "We have demonstrated that, using an eTTM and a set of spectral functions…" | E-01 |
| Conclusions 3: "At carrier densities of ∼ 10¹⁸ cm⁻³, we extract recombination coefficients…" | D-01, E-04, C-09 |
| Conclusions 4: "Both higher-order recombination and carrier diffusion homogenize…" | F-01, F-02 |
| Conclusions 5: "Because these parameters depend on the deposition conditions…" | G-02, G-05 |
| Conclusions 6: "This allows us to quantify essential optoelectronic properties…" | G-05 |
| Conclusions 7: "Furthermore, this methodology can be extended…" | G-04 |

## Reading list for Phase 4

High priority in Phase 1, or the main outside support for a headline or tier-3 claim: [21] Esser et al. 1990 (D-05, D-07); [24] Scholz et al. 2019 (D-06, D-07); [47] Liu et al. 2025 (C-05); [19] Atta-Fynn et al. 2017 (C-06); [63] Lin et al. 2024 (F-03); [36] Park & Han 1989 (E-04). Added because a verdict rests on them or they bear on a headline claim: [60] Cocker et al. 2017 (C-09), [59] Silver et al. 1987 and [11] Le Comber & Spear 1970 (C-07, F-02), [23] White et al. 1998 (C-05), [25] Tanguy et al. 1988 (G-03). Sources not opened beyond the record are listed in the synthesis limits.
