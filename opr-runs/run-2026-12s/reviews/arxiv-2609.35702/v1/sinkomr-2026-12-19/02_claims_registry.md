# Phase 2: Claims registry

48 claims in 7 groups. Group order follows the paper's logic: samples and devices first, then the ensemble measurements, the charge control, the single emitters, their linewidth, the photon budget, and finally the significance claims.

## Group A: Platform, devices and samples

### A-01
- **Text (verbatim):** "we introduce a silicon-on-SiC heterogeneous photonic platform in which silicon nanocavities evanescently couple to shallow vanadium dopants in commercial 4H SiC"
- **Location:** Abstract; p.3; Fig. 1; SI Sec. 1
- **Type:** method
- **Tier:** 2, new device concept within established hybrid-integration framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b–d (design, SEM, FDTD); SI Secs. 1–2; cavity-resonant emission in Figs. 2–4
- **References cited for it:** [29], [30], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-14

### A-02
- **Text (verbatim):** "(19.0 ± 0.2 GHz) for a quality factor of 12 × 103 and cavity-to-waveguide coupling efficiency (ηCW ) of 27 %"
- **Location:** p.4; Fig. 2c; SI Table 1
- **Type:** quantity
- **Tier:** 1, routine cavity characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c reflection fit (Q = 12340 ± 130)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### A-03
- **Text (verbatim):** "greatly improved waveguide-to-fiber coupling of 67 %, slightly exceeding the 63 % simulated value"
- **Location:** p.4; SI Sec. 2, Fig. S3d; SI Table 1, Table 3
- **Type:** quantity
- **Tier:** 1, routine optical measurement
- **Headline:** no
- **Evidence offered in the paper:** "Measured via reflected power" (SI p.15); simulation in Fig. S3d; no reflection trace for this device shown
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-9

### A-04
- **Text (verbatim):** "the maximum simulated Purcell factor for an emitter in SiC will occur at the Si/SiC interface to yield FPmax ≈ 980. This drops to FP ≈ 135 at a depth of 150 nm into the SiC, at the center of the cavity."
- **Location:** p.3; Fig. 1d; SI Sec. 2
- **Type:** model
- **Tier:** 1, standard FDTD result
- **Headline:** no
- **Evidence offered in the paper:** Method described in SI Sec. 2; F_P values are stated, not plotted; Q vs. mirror pairs in Fig. S3a
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### A-05
- **Text (verbatim):** "has undergone vanadium ion implantation at a fluence of 1 × 1011 cm−2"
- **Location:** p.3; SI Sec. 1.1.2; SI Table 1
- **Type:** method
- **Tier:** 1, stated preparation parameter
- **Headline:** no
- **Evidence offered in the paper:** Main text and SI Sec. 1.1.2 give 1 × 10^11 cm^-2; SI Table 1 gives 1.9 × 10^11 cm^-2
- **Supplementary material:** not needed
- **Checklist items:** P-16

### A-06
- **Text (verbatim):** "We believe this roughness limits the cavity quality factors on Sample B to ∼ 8 × 103 due to scattering losses at the Si–SiC interface."
- **Location:** SI p.4 (Sec. 1.1.2); p.4
- **Type:** interpretation
- **Tier:** 1, design-limitation statement, hedged
- **Headline:** no
- **Evidence offered in the paper:** Roughness 1–2 nm after anneal vs 0.2–0.3 nm as received (SI p.4); Q values of Samples A and B (Table 1); simulated Q 3.5 × 10^4 (Fig. S3a)
- **References cited for it:** [35], [36]
- **Depends on:** A-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-16

## Group B: Ensemble cavity-enhanced emission (Sample A)

### B-01
- **Text (verbatim):** "the ZPL emission increases by up to 121× relative to the far-detuned background, with an enhancement linewidth matching the cavity linewidth (100 pm)"
- **Location:** SI p.8 (Sec. 4.1); p.5; Fig. 2d; Fig. S5
- **Type:** observation
- **Tier:** 1, direct count-rate measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d (ZPL ≈ 0.55 Mcounts on ≈ 0.005); Fig. S5
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### B-02
- **Text (verbatim):** "the radiative lifetime measured on resonance decreases from the bulk value of 167 ns [15] for ZPL-filtered emission (stretched-exponential time constant, τ ) to 121 ns, and to 140 ns for PSB-filtered emission"
- **Location:** p.5; Fig. S5; SI Sec. 4.1
- **Type:** observation
- **Tier:** 1, direct time-resolved measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5 (τ vs detuning, 4 experiments); SI p.8 (β = 0.92, 0.95)
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-17

