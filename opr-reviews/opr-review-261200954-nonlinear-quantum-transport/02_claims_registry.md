# Phase 2: Claims registry

Quotations are verbatim from arXiv:2612.00954v2. Sub- and superscripts are written inline: R2ω_xxx stands for R^{2ω}_{xxx}, σxx² for σ_xx^2.

## Group A: Samples and linear characterization

### A-01
- **Text (verbatim):** "an 11 nm-thick Ge quantum well sandwiched between a 34 nm-thick top Si0.2 Ge0.8 barrier and a 350 nm-thick bottom Si0.2 Ge0.8 buffer layer"
- **Location:** Sec. II.A, p. 2; S1.A
- **Type:** method
- **Tier:** 1, standard RPCVD heterostructure
- **Headline:** no
- **Evidence offered in the paper:** growth description S1.A; AFM Fig. S1; no TEM, XRD or SIMS shown
- **Supplementary material:** partly needed, available
- **Checklist items:** P-13

### A-02
- **Text (verbatim):** "The sheet hole density p = 1.54 × 10^11 cm−2 and mobility µ = 68.8 × 10^4 cm2/(V s) are extracted."
- **Location:** Sec. II.B, p. 2; Fig. 1(b); S2.B, Eqs. (S3)–(S4)
- **Type:** quantity
- **Tier:** 1, ordinary Hall/Drude extraction in a high-quality Ge 2DHG
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b); Hall slope within ±0.2 T; SdH density agrees (S2.B)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-26, P-27, P-31, P-36

### A-03
- **Text (verbatim):** "The large Dingle ratio (τt /τq = 48.1, where τt and τq are the transport and quantum lifetimes, respectively)"
- **Location:** Sec. II.B, p. 2; S2.D, Eq. (S5); Table I
- **Type:** quantity
- **Tier:** 1, standard extraction
- **Headline:** no
- **Evidence offered in the paper:** τt from µ and m*; τq "stated" from Eq. (S5); no Dingle plot shown
- **Depends on:** A-02
- **Supplementary material:** partly needed, available (fit not shown)
- **Checklist items:** P-3, P-17, P-30, P-32, P-33

### A-04
- **Text (verbatim):** "together with the mobility-density scaling (µ ∝ p^α with α = 1.52) reveals that small-angle scattering induced by remote charged impurities constitutes the dominant transport mechanism"
- **Location:** Sec. II.B, p. 2; S2.C–S2.D; Fig. S4; Sec. III.B p. 5 (d ≈ 35.2 nm)
- **Type:** interpretation
- **Tier:** 1, standard and widely used inference in Ge/SiGe and GaAs
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4 power-law fit; Dingle ratio; d = 35.2 nm from Eq. (S7)
- **References cited for it:** [54]–[57]
- **Depends on:** A-02, A-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-44, P-46

### A-05
- **Text (verbatim):** "This agreement shows that the ordinary Hall slope and the quantum oscillations originate from the same dominant hole population, which means single band occupancy in the quantum well."
- **Location:** S2.B, SM p. 5; Fig. S3
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Hall and SdH densities both 1.54×10¹¹ cm⁻²; single period in Fig. S3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-27, P-31

### A-06
- **Text (verbatim):** "All Hall bars adopt identical channel width and aspect ratio to rule out geometric artifacts when comparing transport signals between different crystallographic axes."
- **Location:** Sec. II.A, p. 2
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; L = 200 µm, W = 35 µm given once
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-47

## Group B: Second-order signals along [100] and their controls

### B-01
- **Text (verbatim):** "Here, we report both longitudinal and transverse second-order transport in a Ge/SiGe two-dimensional hole gas without an applied in-plane magnetic field. Under a perpendicular magnetic field (B), Landau-quantization-modulated second-order oscillations emerge."
- **Location:** Abstract; Sec. II.B; Fig. 1(c,d)
- **Type:** observation
- **Tier:** 2, new observation within established nonlinear-transport framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(c–f); Figs. S5, S6, S8, S9
- **Depends on:** B-03, B-05
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-24, P-28, P-29, P-41, P-53

