# Phase 2: Claims registry

## Group A: Samples and set-up

### A-01
- **Text (verbatim):** "The thickness of Device 1 is approximately 10 nm."
- **Location:** II, p. 3
- **Type:** method
- **Tier:** 1, routine estimate
- **Headline:** no
- **Evidence offered in the paper:** AFM calibration on SiO2/Si, optical contrast
- **Supplementary material:** not needed
- **Checklist items:** P-4

### A-02
- **Text (verbatim):** "Notably, the critical current trace (0-p,0-n) coincides with their return trace (p-0, n-0)"
- **Location:** II, p. 3
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1D
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-03
- **Text (verbatim):** "indicating that the impact of thermal and capacitance effects [31,33] is negligible during the test"
- **Location:** II, p. 3
- **Type:** interpretation
- **Tier:** 2, excludes an artefact
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1D
- **References cited for it:** [31], [33]
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-14

## Group B: Zero-field diode effect in Device 1

### B-01
- **Text (verbatim):** "The superconducting diode efficiency, defined as 𝜂𝜂 = (𝐼𝐼𝑐𝑐+ − |𝐼𝐼𝑐𝑐− |)/(𝐼𝐼𝑐𝑐+ + |𝐼𝐼𝑐𝑐− |) , reaches 4.9%"
- **Location:** II, p. 3
- **Type:** quantity
- **Tier:** 2, new result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1D
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### B-02
- **Text (verbatim):** "Device 1 exhibited stable rectification over 100 cycles (1 hour), confirming the robustness of the SDE device under high pressure"
- **Location:** II, p. 3
- **Type:** quantity
- **Tier:** 2, device performance
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1E
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-10

### B-03
- **Text (verbatim):** "Half-wave rectification measured at 1.8 K and 11.0 GPa under zero magnetic field."
- **Location:** Fig. 1E caption, p. 3
- **Type:** observation
- **Tier:** 2, demonstration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1E
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group C: Pressure and thermal-cycle evolution

### C-01
- **Text (verbatim):** "At the initial pressure of 2.2 GPa, the 0-p (positive current sweep) and 0-n (negative current sweep) V-I traces overlap, but exhibit a two-step voltage climb"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2A
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-02
- **Text (verbatim):** "likely due to the incomplete electric contact between the sample and electrodes at low pressure"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 1, explanatory aside
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-03
- **Text (verbatim):** "Upon pressurization to 6.3 GPa, the V-I curves for the 0-p and 0-n sweeps start to diverge, with Ic+>|Ic-|"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 2, onset underlies 'pressure-induced'
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2A, S2
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-5, P-9, P-15

### C-04
- **Text (verbatim):** "the forward diode polarity remains robustly preserved across all pressures"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 2, robustness of sign
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2A
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-05
- **Text (verbatim):** "which suggests that some kinds of implicit mechanism lock the direction of SDE"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2A
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-06
- **Text (verbatim):** "the diode efficiency η and the asymmetric current ΔIc exhibits no monotonic dependence on pressure"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2A
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-07
- **Text (verbatim):** "Fig. 2B shows the diode polarity remained unchanged as DAC flipped 180o in cryostat, ruling out residual magnetic flux in the cryostat as the origin of the SDE"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, control
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2B, S3
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6

### C-08
- **Text (verbatim):** "Strikingly, the SDE vanished entirely at this stabilized pressure"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 2, null result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2C
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16

### C-09
- **Text (verbatim):** "no SDE could be reinstated even under an external magnetic field (Fig. S4)"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 2, null result
- **Headline:** no
- **Evidence offered in the paper:** Fig. S4
- **Depends on:** C-08
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2

### C-10
- **Text (verbatim):** "This disappearance of SDE at 9.5 GPa highlights a fundamental distinction between the underlying mechanisms of applying pressure and magnetochiral anisotropy."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2C
- **References cited for it:** [10]
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-11
- **Text (verbatim):** "when the stabilized pressure was manually increased to 10.5 GPa, the SDE re-emerged (Fig. 2C), suggesting that the restoration of SDE could be correlated with the re-introduction of stress"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2C
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

## Group D: Temperature and field dependence

### D-01
- **Text (verbatim):** "In the SDE regime, both Ic and the dV/dI peaks exhibit pronounced asymmetry, with values significantly enhanced on the positive current side."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3A
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-02
- **Text (verbatim):** "Ic follows the conventional BCS temperature dependence (Fig. 3B) [52]"
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 1, conventional behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3B
- **References cited for it:** [52]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-03
- **Text (verbatim):** "Ic, ΔIc, and η all decrease to zero as temperature approaches to Tc"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, expected behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3B
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-04
- **Text (verbatim):** "Temperature dependence of the critical current Ic, the asymmetric critical current ΔIc (ΔIc=Ic+-|Ic-|) and SDE efficiency η at 7.6 GPa."
- **Location:** Fig. 3B caption, p. 4
- **Type:** quantity
- **Tier:** 2, reported values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3B
- **Supplementary material:** partly needed; S5 not available
- **Checklist items:** P-3, P-9, P-11

