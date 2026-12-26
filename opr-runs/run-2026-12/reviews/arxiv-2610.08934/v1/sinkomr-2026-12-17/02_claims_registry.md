# Phase 2: Claims registry

34 claims in six groups. Paper locations: "p. n" is the main text, "SI p. n" the supplementary information appended to the PDF. A claim is headline when the title, abstract or conclusion depends on it. Claims that only support a headline claim (for example the sharpening of the velocity step with field, D-01) are not headline.

## Group A: Samples and group-velocity measurement

### A-01
- **Text (verbatim):** "A 385 nm thick CrSBr crystal is placed on top of a 187 nm thick BSCCO flake that was exfoliated from a bulk underdoped sample with transition temperature Tc = 62 K."
- **Location:** p. 2, "Accelerated magnon propagation"; Fig. 1a, caption
- **Type:** observation
- **Tier:** 1, a sample description
- **Headline:** no
- **Evidence offered in the paper:** thicknesses "determined by atomic force microscopy" (p. 4); the Tc is asserted in the text and in the Fig. 1 caption, with no transport or magnetization data
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-20

### A-02
- **Text (verbatim):** "For each separation, the magnon wavepacket arrives earlier in the CrSBr/BSCCO heterostructure than in the bare CrSBr flake, suggesting an enhancement in magnon group velocity, vg arising from proximity to the superconductor."
- **Location:** p. 2; Fig. 1c, d, e
- **Type:** observation
- **Tier:** 1, an observation with a direct control
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, d (13 separations each) and 1e
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10, P-19

### A-03
- **Text (verbatim):** "The slope increases from 6.6±0.1 km/s measured in CrSBr alone to 8.6±0.2 km/s in CrSBr/BSCCO corresponding to a 30% enhancement."
- **Location:** p. 2; Fig. 1e
- **Type:** quantity
- **Tier:** 1, a velocity from a linear fit to 13 arrival times
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1e (arrival time of the maximum amplitude against separation)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17, P-24

### A-04
- **Text (verbatim):** "the group velocity averaged over the wavevector distribution of the wavepacket can be measured by the relation" … "where τmax is the arrival-time difference at which the envelope of C(τ, ∆s) reaches its maximum"
- **Location:** p. 2, Eqs. 1 and 2; SI Secs. 3 and 4, Figs. S2, S3
- **Type:** method
- **Tier:** 2, a new analysis whose accuracy needs a derivation and a bound
- **Headline:** no
- **Evidence offered in the paper:** SI Eqs. S96 to S121; Fig. S2a (validity bound) and S2b (ratio ⟨vg⟩/v_meas between 0.935 and 1.036)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-9, P-11, P-24

### A-05
- **Text (verbatim):** "enables optical excitation and detection of magnon wavepackets and precise determination of their group velocity"
- **Location:** Abstract 3; p. 2
- **Type:** method
- **Tier:** 1, a performance statement for the group-velocity measurement
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1e, 2d, 4a, c (scatter between neighbouring points); SI Fig. S2b
- **Depends on:** A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-23, P-24

### A-06
- **Text (verbatim):** "The strong spin-exciton coupling and long magnon coherence time in CrSBr enable localized optical excitation of spin wave packets and high-precision imaging of their propagation [1, 2]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, a result taken from the cited work
- **Headline:** no
- **Evidence offered in the paper:** cited to [1, 2]
- **References cited for it:** [1], [2]
- **Supplementary material:** not needed
- **Checklist items:** none

### A-07
- **Text (verbatim):** "Because excitation and detection are performed entirely through free-space optics, the method requires neither electrical contacts nor microwave structures."
- **Location:** p. 1
- **Type:** method
- **Tier:** 1, a description of the apparatus
- **Headline:** no
- **Evidence offered in the paper:** the setup in Figs. 1b and 2a and SI Sec. 6.1 (pump 520 nm, probe 700 nm, galvo scanning)
- **Supplementary material:** not needed
- **Checklist items:** none

## Group B: Superconducting origin of the velocity enhancement

