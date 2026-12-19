# Phase 2: Claims registry

Quotations follow the arXiv v1 text; subscripts are written inline as the PDF text renders them (e.g. "Ic", "τ30", "R□"). Page numbers are those printed on the paper.

## Group A: Device and electrical characterization

### A-01
- **Text (verbatim):** "Atomic force microscopy (AFM) gives a flake thickness of 36 nm (Supporting Information, section S2)."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, routine AFM thickness
- **Headline:** no
- **Evidence offered in the paper:** SI S2 (not supplied)
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-46

### A-02
- **Text (verbatim):** "Our photodetector (Device 1) is a straight microbridge with width w ≈ 0.9–1.0 µm and length l = 8 µm, set by the gap between the coplanar-waveguide (CPW) electrodes."
- **Location:** p. 3; Fig. 1b, 1c inset
- **Type:** method
- **Tier:** 1, device geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b micrograph, Fig. 1c inset
- **Supplementary material:** partly needed (S1), not available
- **Checklist items:** P-47, P-33

### A-03
- **Text (verbatim):** "A logistic fit to R(T ) (Figure 1e) gives Tc = 13.1 ± 0.1 K and a normal-state resistance RN ≈ 3.9 kΩ."
- **Location:** p. 4; Fig. 1e
- **Type:** quantity
- **Tier:** 1, Tc of a known superconductor
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e
- **Supplementary material:** not needed
- **Checklist items:** P-51, P-34

### A-04
- **Text (verbatim):** "Subtracting the contact resistance Rc ≈ 0.4 kΩ, taken as the residual resistance below Tc in Figure 1e, leaves a microbridge resistance of ≈3.5 kΩ."
- **Location:** p. 4; Fig. 1e
- **Type:** method
- **Tier:** 1, standard two-probe correction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e; four-probe data on a separate flake (SI S3, not supplied)
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-32, P-48, P-50

### A-05
- **Text (verbatim):** "For an aspect ratio l/w ≈ 8.4, this corresponds to a sheet resistance R□ ≈ 417 Ω/□ and a resistivity ρ ≈ 1500 µΩ cm for a 36 nm thickness."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 1, arithmetic from stated values
- **Headline:** no
- **Evidence offered in the paper:** values of A-02, A-04, A-01
- **Depends on:** A-01, A-02, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-33

### A-06
- **Text (verbatim):** "Dual-sweep I–V measurements at 3.7 K give a critical current Ic = 24.8 µA and a retrapping current, the current below which the device returns to the superconducting state, of Ir = 21.8 µA (0.88 Ic ); at 10.1 K, the two are nearly equal, indicating weak hysteresis (43)."
- **Location:** p. 4; Fig. 1d
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **References cited for it:** [43]
- **Supplementary material:** not needed
- **Checklist items:** P-52, P-3

### A-07
- **Text (verbatim):** "This gives Ic (0) = 27.2 ± 0.3 µA, Tc = 13.3 ± 0.2 K, and p = 0.97 ± 0.07 (dashed line in Figure 1f), consistent with the Tc obtained from R(T )."
- **Location:** p. 4; Fig. 1f
- **Type:** quantity
- **Tier:** 1, empirical fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1f
- **Supplementary material:** not needed
- **Checklist items:** P-35, P-36, P-51

### A-08
- **Text (verbatim):** "Applying the BCS ratio to the measured Tc = 13.1 K gives ∆0 = 1.764 kB Tc = 1.99 meV, comparable to the smaller optical gap."
- **Location:** p. 4
- **Type:** model
- **Tier:** 1, textbook estimate
- **Headline:** no
- **Evidence offered in the paper:** arithmetic; refs [25], [30]
- **References cited for it:** [25], [30]
- **Supplementary material:** not needed
- **Checklist items:** P-4

## Group B: Photoresponse and reset time

### B-01
- **Text (verbatim):** "When biased near its critical current, the microbridge transiently switches to a resistive state upon absorbing photons, producing a voltage pulse."
- **Location:** p. 3; also p. 4–5 ("Once the channel switches, its resistance quickly grows far above 50 Ω")
- **Type:** interpretation
- **Tier:** 2, mechanism of the photoresponse
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d (hysteretic I–V), Fig. 2, Fig. 4d
- **Supplementary material:** partly needed (S1 amplifier chain), not available
- **Checklist items:** P-22, P-41, P-8

### B-02
- **Text (verbatim):** "Because fluctuations at the same frequency appear in the baseline before the pulse and do not change with bias current, temperature, or optical power, we attribute the oscillation to residual ringing in the readout chain."
- **Location:** p. 5; Fig. 2a,b
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b baseline
- **Supplementary material:** not needed
- **Checklist items:** P-40, P-14