### B-02
- **Text (verbatim):** "Under magnetic-field reversal, R2ω_xxx(B) is predominantly even, like ρxx, and R2ω_yxx(B) is predominantly odd, like the Hall response Rxy."
- **Location:** Sec. II.B, p. 2; Fig. 1(c,d); Abstract
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(c,d) (no even/odd decomposition of second-order data shown)
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-21, P-50, P-51

### B-03
- **Text (verbatim):** "Robust quadratic responses of both V2ω_xxx and V2ω_yxx versus Iω are observed across the full magnetic-field window investigated."
- **Location:** Sec. II.B, p. 3; Fig. 1(e,f); Fig. S5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(e,f), S5, S9
- **Supplementary material:** partly needed, available
- **Checklist items:** P-29

### B-04
- **Text (verbatim):** "For B = 0 T, V2ω_xxx still follows a quadratic scaling with Iω, though the magnitude is suppressed compared with the finite-field case. The measured transverse voltage V2ω_yxx remains close to zero over the accessible current range."
- **Location:** Sec. II.B, p. 3; Fig. 1(e,f) insets; Fig. S14
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** insets of Fig. 1(e,f); Fig. S14
- **Supplementary material:** partly needed, available
- **Checklist items:** P-6, P-19

### B-05
- **Text (verbatim):** "To test whether the observed second-order signals arise from nonlinear transport in the sample rather than from capacitive pickup or contact-induced nonlinearities such as rectification, we performed a series of control measurements such as quadratic current scaling, probe configuration reversal, Ohmic contact measurements, and the absence of frequency dependence"
- **Location:** Sec. II.B, p. 3; S3, S4.A, S4.B, S4.D; Figs. S5–S9
- **Type:** method
- **Tier:** 2, a control claim on which every later claim rests
- **Headline:** no
- **Evidence offered in the paper:** Figs. S5–S9
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-24, P-28, P-37, P-38, P-39, P-41, P-55

### B-06
- **Text (verbatim):** "which formally agrees with the symmetry of thermally induced Seebeck and Nernst effects, thermal contributions can be excluded from our observations."
- **Location:** S4.C, SM p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** magnitude estimate (P, ΔT, Sxx, Sxy); anti-correlation of 2ω signal with ρxx peaks (Fig. 1b–d)
- **References cited for it:** SM [1], [2], [3]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-17, P-41

### B-07
- **Text (verbatim):** "The nearly overlapping traces in Fig. S9 support a frequency-independent transport coefficient over the measured range."
- **Location:** S4.D, SM p. 7; Fig. S9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9 (3.77–777 Hz at two fields)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-29, P-38

### B-08
- **Text (verbatim):** "it resolves the fragile ν = 8/3 fractional state that leaves no discernible signature in either ρxx or Rxy."
- **Location:** Conclusion, p. 8; Sec. II.B p. 2; Fig. 1(c) arrows
- **Type:** observation
- **Tier:** 3, a fractional quantum Hall state identified at 1.7 K from a single feature in a derivative-like signal with no linear signature
- **Headline:** no
- **Evidence offered in the paper:** arrows in Fig. 1(c); reference [58] for gap physics
- **References cited for it:** [58]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12, P-15, P-34

## Group C: [110] orientation and anisotropy

### C-01
- **Text (verbatim):** "V2ω_xxx shows a magnetic-field driven parity crossover. At low magnetic fields, before quantum oscillations appear, the signal is dominated by an even component under magnetic-field reversal"
- **Location:** Sec. II.C, p. 3; Fig. 2(a); S10; Abstract ("an enhanced odd longitudinal component develops along the [110]-oriented channel")
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a); values in S10 (−0.3 to −0.4 µV at 0.5–0.8 T; +0.9 vs −1.0 µV at ∓1.8 T)
- **Supplementary material:** partly needed, available
- **Checklist items:** P-20, P-47, P-50