### B-01
- **Text (verbatim):** "we find that the magnon group velocity is substantially enhanced below the superconducting transition"
- **Location:** Abstract 4; p. 3; Figs. 1e, 2d, 2e, f, 4a, c
- **Type:** observation
- **Tier:** 2, a new result within an established framework (spin waves above a superconductor)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2d (0.25 T, 10 to 83 K, heterostructure against bare flake), Fig. 2e, f (0.2 T), Fig. 4a, c
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-13, P-19, P-20

### B-02
- **Text (verbatim):** "⟨vg ⟩(T ) in CrSBr/BSCCO decreases with increasing T and converges to the bare CrSBr velocity at approximately 5 K above Tc"
- **Location:** p. 3; Fig. 2d
- **Type:** observation
- **Tier:** 1, a reading of one panel
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-18

### B-03
- **Text (verbatim):** "From this we conclude that the enhancement of ⟨vg ⟩ in the CrSBr/BSCCO heterostructure originates from superconductivity."
- **Location:** p. 3; Fig. 2d
- **Type:** interpretation
- **Tier:** 2, an interpretation needing a control and a correlation with Tc
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d (bare flake flat; heterostructure onset at Tc); Fig. 2e, f
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### B-04
- **Text (verbatim):** "there is no significant difference in ⟨vg ⟩(T ) in the two samples, excluding the possibility of coupling via Cooper pair tunneling"
- **Location:** p. 3; Fig. 2e, f
- **Type:** interpretation
- **Tier:** 2, a test of one mechanism by a spacer
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e, f; coherence length "≈ 1 nm [9]"; spacer thickness 10 nm
- **References cited for it:** [9]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-19, P-20

### B-05
- **Text (verbatim):** "Our measurements show that this interaction originates from the dynamical dipolar field carried by the propagating magnon wavepacket, which induces local Meissner screening currents in the underlying superconductor and thereby renormalizes the magnon dispersion [3]."
- **Location:** p. 1; p. 4; SI Sec. 1
- **Type:** interpretation
- **Tier:** 2, a mechanism taken from a precedent system and applied to a new one
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d to f (temperature dependence, hBN spacer); Eq. 3 and SI Sec. 1; Fig. 3
- **References cited for it:** [3]
- **Depends on:** B-03, B-04, C-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-25, P-26

### B-06
- **Text (verbatim):** "revealing that even an antiferromagnet with vanishing equilibrium net magnetization can strongly couple to Meissner screening"
- **Location:** p. 1; p. 3 to 4
- **Type:** interpretation
- **Tier:** 2, a claim of a coupling channel not assumed to exist
- **Headline:** no
- **Evidence offered in the paper:** the argument on p. 3 to 4 ("the relevant coupling is governed not by the static magnetization but by the dynamical magnetic field") and Eq. 3
- **Depends on:** B-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-26

## Group C: Dispersion model and extraction of the phase stiffness

### C-01
- **Text (verbatim):** "Quantifying this velocity enhancement allows the extraction of London penetration depth λL , and thus ρs ."
- **Location:** p. 1; Abstract 4 ("quantitatively encodes the phase stiffness through Meissner screening currents"); Eqs. 3 to 6; SI Secs. 5, 6
- **Type:** method
- **Tier:** 2, a new quantitative method resting on a model with one precedent
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 3, 4, 6; Fig. 3c; SI Figs. S2, S3; the worked example at 59 K (SI p. 24); no independent measurement of λL on this sample
- **References cited for it:** [3], [5], [23]
- **Depends on:** B-05, C-02, C-06
- **Supplementary material:** fully needed; available
- **Checklist items:** P-3, P-4, P-24, P-25, P-26

### C-02
- **Text (verbatim):** "incorporating this electromagnetic coupling into the" … "equation yields the dispersion relation"
- **Location:** p. 4, Eqs. 3 and 4; SI Secs. 1.1 to 1.4
- **Type:** model
- **Tier:** 2, a derivation extending a published one
- **Headline:** no
- **Evidence offered in the paper:** SI Secs. 1.1 to 1.4 (derivation), Eqs. S79 to S83, S129
- **References cited for it:** [3]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-26

