# Phase 2: Claims registry

51 claims in six groups. Groups follow the paper's logic: sample and setting (A), spectroscopy protocol and spectral-function extraction (B), spectra at T/T_F = 0.19 compared with theory (C), ejection peak deviations and the molaron interpretation (D), temperature dependence (E), significance and imported theory (F).

## Group A: Sample and experimental setting

### A-01
- **Text (verbatim):** "This realizes the heaviest Fermi polaron accessible in a stable alkali-atom system with a mass ratio of Mimp/mbath ≈ 22."
- **Location:** Sec. I, p. 1 (also Abstract: "Realized with the heaviest impurity-to-bath mass ratio available in ultracold alkali-atom mixtures")
- **Type:** comparison
- **Tier:** 1, follows from the alkali masses
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1a; species choice
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-02
- **Text (verbatim):** "the impurities probe an almost homogeneous region of the Fermi gas with a local Fermi energy of EF = h × 32(4) kHz = kB × 1.5(2) µK (cf. Appendix C)."
- **Location:** Sec. II, p. 2
- **Type:** quantity
- **Tier:** 1, standard density-based E_F
- **Headline:** no
- **Evidence offered in the paper:** App. C; Ref. [40]
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-20, P-23

### A-03
- **Text (verbatim):** "The peak-density ratio results in n0,Li/n0,Cs ≈ 8, justifying the impurity picture [3, 4, 13, 15]."
- **Location:** Sec. II, p. 2
- **Type:** quantity
- **Tier:** 1, routine concentration estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11 lower panel
- **References cited for it:** [3], [4], [13], [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-23

### A-04
- **Text (verbatim):** "The impurities are thermalized with the fermionic bath at a reduced temperature of T/TF = 0.19(3)."
- **Location:** Sec. II, p. 2
- **Type:** quantity
- **Tier:** 1, standard thermometry (via Ref. [40])
- **Headline:** no
- **Evidence offered in the paper:** Ref. [40]; Fig. 11
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-24

### A-05
- **Text (verbatim):** "We find that the averaged spectral functions are almost indistinguishable from the ones that do not consider the finite impurity cloud size, justifying the approximation made in the main text."
- **Location:** App. C, p. 8, Fig. 9
- **Type:** model
- **Tier:** 1, routine local-density check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-36

### A-06
- **Text (verbatim):** "In our experiment, finite-range effects can be neglected due to the broad Feshbach resonance"
- **Location:** Sec. I, p. 2
- **Type:** method
- **Tier:** 1, standard for broad resonances
- **Headline:** no
- **Evidence offered in the paper:** asserted; resonance characterised in Ref. [40]
- **References cited for it:** [40] (implicitly)
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-27

### A-07
- **Text (verbatim):** "We find no significant change in the spectral function for the thermally populated momenta, justifying our comparison at zero momentum in the main text."
- **Location:** App. G, p. 12, Fig. 14, Eq. (G1)
- **Type:** model
- **Tier:** 1, routine approximation check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 14; Eq. (G1)
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-33

## Group B: Spectroscopy protocol and extraction of the spectral function

### B-01
- **Text (verbatim):** "This waiting time needs to be long enough for the system to relax into its thermal equilibrium state, and is experimentally optimized by increasing it until the resulting spectra do not change anymore, as exemplified in Fig. 2."
- **Location:** Sec. II, p. 3, Fig. 2
- **Type:** method
- **Tier:** 1, routine procedure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 (one interaction strength, 1/(k_F a)=0.48(5))
- **Supplementary material:** not needed
- **Checklist items:** P-34, P-35

### B-02
- **Text (verbatim):** "This demonstrates that the presented ejection spectra indeed describe the thermal equilibrium state of the heavy Fermi polaron."
- **Location:** Sec. II, p. 3
- **Type:** interpretation
- **Tier:** 2, needed for every ejection comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-34, P-35

### B-03
- **Text (verbatim):** "Remarkably, this agreement is observed not only at low drive strengths, where it is expected from FGR, but also at higher drive strengths, where deviations from the quadratic behavior emerge and the response saturates at α ≈ 0.6."
- **Location:** Sec. III, pp. 4, Fig. 3
- **Type:** observation
- **Tier:** 2, empirical drive-strength characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. 8
- **References cited for it:** [8]
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-37

### B-04
- **Text (verbatim):** "We find the same response for all interaction strengths and for both spectroscopic methods upon rescaling the drive strength by Ω̃FDA."
- **Location:** Sec. III, p. 4, Figs. 3, 8
- **Type:** observation
- **Tier:** 2, basis of a single desaturation function
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (representative selection), Fig. 8 (all ejection data)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-18, P-19, P-37

### B-05
- **Text (verbatim):** "As a preliminary step, we demonstrated that the spectral function I can be extracted from the measured transferred fraction α also slightly above the regime of validity of linear response theory"
- **Location:** Sec. VI, p. 6
- **Type:** method
- **Tier:** 2, new empirical correction scheme
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, Eqs. (2)–(3), App. B
- **Depends on:** B-03, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-28, P-30, P-37

### B-06
- **Text (verbatim):** "with ξ = 1/τ × ∫ dω′/(2π) Sτ(ω′) ≈ 0.3 accounting for the Blackman-shaped pulse envelope."
- **Location:** Sec. III, p. 5, after Eq. (3)
- **Type:** quantity
- **Tier:** 1, computable property of the window
- **Headline:** no
- **Evidence offered in the paper:** definition
- **References cited for it:** [43], [44]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-31

### B-07
- **Text (verbatim):** "The injection (ejection) spectra are recorded with a pulse length τ = 372 µs (τ = 230 µs), which corresponds to a spectral resolution with a full width at half maximum (FWHM) of 0.14EF (0.22EF)."
- **Location:** App. A, p. 7
- **Type:** quantity
- **Tier:** 1, computable resolution
- **Headline:** no
- **Evidence offered in the paper:** stated
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-31

### B-08
- **Text (verbatim):** "Note that in the strongly interacting regime, where the spectral response is broad, this procedure leaves the results essentially unchanged since the transferred fraction remains small, α < 0.3."
- **Location:** Sec. III, p. 5
- **Type:** observation
- **Tier:** 1, a statement about the size of a correction
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 4 shows α
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-13

### B-09
- **Text (verbatim):** "Importantly, the predictions contain no free parameters [46]."
- **Location:** Sec. IV, p. 5; footnote [46]
- **Type:** method
- **Tier:** 2, central to the benchmark character
- **Headline:** no
- **Evidence offered in the paper:** footnote [46]; App. A
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-33

## Group C: Spectra at T/T_F = 0.19 compared with theory

### C-01
- **Text (verbatim):** "In the injection spectra, the attractive (ℏω < 0) and repulsive (ℏω > 0) polaron branches are visible. … In contrast, the ejection spectra show only the attractive polaron branch, with pronounced high-frequency tails."
- **Location:** Sec. IV, p. 5, Fig. 4, Fig. 7
- **Type:** observation
- **Tier:** 1, expected spectral features
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 7
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-02
- **Text (verbatim):** "For injection spectroscopy, the measured data are in excellent agreement with the theoretical predictions within the experimental uncertainties (left panel of Fig. 4). Both the peak positions and widths, as well as the full structure between the two polaron branches, are accurately reproduced."
- **Location:** Sec. IV, p. 5, Fig. 4
- **Type:** comparison
- **Tier:** 2, new parameter-free comparison
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 left, Fig. 7 left
- **Depends on:** A-02, A-04, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20, P-21, P-29, P-33

### C-03
- **Text (verbatim):** "Similarly, the ejection spectra are also well captured by both theoretical models, including the pronounced high-frequency tail (right panel of Fig. 4)."
- **Location:** Sec. IV, p. 5, Fig. 4
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 right, Fig. 7 right
- **Depends on:** B-02, B-09
- **Supplementary material:** not needed
- **Checklist items:** P-29, P-33

### C-04
- **Text (verbatim):** "Comparison with different many-body theories shows that the functional determinant approach and the variational Chevy ansatz are nearly indistinguishable under the experimental conditions"
- **Location:** Abstract; Sec. IV, p. 5 ("very similar"); Fig. 4
- **Type:** model
- **Tier:** 2, theory result at new mass ratio
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (solid vs dotted), Fig. 12b
- **References cited for it:** [24], [25], [27]
- **Supplementary material:** not needed
- **Checklist items:** P-33

### C-05
- **Text (verbatim):** "Residual deviations are smaller than the experimental uncertainty of the Fermi energy EF, which primarily rescales the horizontal axes, as represented by the gray error bands."
- **Location:** Sec. IV, p. 5, Fig. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 gray band
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-21

### C-06
- **Text (verbatim):** "It is remarkable that already at T = 0.2 TF thermal effects mask the inherent differences between both models, that become apparent at lower temperatures (Appendix F)."
- **Location:** Sec. IV, p. 5; App. F, Fig. 13
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 13 (T=0)
- **Supplementary material:** not needed
- **Checklist items:** P-33

### C-07
- **Text (verbatim):** "We find that both static and mobile impurity models reproduce our measurements within experimental uncertainties, provided that finite-temperature effects at T/TF = 0.19(3) are taken into account."
- **Location:** Sec. VI, p. 6
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 5, 7
- **Depends on:** C-02, C-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17, P-20, P-21

### C-08
- **Text (verbatim):** "We find remarkable agreement for all interaction strengths with the FDA predictions at the experimental temperature."
- **Location:** App. A, p. 7, Fig. 7
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-29

### C-09
- **Text (verbatim):** "the theoretical predictions of the ejection spectral function Iej and injection spectral function Iinj are inherently connected by Iej(−ℏω) = Iinj(ℏω) exp[β(∆F − ℏω)], with ∆F the free energy difference between the interacting and the non-interacting equilibrium state [38]."
- **Location:** Sec. IV, p. 5
- **Type:** citation
- **Tier:** 1, established theory
- **Headline:** no
- **Evidence offered in the paper:** Ref. [38]
- **References cited for it:** [38]
- **Supplementary material:** not needed
- **Checklist items:** P-38

## Group D: Ejection peak deviations and the molaron interpretation

### D-01
- **Text (verbatim):** "While for attractive interactions, the measured peak lies slightly above the energy of the FDA prediction, for repulsive interactions, it lies below."
- **Location:** Sec. IV, p. 5, Fig. 5 inset (Abstract: "A more detailed analysis of the ejection spectra reveals small deviations from theory")
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Fig. 10a
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17, P-20, P-28, P-30

### D-02
- **Text (verbatim):** "The sharp change in this difference appears close to the predicted polaron-to-molaron crossing calculated by the mass-gap theory at zero temperature (dashed gray line) [33]."
- **Location:** Sec. IV, p. 5, Fig. 5 inset
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 inset, Fig. 10
- **References cited for it:** [33]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20, P-30

### D-03
- **Text (verbatim):** "The observed deviation may therefore signal that the polaron–molaron crossover can be resolved under our experimental conditions."
- **Location:** Sec. IV, p. 5 (Abstract: "small deviations from theory that might indicate the polaron-to-molaron crossover")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, App. D, Fig. 10
- **References cited for it:** [6], [33]
- **Depends on:** D-01, D-02, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10, P-17

### D-04
- **Text (verbatim):** "The numerical differences between extraction routines are small and, importantly, do not affect the systematic behavior."
- **Location:** App. D, p. 8
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (results of the two other methods not shown)
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-28

### D-05
- **Text (verbatim):** "While the Chevy ansatz predictions capture the measured peak positions slightly better than the FDA model for positive interaction parameters, it still does not predict a sharp change."
- **Location:** App. D, p. 8, Fig. 10a
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10a
- **Supplementary material:** not needed
- **Checklist items:** P-33

### D-06
- **Text (verbatim):** "Overall, we find good agreement across the full interaction range, including the sharp change near unitarity."
- **Location:** App. D, p. 9, Fig. 10a (mass-gap T=0 minus FDA T=0 vs experiment minus FDA T=0.2)
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10a
- **References cited for it:** [32], [33]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-33

### D-07
- **Text (verbatim):** "Moreover, it points out that especially for the ejection spectra, an accurate description of the dimer state is essential for reproducing the measurements, even for a mass ratio of 22 at finite temperature."
- **Location:** App. D, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10a
- **Depends on:** D-05, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-33

### D-08
- **Text (verbatim):** "the predicted energy separation between the polaron and dressed-dimer states remains below 0.05 EF throughout the experimentally probed interaction range … both states are expected to be thermally populated for all interaction strengths."
- **Location:** App. D, p. 9, Fig. 10b
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10b
- **References cited for it:** [32], [33]
- **Supplementary material:** not needed
- **Checklist items:** P-33

### D-09
- **Text (verbatim):** "These deviations might indicate the polaron-to-molaron crossover as already observed for equal mass systems [6], which is a sign of the remaining mobility of the impurity."
- **Location:** Sec. VI, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Sec. IV, App. D
- **References cited for it:** [6]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

## Group E: Temperature dependence at unitarity

### E-01
- **Text (verbatim):** "This reduces the final 6Li atom number down to ∼ 2×10^4 and consequently reduces the fermion density from 4.0(7) × 10^12 cm−3 to 4.0(6) × 10^11 cm−3, which affects the Fermi temperature, as shown in the upper panel of Fig. 11."
- **Location:** App. E, p. 9, Fig. 11
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-23, P-24

### E-02
- **Text (verbatim):** "the density ratio between Li and Cs remains approximately constant throughout this process, thereby justifying the impurity treatment, as shown in the lower panel of Fig. 11."
- **Location:** App. E, p. 9, Fig. 11
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11 lower panel
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### E-03
- **Text (verbatim):** "Although the theory approximately captures the shape and size of the measured spectra, the peak positions show discrepancies between theory and experiment"
- **Location:** Sec. V, p. 6, Fig. 6
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6, Fig. 12
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-29

### E-04
- **Text (verbatim):** "As expected, the peak positions of both theory and experiment approach the bare Cs transition (ω = 0) as the temperature is increased."
- **Location:** Sec. V, p. 6, Fig. 6
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (absolute frequency)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### E-05
- **Text (verbatim):** "However, while the FDA predicts an essentially vanishing shift for T/TF ≳ 1, the experimentally determined spectra exhibit a sizable shift for all measurements."
- **Location:** Sec. V, p. 6, Figs. 6, 12b (Sec. VI: "we observe deviations from the predicted polaron shift")
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6, Fig. 12b
- **Depends on:** B-02, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-22, P-25, P-35, P-39

### E-06
- **Text (verbatim):** "Instead of a reduction of the peak position, it remains constant for higher temperatures."
- **Location:** App. E, p. 9, Fig. 12b
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### E-07
- **Text (verbatim):** "For injection we observe that at increasing temperatures the inherent structure of the spectrum vanishes and only a broad peak without any shift remains. This observation is in agreement with the predictions."
- **Location:** App. E, p. 9, Fig. 12a
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12a left
- **Supplementary material:** not needed
- **Checklist items:** P-29

### E-08
- **Text (verbatim):** "we find that for all temperatures T/TF ≳ 0.2, the two theoretical predictions are essentially identical."
- **Location:** Sec. V, p. 6; App. E, Fig. 12b
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 12b
- **Supplementary material:** not needed
- **Checklist items:** P-33

### E-09
- **Text (verbatim):** "The polaron shift is well described by Chevy-type calculations up to T/TF ≈ 0.75, where it suddenly jumps to zero — a feature that is not captured by any existing theoretical model [25, 47]."
- **Location:** Sec. V, p. 6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Refs. [5], [25], [47]
- **References cited for it:** [5], [25], [47]
- **Supplementary material:** not needed

### E-10
- **Text (verbatim):** "Owing to the small splitting at our mass ratio, we expect that the molaron acquires a significant thermal population already at our lowest investigated degree of degeneracy. In the equal-mass case, by contrast, a significant molaron population is expected only at temperatures around the observed jump, cf. Ref. [6]."
- **Location:** Sec. V, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** App. D (Fig. 10b); Ref. [6]
- **References cited for it:** [6]
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-11
- **Text (verbatim):** "The mismatch at the polaron peak between the predicted amplitudes and the observations showcases the limitations of the treatment in Sec. III for too large drive strengths."
- **Location:** Sec. V, p. 6, Fig. 6
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6, Fig. 12a
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-37

## Group F: Significance and imported theory

### F-01
- **Text (verbatim):** "Realized with the heaviest impurity-to-bath mass ratio available in ultracold alkali-atom mixtures, these measurements provide a benchmark for Fermi polaron theories."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 1
- **Headline:** yes
- **Evidence offered in the paper:** Sections III–V
- **Depends on:** A-01, B-09, C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-11

### F-02
- **Text (verbatim):** "This work provides a comprehensive experimental comparison of injection and ejection spectral functions of a Fermi polaron obtained from one ultracold atom setup."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 7, 12
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-38

### F-03
- **Text (verbatim):** "In an accompanying Letter [35] we outline that this can be used to demonstrate the Tasaki–Crooks fluctuation theorem [36, 37] and to extract the polaron free energy [38, 39]."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Ref. [35] (manuscript in preparation)
- **References cited for it:** [35], [36], [37], [38], [39]
- **Supplementary material:** fully needed, not available (Ref. [35] unpublished)

### F-04
- **Text (verbatim):** "Further differentiation between the model predictions would require substantially lower reduced temperatures T/TF, which are experimentally challenging to achieve in ultracold-atom systems [48]."
- **Location:** Sec. VI, p. 7
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 13
- **References cited for it:** [48]
- **Depends on:** C-06
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "It predicts an energy gap ∆M/EF = 2mbath/Mimp that regularizes the low-energy excitations associated with the Anderson orthogonality catastrophe, where EF is the Fermi energy."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Refs. [32], [33]; Eq. (F12)
- **References cited for it:** [32], [33]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "In addition to forming a polaron, the impurity can form a dimer with one bath atom. This dimer state is again dressed by excitations of the Fermi sea, as experimentally observed in [6]."
- **Location:** Sec. I, p. 2
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Ref. [6]
- **References cited for it:** [6]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present a direct comparison of injection and ejection spectroscopy…" | F-02, C-01 |
| Abstract 2: "By tuning impurity-bath interactions using a magnetic Feshbach resonance…" | A-06, B-05, C-01 |
| Abstract 3: "Comparison with different many-body theories shows…" | C-04, C-02, C-03 |
| Abstract 4: "A more detailed analysis of the ejection spectra reveals small deviations…" | D-01, D-03 |
| Abstract 5: "Realized with the heaviest impurity-to-bath mass ratio…" | A-01, F-01 |
| Conclusion 1: "In summary, we have presented a comprehensive comparison…" | F-02 |
| Conclusion 2: "As a preliminary step, we demonstrated that the spectral function I can be extracted…" | B-05, B-03, B-04 |
| Conclusion 3: "Furthermore, we observed relaxation of the system to its thermal equilibrium state." | B-01, B-02 |
| Conclusion 4: "Through a detailed comparison with several theoretical approaches, we benchmarked…" | F-01 |
| Conclusion 5: "We find that both static and mobile impurity models reproduce our measurements…" | C-07 |
| Conclusion 6: "This agreement is somewhat surprising because the mobile-impurity model…" | C-06 |
| Conclusion 7: "While the theoretical predictions agree well with the injection spectra, small discrepancies appear…" | C-02, D-01 |
| Conclusion 8: "These deviations might indicate the polaron-to-molaron crossover…" | D-09, D-03 |
| Conclusion 9: "Additionally, we investigate the behavior of the heavy Fermi polaron at increasing T/TF." | E-03 |
| Conclusion 10: "Besides the generally expected behavior, we observe deviations from the predicted polaron shift." | E-04, E-05 |
| Conclusion 11: "Further differentiation between the model predictions would require…" | F-04 |
| Conclusion 12: "Solid-state experiments, such as those based on transition-metal dichalcogenides…" | none: outlook, not a claim about this work's results |

## Reading list for Phase 4

High priority from Phase 1: [5], [6], [8], [32], [33], [40]. Added: [47] (main outside support for E-09, read in full). The medium-priority [38], [39] and [25] were read at abstract level during Phase 3 and are recorded in the citations table.

## Note to the user after Phase 2 (automated run, recorded here)

51 claims in six groups (A 7, B 9, C 9, D 9, E 11, F 6), 12 marked headline. Cards: the seven core cards, T-QUANTUM-GASES, T-FESHBACH-RESONANCES, T-MODEL-FITTING, T-ANALOG-QUANTUM-SIMULATION, plus three ad hoc items for impurity rf/Raman spectroscopy. Reading list: [5], [6], [8], [32], [33], [40], [47]. No supplementary material exists; the accompanying Letter [35] is unpublished, so F-03 cannot be evaluated.