### B-03
- **Text (verbatim):** "Averaged over many pulses, τ30 = 206 ± 12 ps at 3.7 K and τ30 = 268 ± 13 ps at 10.1 K (Figure 2c)."
- **Location:** p. 5; Fig. 2c; abstract
- **Type:** quantity
- **Tier:** 2, a measured value that carries the title
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2b (single shots), Fig. 2c (averages, SEM)
- **References cited for it:** [14] (definition)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-15, P-16, P-25, P-3

### B-04
- **Text (verbatim):** "Under pulsed 531 nm illumination, the device resets on its own, without a shunt resistor or an added series inductor, with a reset time of 206 ps at 3.7 K (Figure 2)"
- **Location:** p. 3; title ("Sub-nanosecond reset time"); p. 10 summary
- **Type:** interpretation
- **Tier:** 2, treats the output-pulse decay as the device's reset
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; L/R estimate p. 5
- **References cited for it:** [14], [45], [46], [47]
- **Depends on:** B-03
- **Supplementary material:** partly needed (S1 readout bandwidth), not available
- **Checklist items:** P-25, P-39, P-54, P-11

### B-05
- **Text (verbatim):** "The low square count of the Fe(Te,Se) microbridge, combined with an impedance-matched coplanar-waveguide readout geometry, permits a fast reset."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted; B-06 estimate
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

### B-06
- **Text (verbatim):** "The kinetic inductance of the microbridge itself, estimated from R□ ≈ 417 Ω/□ and ∆0 = 1.99 meV, is only Lk ≈ 0.37 nH over the 8.4 squares of the channel (40, 48), which corresponds to τ30 ≈ 1 ps with the contacts in the loop and ≈9 ps for ideal contacts (Rc → 0)."
- **Location:** p. 5
- **Type:** model
- **Tier:** 1, standard formula
- **Headline:** no
- **Evidence offered in the paper:** formula, refs [40], [48], [47]
- **References cited for it:** [40], [48], [47]
- **Depends on:** A-05, A-08
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-07
- **Text (verbatim):** "The reset time is constant within uncertainty from 3.7 to 8 K and increases above 8 K (Figure 2c)."
- **Location:** p. 5; Fig. 2c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-08
- **Text (verbatim):** "However, because the kinetic inductance of the microbridge contributes only ≈1–9 ps to τ30 , the rise above 8 K must largely reflect other temperature-dependent effects."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** B-06 estimate
- **Depends on:** B-06, B-07
- **Supplementary material:** not needed

### B-09
- **Text (verbatim):** "Here, we demonstrate fast photodetection above liquid-helium temperature in an exfoliated, hexagonal boron nitride (hBN)-encapsulated microbridge of the iron-based superconductor Fe(Te,Se)."
- **Location:** Abstract; p. 3 ("it operates up to at least 10.1 K"); p. 10
- **Type:** observation
- **Tier:** 2, first demonstration in this material
- **Headline:** yes
- **Evidence offered in the paper:** Figs 2, 3, 4 at 10.1 K
- **Depends on:** B-03, C-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-49

## Group C: Timing jitter and its model

### C-01
- **Text (verbatim):** "The jitter values measured from 3.7 to 7.0 K collapse onto a common curve, falling from ≈230 ps at 0.6 Ic to a minimum of ≈115 ps at 0.95 Ic ."
- **Location:** p. 6; Fig. 3c; abstract ("The minimum timing jitter, 115 ps at 3.7 K")
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** partly needed (S1 instrument jitter), not available
- **Checklist items:** P-15, P-16, P-17, P-28, P-55

### C-02
- **Text (verbatim):** "The 8.0 and 9.0 K sets lie systematically above this curve, and the 10.1 K set lies well above it, remaining between 370 and 470 ps over the whole accessible bias range."
- **Location:** p. 6; Fig. 3c; abstract ("rises to 370 ps at 10.1 K")
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### C-03
- **Text (verbatim):** "The combined laser and instrument contribution, ≈54 ps full width at half maximum (FWHM), would lower the minimum measured jitter by only ≈12% if removed in quadrature, so we report the measured values without deconvolution (Supporting Information, section S1)."
- **Location:** p. 6
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI S1 (not supplied) for 54 ps; arithmetic
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-28, P-38

### C-04
- **Text (verbatim):** "As the temperature increases, the peak broadens, with its centroid shifting to a longer delay by ≈250 ps over the range 3.7–10.1 K."
- **Location:** p. 6; Fig. 3a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "The weak asymmetry and tail of the distributions are characteristic of contribution (ii)."
- **Location:** p. 6; Fig. 3a
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a; refs [52], [53]
- **References cited for it:** [52], [53]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### C-06
- **Text (verbatim):** "Combining this factor with the leading critical scaling λ ∝ (1 − T /Tc ) gives a simplified expression for the timing jitter (Supporting Information, section S5),"
- **Location:** p. 7; eq 3
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI S5 (not supplied)
- **References cited for it:** [58]
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-35, P-37