### C-03
- **Text (verbatim):** "Near k = 0, the dispersion of the ω+ mode becomes increasingly steep as λL decreases, indicating that the group velocity enhancement observed in the CrSBr/BSCCO heterostructures reflects the emergence of superconducting order."
- **Location:** p. 5; Fig. 3c
- **Type:** model
- **Tier:** 1, a property of the dispersion as plotted
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### C-04
- **Text (verbatim):** "The simulations reproduce the key features of the experimental results shown in Figs. 1(f,g) with λL as the only free parameter."
- **Location:** p. 5; Fig. 3d, e against Fig. 1f, g
- **Type:** comparison
- **Tier:** 2, a model-data comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d, e (λL = 300 nm only) and Fig. 1f, g; no overlay or quantitative metric
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-18

### C-05
- **Text (verbatim):** "We emphasize that the conversion from measured ⟨vg ⟩ to λL and finally to ρs involves no adjustable parameters."
- **Location:** p. 5; p. 4 ("The only unknown parameter is the London penetration depth, λL"); SI Sec. 6.2
- **Type:** method
- **Tier:** 2, a statement about how the extraction is constrained
- **Headline:** no
- **Evidence offered in the paper:** inputs ω0, v0, L, h, d listed on p. 4 and SI p. 24; no uncertainties given
- **Depends on:** C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-11

### C-06
- **Text (verbatim):** "the two-dimensional phase stiffness associated with each layer is given in terms of the" … "by the relation [5, 23]"
- **Location:** p. 5, Eq. 6; SI Sec. 5, Eqs. S122 to S128
- **Type:** model
- **Tier:** 1, a standard relation between λL and the stiffness of a layer of thickness d
- **Headline:** no
- **Evidence offered in the paper:** SI Eqs. S122 to S128; d = 1.54 nm "spacing of individual BSCCO bilayers"
- **References cited for it:** [5], [23]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-17

### C-07
- **Text (verbatim):** "we first determine λL (T ) from ⟨vg ⟩(T ) using the magnon dispersion relation of the heterostructure (Eq. 3)"
- **Location:** p. 5; Fig. 4b, d
- **Type:** method
- **Tier:** 2, application of the model to the transition region and to a field-applied vortex state
- **Headline:** no
- **Evidence offered in the paper:** Eq. 3; SI Eq. S80 to S83 (σ1 enters as damping only); Fig. 4; no check of the model's conditions near Tc or in field
- **Depends on:** C-01, C-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4, P-25, P-26

### C-08
- **Text (verbatim):** "Since ⟨vg ⟩ is a single-valued function of ρs , the measured ⟨vg ⟩ = 7.62 km/s uniquely corresponds to ρs /kB = 54.5 K."
- **Location:** SI p. 25, Fig. S3c
- **Type:** quantity
- **Tier:** 1, a worked inversion of a monotonic curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3c
- **Depends on:** C-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-17

### C-09
- **Text (verbatim):** "Here we report a contactless, local, all-optical measurement of superconducting phase stiffness using propagating antiferromagnetic magnons as remote sensors."
- **Location:** Abstract 2; p. 1
- **Type:** method
- **Tier:** 2, a new probe
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1 to 4; SI Sec. 6.1. Whether the stiffness values are quantitatively right is judged in C-01 and not again here
- **Depends on:** C-01, A-07
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-24

## Group D: Parallel-field step and the universal jump

### D-01
- **Text (verbatim):** "As B∥ increases above ≈ 0.3 T, the group velocity evolves from a smooth to a step-like change near Tc ."
- **Location:** p. 5; Fig. 4a, c
- **Type:** observation
- **Tier:** 2, a field dependence that carries the "field-induced" claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (seven fields) and 4c (four fields); the curves are displaced vertically and the width of the step is not quantified
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21, P-22