### D-05
- **Text (verbatim):** "Both the Ic+ and |Ic-| (defined by the position of differential resistance peak) decrease monotonically with increasing the applied magnetic field (Fig. 3C)."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 1, expected behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3C
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-06
- **Text (verbatim):** "the forward diode polarity (Ic+>|Ic-|) remains robust across all fields"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, sign robustness
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3C, D
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-07
- **Text (verbatim):** "The asymmetric critical current (ΔIc) peaks at zero field but diminishes rapidly with applied magnetic fields"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, field dependence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3D
- **Supplementary material:** not needed
- **Checklist items:** P-3

### D-08
- **Text (verbatim):** "upon applying an out-of-plane magnetic field (B), the SDE exhibits even-in-B behavior"
- **Location:** abstract, p. 2
- **Type:** observation
- **Tier:** 3, contrary to the usual odd-in-field diode
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3D
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-13

### D-09
- **Text (verbatim):** "exhibiting a symmetric field dependence (Fig. 3D) which contradicts the field-induced SDE in NbSe2 film [10]"
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 2, comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3D
- **References cited for it:** [10]
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-10
- **Text (verbatim):** "The SDE vanishes entirely above 1000 Oe, which is far below the upper critical field"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, field range
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3D
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-11
- **Text (verbatim):** "ΔIc reversing sign at both ±1000 Oe (Fig. 3D) which may ascribe to the formation of finite cooper pair momentum [15]"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3D
- **References cited for it:** [15]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

## Group E: Artefact tests and reproducibility

### E-01
- **Text (verbatim):** "the SDE polarity reversed upon circuit inversion (Fig. S10)"
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, key control
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-6

### E-02
- **Text (verbatim):** "confirming that the SDE originates from the intrinsic properties of the NbSe2 flake, instead of external measurement asymmetry"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, intrinsic origin underlies the paper
- **Headline:** yes
- **Evidence offered in the paper:** Fig. S10
- **Depends on:** E-01
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-6, P-14

### E-03
- **Text (verbatim):** "Repeated experiments across multiple devices (Figs. S6-S10) further validate that the pressure-induced SDE is an intrinsic effect in NbSe2 flakes."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, reproducibility of the headline
- **Headline:** yes
- **Evidence offered in the paper:** Figs. S6-S10
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-11

## Group F: Symmetry breaking and SHG

### F-01
- **Text (verbatim):** "NbSe2 has a centrosymmetric structure that preserves IS. This implies that applying pressure to NbSe2 thin films must induce IS breaking."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, structural statement
- **Headline:** no
- **Evidence offered in the paper:** assumes intrinsic SDE
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-5

### F-02
- **Text (verbatim):** "We show that pressure alone breaks the IS, as confirmed by the second harmonic generation."
- **Location:** abstract, p. 2
- **Type:** interpretation
- **Tier:** 2, new structural effect
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4A, S11
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-5, P-17

### F-03
- **Text (verbatim):** "It is almost negligible under low pressures. However, as pressure increases to 5.7 GPa, a discernible SHG signal emerged."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, onset
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2

### F-04
- **Text (verbatim):** "The SHG intensity peaks along the crystallographic armchair direction, with a secondary maximum at approximately 60o deviation."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, pattern
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4A
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "the critical pressure for the emergence of the SHG and its pattern is highly related to the sample’s thickness based on analysis from the literature in the Supplemental Material [51]"
- **Location:** p. 5
- **Type:** citation
- **Tier:** 2, imported
- **Headline:** no
- **Evidence offered in the paper:** SI
- **References cited for it:** [51]
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2

### F-06
- **Text (verbatim):** "Above 20 GPa, the SHG signal was suppressed and vanished."
- **Location:** p. 5
- **Type:** observation
- **Tier:** 2, observation
- **Headline:** no
- **Evidence offered in the paper:** asserted; no figure in main text
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2

### F-07
- **Text (verbatim):** "the pressure-induced SHG in NbSe2 flake is not local but can be detected across the surface of uniform samples, indicating that IS breaking is not a random phenomenon"
- **Location:** pp. 5-6
- **Type:** observation
- **Tier:** 2, homogeneity
- **Headline:** no
- **Evidence offered in the paper:** no figure cited
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-08
- **Text (verbatim):** "with plausible mechanisms including inter-layer sliding and in-plane bonding stretching (Fig. 4B and C)"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** schematics
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-09
- **Text (verbatim):** "The simulation fits well with the experimental results (Fig. 4A)."
- **Location:** p. 6
- **Type:** model
- **Tier:** 2, model fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4A, SI
- **References cited for it:** [47], [48]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-7

### F-10
- **Text (verbatim):** "the dominant SHG signals observed along the armchair direction indicate a net pressure-induced electric polarization"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 3, asserts a new polar state
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4A
- **References cited for it:** [19]
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-11
- **Text (verbatim):** "the supercurrent direction in our devices (Fig. S12) is found to be almost parallel to the electric polarization direction, strongly supporting an intrinsic correlation between the SDE and electric polarization"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 3, links polarization to the diode
- **Headline:** no
- **Evidence offered in the paper:** Fig. S12
- **Depends on:** F-10
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-2, P-17