### B-03
- **Text (verbatim):** "we observe Purcell-enhanced photoluminescence"
- **Location:** Abstract; pp.3, 5; Fig. 2; SI Sec. 4
- **Type:** interpretation
- **Tier:** 2, new result within established cavity-QED framework
- **Headline:** yes
- **Evidence offered in the paper:** Detuning dependence of ZPL counts, lifetime and branching (Figs. 2d–e, S5, S6)
- **References cited for it:** [15]
- **Depends on:** B-01, B-02, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13, P-24

### B-04
- **Text (verbatim):** "we estimate an upper bound on the Purcell factor by taking the ratio of the ZPL to PSB count-rate increases (and correcting for background counts), FP ≤ 120/3.1 ≃ 38, under the simplistic assumption that both channels experience the same increase in excited population"
- **Location:** p.5; SI Sec. 4.1
- **Type:** model
- **Tier:** 2, quantitative bound from a simple model
- **Headline:** no
- **Evidence offered in the paper:** Ratio of the Fig. 2d enhancements; no derivation of why the ratio bounds F_P
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-26

### B-05
- **Text (verbatim):** "the cavity funnels 99.4 % of ZPL emission into this single line"
- **Location:** p.5; Fig. 2e; SI Sec. 4.2, Fig. S6
- **Type:** quantity
- **Tier:** 1, spectral branching measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e (log-scale spectra, 100 pm filter steps); SI p.10
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### B-06
- **Text (verbatim):** "transient spectral hole burning linewidths of 50 MHz on microsecond timescales"
- **Location:** Abstract; p.5; Fig. 2f; SI Sec. 4.3, Fig. S7
- **Type:** quantity
- **Tier:** 2, new quantity with a method-dependent definition
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2f (HWHM 25 ± 3 MHz); Fig. S7 (FWHM vs power, 52 MHz at the lowest power)
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23, P-27

### B-07
- **Text (verbatim):** "corresponding to a homogeneous linewidth of 50 MHz (Figure 2d)"
- **Location:** p.5; SI Sec. 4.3
- **Type:** interpretation
- **Tier:** 1, conversion from hole width to linewidth
- **Headline:** no
- **Evidence offered in the paper:** Hole width as in B-06; SI p.11 calls it a "proxy"
- **References cited for it:** [38]
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-27

### B-08
- **Text (verbatim):** "This homogeneous linewidth is much narrower than the cavity linewidth, placing this system in the bad cavity limit."
- **Location:** p.5; SI Sec. 4.3
- **Type:** interpretation
- **Tier:** 1, routine comparison of two widths
- **Headline:** no
- **Evidence offered in the paper:** 50 MHz vs 19 GHz (Fig. 2c, 2f)
- **Depends on:** A-02, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-09
- **Text (verbatim):** "the emitters may be subject to spectral diffusion driven by slow fluctuations in the local charge environment"
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 1, hedged qualitative inference
- **Headline:** no
- **Evidence offered in the paper:** Comparison of 50 MHz with the 1.3 MHz transform limit; power dependence in Fig. S7
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Charge repump and ionization

### C-01
- **Text (verbatim):** "a 905 nm repump laser that recovers the vanadium charge state with 95 % efficiency"
- **Location:** Abstract; p.6; Fig. 3b; SI Sec. 5.2, Fig. S9
- **Type:** quantity
- **Tier:** 2, new quantity from a purpose-built protocol
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3b (four repump powers); Fig. S9 histograms for SE1
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-20, P-32

### C-02
- **Text (verbatim):** "The entire optical interface operates through a single lensed fiber, including a 905 nm repump laser"
- **Location:** Abstract; p.3; Fig. 2a; SI Sec. 3.1, Fig. S4
- **Type:** method
- **Tier:** 2, hardware claim demonstrated by the setup
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2a; SI Fig. S4 and Sec. 3.1
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-03
- **Text (verbatim):** "Without periodic charge repumping, SE1 turns off entirely"
- **Location:** p.5; SI Sec. 5.1, Fig. S8
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8a
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-04
- **Text (verbatim):** "The repump efficiency is well described by a single-exponential fit dependent on only the total pulse energy"
- **Location:** p.6; Fig. 3b; SI Sec. 5.2
- **Type:** observation
- **Tier:** 1, fit to measured data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b fit lines; Fig. S9b
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-23