### D-02
- **Text (verbatim):** "a smooth evolution of ρs (T ) at low fields sharpens with increasing field, reaching an abrupt jump with a relative width of ∆T /Tc ≈ 0.02"
- **Location:** p. 2; Fig. 4b, d
- **Type:** quantity
- **Tier:** 2, a width of a transition read from derived data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, d show ρs only for 0.3 to 0.4 T; no ρs is shown for lower fields and no step width is tabulated
- **Depends on:** D-01, C-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-22

### D-03
- **Text (verbatim):** "the magnitude of the step agrees with the universal jump predicted for a Berezinskii–Kosterlitz–Thouless (BKT) transition to within 10% [4–6]"
- **Location:** p. 2; p. 5 ("quite close to the universal value 2TBKT /π"); Conclusion p. 7 ("equal to 2Tc /π"); Fig. 4b, d
- **Type:** comparison
- **Tier:** 3, an absolute quantitative agreement used to identify a transition not established in bulk cuprates
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b, d, where the data cross the dashed line (2/π)T; no error bars
- **References cited for it:** [4], [5], [6]
- **Depends on:** C-01, C-07, C-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-12, P-21, P-27

### D-04
- **Text (verbatim):** "the jump in ρs (T ) is field-independent and quite close to the universal value 2TBKT /π as indicated by the intercept of the data with the dashed lines"
- **Location:** p. 5; Fig. 4b, d
- **Type:** observation
- **Tier:** 2, an observation about the field dependence of the step
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (0.30, 0.35, 0.40 T) and 4d (0.30, 0.40 T)
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-21, P-22, P-23

### D-05
- **Text (verbatim):** "As shown in Fig. 4c, this crossover is reproduced in the heterostructure with the hBN spacer."
- **Location:** p. 5; Fig. 4c, d
- **Type:** observation
- **Tier:** 2, a replication on a second device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, d
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20

## Group E: Interpretation as a parallel-field-induced BKT transition

### E-01
- **Text (verbatim):** "This observation demonstrates a long-standing theoretical prediction [7]: a" … "BKT transition in bulk cuprates."
- **Location:** p. 2; Abstract 5; Fig. 4 title; Conclusion p. 7
- **Type:** interpretation
- **Tier:** 3, would settle a contested prediction about bulk layered superconductors
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; the Josephson-vortex argument on p. 5 to 7; Eq. 7
- **References cited for it:** [7], [9], [21], [22]
- **Depends on:** D-01, D-03, D-04, D-05, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-14, P-27, P-28

### E-02
- **Text (verbatim):** "With γ ≈ 700 for underdoped BSCCO [9, 25], we obtain B ∗ ≈ 0.2 T, in reasonable agreement with the experimentally observed" … "crossover field."
- **Location:** p. 5, Eq. 7
- **Type:** comparison
- **Tier:** 2, a number taken from citations and compared with the data
- **Headline:** no
- **Evidence offered in the paper:** Eq. 7, Fig. 4a, c; no measurement of γ for this crystal
- **References cited for it:** [7], [9], [25]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-28

### E-03
- **Text (verbatim):** "A route to recovering the underlying two-dimensional physics was proposed by Efetov, who predicted that a magnetic field applied parallel to the superconducting layers could suppress interlayer phase coherence [7]."
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1, a statement of what a cited work predicted
- **Headline:** no
- **Evidence offered in the paper:** cited to [7]
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** none

### E-04
- **Text (verbatim):** "subsequent theoretical studies have not reached a consensus on this scenario, and whether a parallel magnetic field can truly drive a BKT transition in layered superconductors, such as the cuprates, remains an open question [9, 21, 22]"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 1, a statement of the state of the theory
- **Headline:** no
- **Evidence offered in the paper:** cited to [9], [21], [22]
- **References cited for it:** [9], [21], [22]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### E-05
- **Text (verbatim):** "In the solid phase the string energy is a linear function of" … "length and the pair is confined, while in the liquid phase the interaction becomes logarithmic, leading to BKT behavior."
- **Location:** p. 6 to 7; Fig. 4e, f
- **Type:** citation
- **Tier:** 2, a theoretical mechanism taken from a cited work
- **Headline:** no
- **Evidence offered in the paper:** cited to [22] in the preceding sentence
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-28