## Group G: Time-reversal symmetry and theory

### G-01
- **Text (verbatim):** "the SDE exhibits even-in-B behavior, implying the absence of explicit TRS breaking"
- **Location:** abstract, p. 2
- **Type:** interpretation
- **Tier:** 3, inference about a fundamental symmetry
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3D
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### G-02
- **Text (verbatim):** "demonstrates that a magnetic-field-free SDE can emerge without explicitly breaking TRS"
- **Location:** abstract, p. 2
- **Type:** significance
- **Tier:** 3, claims a diode outside the usual symmetry requirements
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3
- **References cited for it:** [19], [22], [23], [32], [37]
- **Depends on:** G-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

### G-03
- **Text (verbatim):** "This finding challenges the prevailing theoretical paradigm"
- **Location:** abstract, p. 2
- **Type:** significance
- **Tier:** 3, claims to change accepted understanding
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3
- **References cited for it:** [8], [15], [16], [17]
- **Depends on:** G-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-04
- **Text (verbatim):** "At q=0, the q3 term induced asymmetry of 𝑓𝑓�∆𝒒𝒒 � imposes different energy costs for Cooper pairs moving in opposite directions, directly yielding distinct critical supercurrents Ic+ and Ic-."
- **Location:** p. 6
- **Type:** model
- **Tier:** 2, phenomenological model
- **Headline:** no
- **Evidence offered in the paper:** verbal; no equation
- **Supplementary material:** partly needed
- **Checklist items:** P-7

### G-05
- **Text (verbatim):** "This phenomenological Landau Ginzburg model provides a basic mechanism for the magnetic field-free SDE observed in pressurized NbSe2 flakes"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, proposed mechanism
- **Headline:** no
- **Evidence offered in the paper:** no comparison with data
- **Depends on:** G-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### G-06
- **Text (verbatim):** "we expect that this asymmetric 𝑓𝑓�∆𝒒𝒒 � at q=0 is generally applicable to quasi-two-dimensional superconductors with an in-plane polar axis"
- **Location:** p. 6
- **Type:** model
- **Tier:** 2, generalisation
- **Headline:** no
- **Evidence offered in the paper:** symmetry argument
- **References cited for it:** [54]
- **Depends on:** G-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-07
- **Text (verbatim):** "symmetry constraints on 𝑓𝑓�∆𝒒𝒒 � require the coupling coefficient of the q3 term to reverse sign under time reversal"
- **Location:** p. 6
- **Type:** model
- **Tier:** 2, symmetry argument
- **Headline:** no
- **Evidence offered in the paper:** symmetry
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-08
- **Text (verbatim):** "it is possible that after applying pressure, an in-plane magnetic order spontaneously arises from our NbSe2 flakes"
- **Location:** p. 6
- **Type:** interpretation
- **Tier:** 2, speculative state
- **Headline:** no
- **Evidence offered in the paper:** none
- **References cited for it:** [58], [59]
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group H: Framing and significance

### H-01
- **Text (verbatim):** "we report a pressure-induced magnetic-field-free SDE in NbSe2 flakes without any heterostructures"
- **Location:** abstract, p. 2
- **Type:** observation
- **Tier:** 3, new effect in a well-studied material
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3
- **Depends on:** B-01, C-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-11, P-16

### H-02
- **Text (verbatim):** "the second category was reported in van der Waals Josephson junctions [23,32], strained PbTaSe2 [19], high-Tc cuprates [22] and layered FeSe [37] with no direct evidence of TRS breaking"
- **Location:** I, p. 2
- **Type:** citation
- **Tier:** 1, literature summary
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [19], [22], [23], [32], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### H-03
- **Text (verbatim):** "our work establishes pressure engineering as a powerful tool for inducing nonreciprocal superconductivity and designing versatile, magnetic-field-free superconducting devices"
- **Location:** abstract, p. 2
- **Type:** significance
- **Tier:** 2, application claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-3
- **Depends on:** H-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The superconducting diode effect (SDE)…" | definition; none needed |
| Abstract 2: "It is widely believed…" | background; G-03 |
| Abstract 3: "Here, we report…" | H-01 |
| Abstract 4: "We show that pressure alone…" | F-02 |
| Abstract 5: "Crucially, upon applying…" | D-08, G-01 |
| Abstract 6: "This finding challenges…" | G-02, G-03 |
| Abstract 7: "Thereby, our work…" | H-03 |
| Conclusion 1: "Our discovery of pressure-induced SDE…" | H-01, D-08, G-03 |
| Conclusion 2: "Future studies…" | outlook; none needed |
| Conclusion 3: "By bridging…" | H-03 |

## Reading list

Refs 8, 10, 19, 37, 52, 58, 51, 23.