### C-05
- **Text (verbatim):** "it does imply it may be V3+"
- **Location:** SI p.12 (Sec. 5.2)
- **Type:** interpretation
- **Tier:** 1, hedged mechanism inference
- **Headline:** no
- **Evidence offered in the paper:** Energy-only scaling of the repump (C-04); charge-transition levels from SI ref. 9
- **References cited for it:** SI [9]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-32

### C-06
- **Text (verbatim):** "a rate that increases with excitation power following a power-law dependence with exponent 1.73 ± 0.08"
- **Location:** p.6; Fig. 3c; SI Sec. 5.3, Fig. S10
- **Type:** quantity
- **Tier:** 1, power-law fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c (9 points, no error bars); Fig. S10
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### C-07
- **Text (verbatim):** "This repump restored the desired charge state with high efficacy while significantly reducing the parasitic absorption and heating associated with conventional higher energy visible or ultraviolet repump wavelengths [15–17]."
- **Location:** p.3 (also pp.5, 8)
- **Type:** comparison
- **Tier:** 1, design-rationale comparison with prior practice
- **Headline:** no
- **Evidence offered in the paper:** Asserted; no cavity-drift, heating or visible/UV comparison data are shown
- **References cited for it:** [15]–[17]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### C-08
- **Text (verbatim):** "it minimizes perturbation to the emitter and its local charge environment between successive wavelength steps and scans, reducing repumpinduced spectral diffusion"
- **Location:** p.6; Fig. 4a; SI Sec. 5.3, Fig. S11, Table 2
- **Type:** interpretation
- **Tier:** 1, hedged protocol rationale
- **Headline:** no
- **Evidence offered in the paper:** SI Fig. S11 shows a 140 MHz shift after each 1 s repump (182 ms recovery); no scan-by-scan comparison of every-step vs triggered repump
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

## Group D: Single emitters SE1 and SE2 (Sample B)

### D-01
- **Text (verbatim):** "on the red edge of the distribution, we identify two spectrally isolated and stable peaks (SE1 and SE2) that persist across successive scans"
- **Location:** p.5; Fig. 3a
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (about 2.7 h of PLE scans)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-20, P-22

### D-02
- **Text (verbatim):** "we isolate individual vanadium centers with high-purity single photon emission"
- **Location:** Abstract; p.7; Fig. 4c; SI Sec. 7
- **Type:** observation
- **Tier:** 2, single-emitter claim needs g2 evidence below the threshold
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c: g2(0) = 0.0184 ± 0.0082 vs 0.346; SI Sec. 7.1; Fig. S12
- **Depends on:** D-01, D-06
- **Supplementary material:** partly needed (SI Sec. 7.1 supplied)
- **Checklist items:** P-11, P-21, P-30, P-31

### D-03
- **Text (verbatim):** "we successfully isolate and resonantly address individual implanted V4+ centers"
- **Location:** p.3; p.5
- **Type:** interpretation
- **Tier:** 1, identity assignment of an emitter
- **Headline:** no
- **Evidence offered in the paper:** Emission wavelength 1278.99 nm, ionization and 905 nm repump behaviour, ZPL emission (Fig. 3a, 3c)
- **References cited for it:** [15], [16]
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### D-04
- **Text (verbatim):** "Under resonant excitation, the lifetime of SE1 is 109 ns (Figure 4b)"
- **Location:** p.6; Fig. 4b
- **Type:** quantity
- **Tier:** 1, direct time-resolved measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, 109 ± 1 ns, mono-exponential fit over about 6 lifetimes
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9

### D-05
- **Text (verbatim):** "a Purcell-enhanced lifetime of 109 ns"
- **Location:** Abstract; p.7; SI Sec. 6.1
- **Type:** interpretation
- **Tier:** 2, attributes a lifetime change to the cavity; needs on/off-resonance evidence
- **Headline:** yes
- **Evidence offered in the paper:** Comparison of 109 ns with the literature bulk value 167 ns; simulated F_P ≈ 30 (SI p.16); SE2 at 137.9 ns (Fig. S12b)
- **References cited for it:** [15]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-24, P-25