### C-07
- **Text (verbatim):** "Fitting the measured jitter with Tc = 13.1 K gives J0 ≈ 72 ps and r ≈ 3.5."
- **Location:** p. 7; Fig. 3c
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c dashed curves
- **Depends on:** C-06
- **Supplementary material:** partly needed (S5), not available
- **Checklist items:** P-36, P-37, P-17

### C-08
- **Text (verbatim):** "The minimum timing jitter, 115 ps at 3.7 K, rises to 370 ps at 10.1 K, qualitatively consistent with a photo-induced electrothermal-instability model."
- **Location:** Abstract; p. 3 ("qualitatively captures the bias and temperature dependences of the jitter"); p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b,c; eqs 1–3
- **References cited for it:** [58], [53]
- **Depends on:** C-01, C-02, C-06, C-07
- **Supplementary material:** partly needed (S5), not available
- **Checklist items:** P-8, P-35, P-36, P-55

### C-09
- **Text (verbatim):** "shows no recorded dark counts between 0.6 Ic and 0.95 Ic (Supporting Information, section S4)"
- **Location:** p. 6; also p. 9
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI S4 (not supplied)
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-27

### C-10
- **Text (verbatim):** "We interpret the observed timing jitter within a photo-induced electrothermal-instability model, which is fundamentally distinct from the stochastic, vortex-crossing detection mechanism commonly used to describe conventional SNSPDs (55–57)."
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; C-09
- **References cited for it:** [55], [56], [57]
- **Depends on:** C-09
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-8

## Group D: Power dependence and the threshold interpretation

### D-01
- **Text (verbatim):** "At 50 nW, about half of the laser pulses produce a response above the noise floor, and the resulting pulses have widely scattered amplitudes. At 170 nW, nearly every laser pulse produces a photoresponse, forming a regular pulse train at the laser repetition period with a more uniform amplitude."
- **Location:** p. 7; Fig. 4a,b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-24

### D-02
- **Text (verbatim):** "The mean pulse amplitude rises from ≈18 mV at 50 nW to ≈53 mV at 170 nW, above a ≈14.5 mV noise floor (Figure 4c)"
- **Location:** p. 7; Fig. 4c
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-23, P-24, P-14

### D-03
- **Text (verbatim):** "In a single-photon nanowire detector, the photoresponse amplitude is set by the bias current and the load impedance and is independent of absorbed power once the detection threshold is exceeded (45, 59)"
- **Location:** p. 7–8
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** refs [45], [59]
- **References cited for it:** [45], [59]
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "Power-dependent switching statistics show that, in its present geometry, the device is an energy-threshold switch rather than a single-photon detector."
- **Location:** Abstract; p. 3 ("responds when roughly 104 or more photons are absorbed per pulse"); p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a–d; D-01, D-02, D-03, D-05
- **References cited for it:** [39], [45], [59]
- **Depends on:** D-01, D-02, D-03, D-05
- **Supplementary material:** partly needed (S1), not available
- **Checklist items:** P-53, P-21, P-30, P-23, P-8

### D-05
- **Text (verbatim):** "(≈1.1 × 104 photons, or ≈4.3 fJ, absorbed per pulse; Supporting Information, section S1)"
- **Location:** p. 8
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI S1 (not supplied)
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-21, P-30, P-18

### D-06
- **Text (verbatim):** "The switching rate remains low up to ≈8 µA, then rises steeply and saturates near 11 µA (≈0.9 Ic )."
- **Location:** p. 8; Fig. 4d
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Supplementary material:** not needed
- **Checklist items:** P-29, P-31

### D-07
- **Text (verbatim):** "The plateau, ≈1.2 × 106 s−1 (≈48% of the repetition rate), corresponds to a per-pulse switching probability of ≈0.48, a lower bound because noise pushes many near-threshold pulses below the trigger level at 50 nW."
- **Location:** p. 8; Fig. 4d
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4d
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-31

## Group E: Latching, comparisons and significance

### E-01
- **Text (verbatim):** "Our device does not latch at any bias or temperature studied, although the contact resistance shortens the electrical current-return time, which ordinarily favors latching (47)."
- **Location:** p. 8; abstract ("self-resets without latching across the tested bias range")
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (counts at 0.6–0.95 Ic, all T); Fig. 4b pulse train
- **References cited for it:** [47]
- **Supplementary material:** not needed
- **Checklist items:** P-56