### C-02
- **Text (verbatim):** "In contrast, V2ω_yxx remains odd over the measured magnetic-field range, retaining the same parity characteristic as that in the [100] Hall bar device"
- **Location:** Sec. II.C, p. 4; Fig. 2(b)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "Linear SdH oscillations and quantized Hall plateaus, by comparison, do not exhibit any type of field-induced parity transition that is sensitive to the crystal orientation."
- **Location:** Sec. II.C, p. 4; Conclusion p. 8 ("Linear magnetotransport shows no comparable crystallographic fingerprint")
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no linear data of the [110] device shown)
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-18

### C-04
- **Text (verbatim):** "which demonstrates that the nonlinear response is governed not only by Landau quantization but also by the in-plane symmetry of the hole system."
- **Location:** Conclusion, p. 8; Sec. II.C p. 4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** comparison of one [100] and one [110] device (Figs. 1, 2)
- **Depends on:** C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-20, P-47, P-48, P-49

### C-05
- **Text (verbatim):** "The ratio of the root-mean-square longitudinal and transverse odd voltages extracted from Fig. 2 over field magnitudes of 1.2–3.5 T is approximately 0.35, corresponding to an electric-field ratio of approximately 0.06 after correcting for the probe separations."
- **Location:** Sec. III.D, p. 7; S10 Eq. (S48)
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** digitization of Fig. 2
- **Supplementary material:** partly needed, available
- **Checklist items:** P-3, P-13, P-17

### C-06
- **Text (verbatim):** "Rotation of the nonlinear conductivity tensor further explains the parity crossover observed for the [110] crystal direction."
- **Location:** Abstract; Sec. III.D; Conclusion; S10 Eqs. (S45)–(S49)
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (S45)–(S49); C-05 ratio
- **Depends on:** C-01, C-05, F-01
- **Supplementary material:** fully needed, available
- **Checklist items:** P-43, P-49

## Group D: Scaling analysis and mechanism

### D-01
- **Text (verbatim):** "Both E2ω_xxx and E2ω_yxx vary linearly with the square of Ex over the entire temperature range, with the slopes decaying upon increasing temperature (scattering) and eventually saturating."
- **Location:** Sec. III.B, p. 5; Fig. 3(a–d); Figs. S10–S12
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a–d), S10–S12
- **Supplementary material:** partly needed, available
- **Checklist items:** P-23, P-52

### D-02
- **Text (verbatim):** "Further analysis in Figs. 3(e–f) shows that E2ω_ixx/(Ex)² scales linearly with σxx²"
- **Location:** Sec. III.B, p. 5; Fig. 3(e,f)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(e,f)
- **Supplementary material:** not needed
- **Checklist items:** P-44

### D-03
- **Text (verbatim):** "which points to dominant axis in Eq. (2) and skew scattering as the primary origin."
- **Location:** Sec. III.B, p. 5; Conclusion ("the response scales with σxx², which identifies antisymmetric skew scattering")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(e,f) with Eq. (2)
- **References cited for it:** [62]–[64]
- **Depends on:** D-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-43, P-45, P-54

### D-04
- **Text (verbatim):** "As bixx and cixx in Eq. (2) are nearly zero, Figs. 3(g–h) essentially display the magnetic-field dependence of aixx"
- **Location:** Sec. III.B, p. 6
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted; fitted values of b and c not reported; Fig. 3(e,f)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-44, P-45, P-46

### D-05
- **Text (verbatim):** "Scaling analysis identifies long-range small-angle scattering from remote charged disorder as the dominant finite-field mechanism."
- **Location:** Abstract; Sec. III.B p. 5 ("Accordingly, the remote charged impurities constitute the scattering centers for the skew scattering.")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** D-03 combined with A-04
- **Depends on:** A-04, D-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-54