### D-06
- **Text (verbatim):** "the single emitter discrimination limit must be corrected to a stricter threshold of 0.346 as opposed to the conventional value of 0.5"
- **Location:** p.7; SI Sec. 7.1
- **Type:** model
- **Tier:** 1, derivation checked by arithmetic
- **Headline:** no
- **Evidence offered in the paper:** SI Eqs. (51), (54); τ_d = 40 ns, τ = 109 ns
- **Depends on:** D-04
- **Supplementary material:** fully needed (supplied)
- **Checklist items:** P-17, P-30

### D-07
- **Text (verbatim):** "We also obtain similar lifetime and antibunching results for isolated peak SE2"
- **Location:** p.7; SI Sec. 7.2, Fig. S12
- **Type:** observation
- **Tier:** 1, second-emitter replication
- **Headline:** no
- **Evidence offered in the paper:** Fig. S12a (g2 histogram), S12b (τ = 137.9 ± 1.2 ns); no SE2 g2(0) value or fit quoted
- **Depends on:** D-02, D-04
- **Supplementary material:** fully needed (supplied)
- **Checklist items:** P-20

### D-08
- **Text (verbatim):** "We attribute the bunching at small bin delays (20 > |n| ≥ 1) to spectral diffusion based upon the dramatic reduction in bunching when SE1 is measured at increased temperature"
- **Location:** p.7; SI Sec. 7.2, Fig. S12a
- **Type:** interpretation
- **Tier:** 1, mechanism inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, Fig. S12a (3 K vs 6 K)
- **References cited for it:** [15]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group E: Single-emitter linewidth and spectral diffusion

### E-01
- **Text (verbatim):** "The cumulative PLE data yield an emitter linewidth of 750 MHz, which reduces to 675 MHz when drift-free scans are selected"
- **Location:** p.6; Fig. 4a; SI Fig. S8
- **Type:** quantity
- **Tier:** 1, fitted linewidth
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (Lorentzian fit, no value); Fig. S8b (675 ± 40 MHz, dataset without repump)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-16, P-22

### E-02
- **Text (verbatim):** "corresponding to a transform-limited linewidth of 1.45 MHz"
- **Location:** p.6
- **Type:** quantity
- **Tier:** 1, arithmetic from the lifetime
- **Headline:** no
- **Evidence offered in the paper:** 1/(2πτ) with τ = 109 ns
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-17

### E-03
- **Text (verbatim):** "The measured linewidth exceeds this limit by more than two orders of magnitude, indicating that spectral diffusion on timescales up to seconds dominates the observed broadening."
- **Location:** p.6
- **Type:** interpretation
- **Tier:** 2, mechanism for a width far above the lifetime limit; needs the ordinary alternatives excluded
- **Headline:** no
- **Evidence offered in the paper:** Linewidth vs transform limit; bunching (Fig. 4c); TSHB (Fig. 2f); post-repump shift (Fig. S11); no applied magnetic field and no hyperfine analysis
- **References cited for it:** [15], [16]
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-28

### E-04
- **Text (verbatim):** "We attribute much of this spectral diffusion to charge fluctuations of background impurities in the commercial substrates used in this work"
- **Location:** p.7
- **Type:** interpretation
- **Tier:** 1, hedged attribution in the outlook
- **Headline:** no
- **Evidence offered in the paper:** Citation [40] for V2 centres in similar substrates; no comparison between substrates or against a bulk control
- **References cited for it:** [40]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### E-05
- **Text (verbatim):** "the measured single-emitter linewidth of 675 MHz agrees closely with values reported for implanted V4+ centers in bulk SiC [15, 16], confirming that the heterogeneous integration does not measurably degrade the optical coherence of the implanted emitters"
- **Location:** p.8
- **Type:** comparison
- **Tier:** 2, comparison with literature used to support an integration claim
- **Headline:** no
- **Evidence offered in the paper:** Linewidth 675 MHz vs literature values of refs. [15], [16]; no same-sample unstamped control
- **References cited for it:** [15], [16]
- **Depends on:** E-01, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-29

### E-06
- **Text (verbatim):** "the mean GS1-ES1 transition center is initially detuned by ∆λ0 = −0.8 pm (∼ 140 MHz) and shifts back towards its steady state value during the recovery"
- **Location:** SI p.13 (Sec. 5.3); Figs. S11b–c; Table 2
- **Type:** quantity
- **Tier:** 1, fitted shift and recovery
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11c; Table 2 (four repump powers: 140–146 MHz)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

## Group F: Photon collection efficiency