### E-02
- **Text (verbatim):** "We suggest that current diversion is the main reason for this latch-free operation."
- **Location:** p. 8–9 (with the diversion fractions ≈89% and ≈48% and the comparison with Ir)
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** circuit estimate, p. 8–9
- **References cited for it:** [43], [58], [61]
- **Depends on:** A-04, A-06, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-56, P-8

### E-03
- **Text (verbatim):** "A second, independently fabricated Fe(Te,Se) microbridge (Device 2; Tc ≈ 13.8 K) showed the same latch-free behavior and a comparable reset time of ≈270 ps at 10 K and 0.95 Ic , with a timing jitter of 187±3 ps at the same bias"
- **Location:** p. 9
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI S6, S7, Table S1 (not supplied)
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-43, P-44

### E-04
- **Text (verbatim):** "The reset time of our van der Waals Fe(Te,Se) photodetector is shorter than the nanosecond-scale reset times typical of established low-Tc superconducting detectors (Supporting Information, Table S2)."
- **Location:** p. 8
- **Type:** comparison
- **Tier:** 2
- **Headline:** no (listed as H-7 in 00_extraction.md; neither the title nor the abstract depends on it)
- **Evidence offered in the paper:** Table S2 (not supplied)
- **Depends on:** B-04
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-26

### E-05
- **Text (verbatim):** "Our channel (Lk□ ≈ 44 pH) lies between MgB2 (≈2 pH) and the thin, disordered films normally used for SNSPDs (102 –103 pH) (20)"
- **Location:** p. 8
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** formula; ref [20]
- **References cited for it:** [20]
- **Depends on:** B-06
- **Supplementary material:** partly needed (S8), not available

### E-06
- **Text (verbatim):** "Whether Fe(Te,Se), or any iron-based superconductor, can operate as a fast, self-resetting switching photodetector above liquid-helium temperature has therefore remained open."
- **Location:** p. 3
- **Type:** significance
- **Tier:** 2
- **Headline:** no (listed as H-8 in 00_extraction.md; neither the title nor the abstract depends on it)
- **Evidence offered in the paper:** literature survey, refs [35]–[38]
- **References cited for it:** [35], [36], [37], [38]
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "If the present threshold of ≈104 absorbed photons per pulse scales with switching volume (44, 62, 64), narrowing the channel to 50–100 nm and thinning it to ≈5 nm would reduce it by about two orders of magnitude."
- **Location:** p. 9 (followed by the hotspot and bias steps)
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** scaling argument; refs [44], [62], [64], [65]
- **References cited for it:** [44], [62], [64], [65]
- **Depends on:** D-05
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "These results identify iron-based superconductors as candidates for fast photodetectors with simpler, lower-power cryocoolers."
- **Location:** Abstract; p. 10
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** B-09 and the paper as a whole
- **Depends on:** B-09, E-01
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting nanowire single-photon detectors (SNSPDs) offer…" | background, not a claim of this paper |
| Abstract 2: "Higher-transition-temperature superconductors could relax…" | background (motivation for E-08) |
| Abstract 3: "Here, we demonstrate fast photodetection above liquid-helium…" | B-09, B-01, E-06 |
| Abstract 4: "Under pulsed 531 nm illumination, the device self-resets…" | E-01, B-03, B-04 |
| Abstract 5: "The minimum timing jitter, 115 ps at 3.7 K…" | C-01, C-02, C-08 |
| Abstract 6: "Power-dependent switching statistics show…" | D-04, D-01, D-02, D-05, D-07 |
| Abstract 7: "These results identify iron-based superconductors…" | E-08 |
| Title: "Sub-nanosecond reset time and timing jitter … above 10 K" | B-04, C-02, B-09 |
| Summary (p. 10) 1: "In summary, an exfoliated, hBN-encapsulated Fe(Te,Se) microbridge operates as a fast, self-resetting optical switch…" | B-09, B-04, C-01, E-01 |
| Summary (p. 10) 2: "Although the present device is an energy-threshold switch…" | D-04, E-08 |
| p. 8 comparison: "The reset time of our van der Waals Fe(Te,Se) photodetector is shorter…" | E-04 |
| p. 9 limitations and Device 2 | E-03 |
| p. 9 outlook on single-photon detection | E-07 |

## Reading list

Fixed for Phase 4: [47] Wang et al. 2025 (τ30 formula with contacts; carries an erratum), [40] Annunziata et al. 2010 (Lk formula), [58] Skocpol, Beasley, Tinkham 1974 (theoretical basis of the electrothermal model), [14] Charaev et al. 2023 (τ30 definition, comparison), [45] Kerman et al. 2006 (reset set by series inductance and load; main outside support for B-04 framing).