### D-06
- **Text (verbatim):** "if we plot the absolute value of slopes extracted from Figs. 3(e–f) as a function of B, the resulting curves are nearly straight lines"
- **Location:** Sec. III.B, p. 6; Fig. 3(g,h)
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(g,h), six fields
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-22

### D-07
- **Text (verbatim):** "The net strength of the effective spin-momentum asymmetry set by λkyσz therefore grows linearly with the Zeeman splitting energy, which explains the observed linear increase of the nonlinear response with B."
- **Location:** Sec. III.B, p. 6; Conclusion
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** qualitative argument; no calculation of a(B) shown
- **Depends on:** D-04, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-43

### D-08
- **Text (verbatim):** "It remains linearly proportional to (Ex)² and exhibits almost no temperature dependence."
- **Location:** Sec. III.B, p. 7; S9.A; Fig. S14
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S14 (1.7–15 K)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-52

### D-09
- **Text (verbatim):** "The temperature-stable longitudinal signal is therefore disorder-mediated."
- **Location:** S9.A, SM p. 13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** elimination of intrinsic and clean contributions (S9.C–D)
- **Depends on:** D-08
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-53

## Group E: Phase shift relative to SdH

### E-01
- **Text (verbatim):** "In the low-field range, the nonlinear oscillations exhibit an approximately π/2 phase shift relative to the linear Shubnikov-de Haas oscillations."
- **Location:** Abstract; Sec. III.C p. 7 ("|B| < 3 T"); Fig. 1(b–d) dashed lines
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(b–d) dashed lines and insets; no quantitative phase extraction
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-21, P-22, P-30

### E-02
- **Text (verbatim):** "Therefore, observing the π/2 phase shift confirms the presence of a symmetry-breaking spin texture."
- **Location:** Sec. III.C, p. 7 (also "The π/2 phase shift evidences the presence of spin texture.")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** qualitative argument; S6.F energy-derivative form
- **References cited for it:** [44] (in Sec. I)
- **Depends on:** E-01
- **Supplementary material:** partly needed, available
- **Checklist items:** P-8, P-53

### E-03
- **Text (verbatim):** "Because the second-order response is an energy-differential quantity, it probes the occupation and the energy gradient of the states at the Fermi level rather than the density of states alone"
- **Location:** Conclusion p. 8; S6.F Eq. (S24)
- **Type:** model
- **Tier:** 1, follows from the second-order kinetic expansion
- **Headline:** no
- **Evidence offered in the paper:** Eq. (S24)
- **Supplementary material:** fully needed, available

## Group F: Model

### F-01
- **Text (verbatim):** "A single-mirror model combining Rashba spin mixing and directional symmetry breaking accounts for the key observations."
- **Location:** Abstract; Eq. (3); Table I; Fig. 4; S6–S7; Conclusion ("reproduces the observed field parities")
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** symmetry analysis (S7); Fig. 4 simulation
- **References cited for it:** [18], [21], [25], [65]
- **Depends on:** F-02, F-03
- **Supplementary material:** fully needed, available
- **Checklist items:** P-2, P-43, P-45

### F-02
- **Text (verbatim):** "The twofold rotation C2z about the z axis, obtained by combining the vertical mirrors Mx and My, forbids all local second-order conductivity components χijk with i, j, k ∈ x, y even in a perpendicular magnetic field."
- **Location:** Sec. III.B, p. 6; S7.A, Eq. (S26)
- **Type:** model
- **Tier:** 1, standard symmetry argument
- **Headline:** no
- **Evidence offered in the paper:** derivation S7.A
- **Supplementary material:** partly needed, available

### F-03
- **Text (verbatim):** "The λkyσz term is an intrinsic in-plane directional asymmetry arising from strain gradients and static lateral potential gradients, which acts as a z-directed pseudospin field coupling the transverse momentum to the out-of-plane spin component."
- **Location:** Sec. III.B, p. 6; S8, Eqs. (S32)–(S33)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** theoretical estimate S8 (shear gradient 2.59×10⁻⁵ nm⁻¹ for 1 meV nm); no measurement of gradients
- **References cited for it:** [18], [65]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-8, P-45, P-49