### F-01
- **Text (verbatim):** "enabling efficient zero-phonon line (ZPL) collection under resonant excitation"
- **Location:** Abstract; pp.3, 7; SI Sec. 6
- **Type:** significance
- **Tier:** 2, efficiency claim with a quantitative comparison implied
- **Headline:** yes
- **Evidence offered in the paper:** Directly measured link efficiencies (Table 3), cavity coupling (Fig. 2c, SI p.15), SE1 counts; comparison with confocal in SI Sec. 6.2
- **Depends on:** A-03, F-02
- **Supplementary material:** partly needed (SI Sec. 6 supplied)
- **Checklist items:** P-13, P-14, P-33

### F-02
- **Text (verbatim):** "dopant to fiber collection efficiencies of at least 21 %"
- **Location:** p.7; SI Sec. 6.1
- **Type:** quantity
- **Tier:** 2, derived efficiency stated as a bound
- **Headline:** no
- **Evidence offered in the paper:** Eq. (7) and Table 3 with literature D and η_QE; F_P range 12–118; η_CW × η_fibre = 0.234
- **References cited for it:** [15], [14]
- **Depends on:** A-03, D-05, F-03
- **Supplementary material:** fully needed (supplied)
- **Checklist items:** P-4, P-17, P-33

### F-03
- **Text (verbatim):** "this gives us an estimate that the Purcell factor experienced by SE1 while on resonance with the cavity is in the range of 12 − 118"
- **Location:** SI p.16 (Sec. 6.1, Eq. 7)
- **Type:** model
- **Tier:** 2, derived range from a lifetime change and literature inputs
- **Headline:** no
- **Evidence offered in the paper:** Eq. (7) with ξ = 0.9, D = 0.25, η_QE = 0.02–0.2, τ = 167 → 109 ns
- **References cited for it:** [15]
- **Depends on:** D-05
- **Supplementary material:** fully needed (supplied)
- **Checklist items:** P-4, P-25, P-33

### F-04
- **Text (verbatim):** "The total detection efficiency of a photon coupled into the fiber is estimated to be 0.0108"
- **Location:** SI p.17 (Sec. 6.1); SI Table 3
- **Type:** quantity
- **Tier:** 1, product of listed transmissions
- **Headline:** no
- **Evidence offered in the paper:** SI Table 3 (listed components)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-17, P-34

### F-05
- **Text (verbatim):** "our platform represents an order of magnitude improvement in collection efficiency from a confocal microscope"
- **Location:** SI p.17 (Sec. 6.2); p.2
- **Type:** comparison
- **Tier:** 1, standard optics estimate against a derived efficiency
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (8)–(9): 3.85 % escape, 2.75 % for NA 0.85, 1.9 % with objective transmission 0.68
- **References cited for it:** [16]
- **Depends on:** F-02
- **Supplementary material:** fully needed (supplied)
- **Checklist items:** P-17

## Group G: Significance, outlook and background claims

### G-01
- **Text (verbatim):** "These results establish Si-on-SiC as a scalable, foundry-compatible platform for telecom-wavelength spin-photon interfaces."
- **Location:** Abstract; p.8
- **Type:** significance
- **Tier:** 2, claim of platform viability beyond the single devices measured
- **Headline:** yes
- **Evidence offered in the paper:** Fabrication description (SI Sec. 1); 95 % yield for non-implanted smooth samples (SI p.5); two devices with emitters; no spin measurements
- **References cited for it:** [33]
- **Depends on:** A-01, C-02, F-01
- **Supplementary material:** partly needed (SI Sec. 1 supplied)
- **Checklist items:** P-12, P-13, P-14, P-20

### G-02
- **Text (verbatim):** "The results presented here already satisfy most optical front-end requirements for a telecom O-band quantum network node that can co-exist with classical C-band traffic"
- **Location:** p.8
- **Type:** significance
- **Tier:** 2, summary assessment of readiness
- **Headline:** no
- **Evidence offered in the paper:** Items listed in the sentence: resonant single-emitter addressing, ZPL single-photon collection, fibre-coupled charge management; linewidth discussion on p.7
- **References cited for it:** [20]
- **Depends on:** D-02, E-01, F-02, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-03
- **Text (verbatim):** "a reasonable reduction in the depth of the V dopants (or ALE to bring deeply embedded V-dopants closer to the surface) from 150 nm to 15 nm should achieve a roughly 20-fold increase the maximum Purcell factor"
- **Location:** p.7
- **Type:** model
- **Tier:** 1, scaling estimate from the paper's own simulation
- **Headline:** no
- **Evidence offered in the paper:** Own numbers on p.3: F_P ≈ 980 at the interface, ≈ 135 at 150 nm, 1/e intensity decay length 75 nm
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-17