## Group F: Significance

### F-01
- **Text (verbatim):** "Our work establishes propagating magnons as local probes of superconducting electrodynamics and phase-coherent phenomena in low-dimensional quantum materials."
- **Location:** Abstract 6; Conclusion p. 7
- **Type:** significance
- **Tier:** 2, a claim of general utility of a probe from one material pair
- **Headline:** yes
- **Evidence offered in the paper:** the CrSBr/BSCCO data of Figs. 1 to 4 only
- **Depends on:** C-01, C-09
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### F-02
- **Text (verbatim):** "remains broadly accessible across temperature and magnetic field while providing dynamical information unavailable in static standing-wave measurements."
- **Location:** p. 1 to 2
- **Type:** significance
- **Tier:** 1, a statement about what the method offers
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; the paper extracts only the real part of the response (λL) and does not show the damping
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1a: "Phase stiffness governs macroscopic quantum coherence…" | background of the field, no claim of this work |
| Abstract 1b: "However quantitative and spatially resolved measurements remain challenging." | F-01 |
| Abstract 2: "Here we report a contactless, local, all-optical measurement…" | C-09, C-01, A-07 |
| Abstract 3: "In CrSBr, strong exciton–magnon coupling enables optical excitation…" | A-05, A-06 |
| Abstract 4: "When CrSBr is interfaced with underdoped Bi2Sr2CaCu2O8+δ, we find…" | B-01, B-03, C-01 |
| Abstract 5: "Using this capability, we identify a parallel-field-induced…" | D-03, E-01 |
| Abstract 6: "Our work establishes propagating magnons as local probes…" | F-01 |
| Conclusion 1: "In summary, we have shown that the propagation of antiferromagnetic magnon wavepackets is a highly sensitive local probe…" | C-01, F-01 |
| Conclusion 2: "Demonstrating this with a CrSBr/BSCCO hybrid structure, we observed a pronounced enhancement…" | A-03, B-01 |
| Conclusion 3: "Under an in-plane magnetic field, vg exhibits a sharp step at Tc…" | D-01, D-03, E-01 |
| Conclusion 4: "This work establishes magnon transport as a powerful, non-invasive probe…" | F-01, A-07 |
| Conclusion 5: "The ability to access phase stiffness through magnon propagation opens new opportunities…" | F-01 (a prospect; no separate result) |
| p. 1: "Our measurements show that this interaction originates from the dynamical dipolar field…" | B-05, B-06 |
| p. 2: "We then use this capability to track how superconducting phase coherence evolves…" | D-01, D-02, D-03 |
| p. 3: "To distinguish these two possibilities, we prepared a sample with a 10-nm-thick hexagonal BN…" | B-04 |
| p. 5: "To compare the height of the step to the BKT prediction, we first determine λL (T )…" | C-07, C-06, C-05 |
| p. 5: "Next, we consider whether the observation of the universal superfluid stiffness jump is consistent with…" | E-02, E-03 |
| p. 5 to 7: "Blatter, Ivlev, and Rhyner [22], who described the onset of decoupling…" | E-05 |

## Reading list for Phase 4

High priority in Phase 1 and the main outside support for a headline or tier-3 claim:

- [3] Borst et al. (C-01, B-05, C-02): the precedent for the coupling and the method.
- [25] Colson et al. (E-02): source of γ ≈ 700.
- [21] Korshunov and Larkin (E-01, E-04): the counter-position on layer decoupling.
- [22] Blatter, Ivlev and Rhyner (E-01, E-04, E-05): the cited mechanism.
- [5] Beasley, Mooij and Orlando (D-03, C-06): the jump in superconductors and the stiffness relation.
- [7] Efetov (E-01, E-03): the prediction itself.
- [9] Blatter et al., RMP (B-04, E-02, E-04): source of ξ and γ.
- [4] Nelson and Kosterlitz (D-03): the universal jump.