### F-04
- **Text (verbatim):** "It is worth emphasizing that skew-scattering, λkyσz term and RSOI are all indispensable because each supplies a necessary element."
- **Location:** Sec. III.B, p. 6; Table S1
- **Type:** model
- **Tier:** 1, follows from the stated symmetry zeros
- **Headline:** no
- **Evidence offered in the paper:** Table S1; S7.A
- **Supplementary material:** fully needed, available

## Group G: Significance

### G-01
- **Text (verbatim):** "these results establish harmonic nonlinear transport as a symmetry-resolved probe of the device-scale electrostatic environment in hole systems, linking the spin texture and the directional symmetry breaking to the remote disorder that limits charge noise and coherence in hole-spin qubits."
- **Location:** Conclusion, p. 8
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** rests on C-04, D-05, E-02, F-01; no charge-noise or qubit measurement
- **Depends on:** C-04, D-05, E-02, F-01, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-11

### G-02
- **Text (verbatim):** "These results advance the understanding of nonlinear quantum transport in hole systems and provide a route toward second-order spintronic device design."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Nonlinear transport provides a means…" | background, no claim |
| Abstract 2: "Here, we report both longitudinal and transverse…" | B-01, B-03, B-05 |
| Abstract 3: "Under a perpendicular magnetic field (B), Landau-quantization-modulated…" | B-01 |
| Abstract 4: "For transport along the [100] crystallographic direction…" | B-02, C-01 |
| Abstract 5: "In the low-field range, the nonlinear oscillations exhibit…" | E-01 |
| Abstract 6: "Scaling analysis identifies long-range small-angle scattering…" | A-04, D-02, D-03, D-04, D-05 |
| Abstract 7: "A single-mirror model combining Rashba spin mixing…" | F-01, F-02, F-03, F-04 |
| Abstract 8: "Rotation of the nonlinear conductivity tensor…" | C-05, C-06 |
| Abstract 9: "These results advance the understanding…" | G-02 |
| Conclusion 1: "We have reported a joint study…" | A-06, B-01 |
| Conclusion 2: "Under a perpendicular magnetic field, both the longitudinal and the transverse…" | B-01, E-01 |
| Conclusion 3: "Because the second-order response is an energy-differential quantity…" | E-03, B-08 |
| Conclusion 4–6: "The magnetic-field parities of the two channels are orientation dependent…" | B-02, C-01, C-02 |
| Conclusion 7: "Linear magnetotransport shows no comparable crystallographic fingerprint…" | C-03, C-04 |
| Conclusion 8: "A scaling analysis of the second-order fields against the linear conductivity…" | D-01, D-02 |
| Conclusion 9: "At finite field, both channels acquire strong temperature dependence…" | D-01, D-03, D-05 |
| Conclusion 10: "A minimal single-mirror Hamiltonian…" | F-01, D-07 |
| Conclusion 11: "Rotation of the nonlinear tensor into the [110] basis…" | C-06 |
| Conclusion 12: "Taken together, these results establish harmonic nonlinear transport…" | G-01 |

## Reading list for Phase 4

High priority from Phase 1, plus the main outside support for headline claims:

- [46] Iwakiri et al. (alternative mechanism for B-01, B-02, E-01, E-02, D-03, D-09; benchmark for P-53)
- [62] Du et al. 2019 (basis of Eq. (2); D-03, D-05)
- [54] Das Sarma & Hwang 2013 (A-04, D-05)
- [44] Nakazawa et al. 2026 (E-02, F-01)
- [58] Huang et al. 2019 (B-08)
- [65] Miserev & Sushkov 2017 (F-03)
- SM [1] Leturcq et al. 2001 (B-06)
- [34] Kang et al. 2019 (benchmark for P-54, P-55; scaling practice behind D-03)