### G-04
- **Text (verbatim):** "allows low-photon-number quantum signals to coexist with strong classical C-band traffic in the same fiber, mitigating noise from spontaneous Raman scattering [20]"
- **Location:** p.2
- **Type:** citation
- **Tier:** 1, background statement taken from a cited work
- **Headline:** no
- **Evidence offered in the paper:** Cited to [20]
- **References cited for it:** [20]
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "This has restricted all previous measurement of single V4+ :SiC defects to collection of ... from the incoherent phonon sideband (PSB) [15, 16]"
- **Location:** p.2
- **Type:** citation
- **Tier:** 1, background statement about prior work
- **Headline:** no
- **Evidence offered in the paper:** Cited to [15], [16]
- **References cited for it:** [15], [16]
- **Supplementary material:** not needed

### G-06
- **Text (verbatim):** "spin relaxation times up to 28 s at millikelvin temperatures"
- **Location:** p.2; Abstract (second-scale)
- **Type:** citation
- **Tier:** 1, background value from the literature
- **Headline:** no
- **Evidence offered in the paper:** Cited to [16], [17], [21]
- **References cited for it:** [16], [17], [21]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Vanadium color centers in silicon carbide (SiC) offer telecom O-band emission, sub-microsecond…" | G-06, B-02, D-04 |
| Abstract 2: "However, efficient photon extraction from the high-refractive-index SiC host…" | G-05, F-05 |
| Abstract 3: "Here, we introduce a silicon-on-SiC heterogeneous photonic platform…" | A-01, A-02, A-03, A-04, F-01 |
| Abstract 4: "In as-grown ensembles, we observe Purcell-enhanced photoluminescence…" | B-01, B-02, B-03, B-04, B-05, B-06, B-07, B-08, B-09 |
| Abstract 5: "In dilute implanted samples, we isolate individual vanadium centers…" | A-05, D-01, D-02, D-03, D-04, D-05, D-06, D-07, D-08 |
| Abstract 6: "The entire optical interface operates through a single lensed fiber…" | C-01, C-02, C-03, C-04, C-05, C-06, C-08 |
| Abstract 7: "These results establish Si-on-SiC as a scalable, foundry-compatible platform…" | G-01, G-02 |
| p.2 intro: "Operating in the O-band enables low-loss fiber links…" | G-04 |
| p.3: "This repump restored the desired charge state…" | C-07 |
| p.7 summary: "we demonstrate Purcell-enhanced emission, resonant single-emitter addressing…" | B-03, D-01, D-05, F-02, F-05 |
| p.7: "Future implementations of this platform can achieve even more impressive photonic enhancement…" | A-06, G-03 |
| p.7: "However, our measurements clearly indicate narrowing the single-emitter optical linewidth…" | E-01, E-02, E-03 |
| p.7–8: "We attribute much of this spectral diffusion to charge fluctuations…" | E-04 |
| p.8: "Importantly, the non-destructive nature of the heterogeneous integration…" | E-05 |
| p.8: "The results presented here already satisfy most optical front-end requirements…" | G-02 |
| p.8: "Finally, this platform provides clear advantages to future scaling…" | C-07, G-01 |
| SI Sec. 5.3: repump-induced spectral shift and recovery | E-06 |
| SI Sec. 6: photon budget | F-02, F-03, F-04, F-05 |

## Reading list for Phase 4

High priority from Phase 1, plus the main outside support for headline claims:
- [15] Wolfowicz et al. 2020 (supports B-02, D-05, E-05, F-02, F-03).
- [16] Cilibrizzi et al. 2023 (supports E-03, E-05, G-05).
- [14] Spindlberger et al. 2019 (supports F-02, F-03).
- [38] Weiss et al. 2021 (supports B-06, B-07).
- SI [9] Mitchel et al. 2007 (supports C-05); [20] Thomas et al. 2024 (G-04); [33] DeVault et al. 2024 (A-01, G-01); Crook et al. 2020 (benchmark for P-24); [17] Ahn et al. and [18] Astner et al. (G-06).
