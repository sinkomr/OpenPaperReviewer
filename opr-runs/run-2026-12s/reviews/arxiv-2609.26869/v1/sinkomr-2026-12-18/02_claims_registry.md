# Phase 2: Claims registry

Standard review; no user concerns. Claims are quoted from the PDF text. Supplementary material was not supplied (see `00_extraction.md`, section 5). Claim groups follow the paper's logic: samples and setup (A), polarised neutron results (B), unpolarised results and the Ising question (C), the microscopic model (D), emergent O(2) symmetry and criticality (E), implications for pairing (F).

Decisions on the headline flag. E-01 (the quantum-critical suggestion) is not marked headline: the title and the neutron result do not depend on it, the pairing analysis uses O(2) symmetry as an input whatever its origin (Eq. 26), and the paper words it as "We suggest … could". D-01 to D-03 (calculated exchange hierarchy) and E-02/E-03 are substantial model results but not headline. This refines the map in `00_extraction.md` (items H-6, H-8 and H-10 there are the claims D-01 to D-03, E-01 and E-02 here).

## Group A: Samples, instruments and context

### A-01
- **Text (verbatim):** "We co-aligned 27 pieces (total mass 0.9 g) of single crystals on oxygen-free Cu plates using an X-ray Laue machine to check the orientation of each single crystal"
- **Location:** Sec. 6.2, p. 14
- **Type:** method
- **Tier:** 1, routine sample mounting
- **Headline:** no
- **Evidence offered in the paper:** stated, no figure
- **References cited for it:** [25]
- **Supplementary material:** not needed
- **Checklist items:** P-19

### A-02
- **Text (verbatim):** "Around 111 pieces samples are co-aligned within the [0, K, 0] × [0, 0, L] plane on oxygen-free Cu plates using an X-ray Laue machine to check the orientation of each single crystal."
- **Location:** Sec. 6.3, p. 14; Fig. S1a (not supplied)
- **Type:** method
- **Tier:** 1, routine sample mounting
- **Headline:** no
- **Evidence offered in the paper:** stated; the alignment photograph is "the supplementary Fig. S1a" (p. 4)
- **Supplementary material:** partly needed, not available (Fig. S1a)
- **Checklist items:** P-19

### A-03
- **Text (verbatim):** "Nevertheless, we can conclusively solve Mx,y,z without the need to measure the NC, NSI, BG separately."
- **Location:** Sec. 3, p. 5
- **Type:** method
- **Tier:** 2, a claim about how well the analysis performs
- **Headline:** no
- **Evidence offered in the paper:** the argument on p. 5 that raw σx^SF > σy^SF ≈ σz^SF suffices; Fig. 3d–f; details "see supplementary material"
- **References cited for it:** [3], [12], [13], [28]
- **Supplementary material:** partly needed, not available (NSF data, polarisation correction)
- **Checklist items:** P-5, P-8, P-9, P-23

### A-04
- **Text (verbatim):** "the large directional anisotropy along the lattice a, b, c directions in magnetic susceptibility, upper critical fields, and Knight shift suggests spin-triplet Cooper pairing"
- **Location:** Abstract; Sec. 1, p. 2
- **Type:** citation
- **Tier:** 1, widely held motivation
- **Headline:** no
- **Evidence offered in the paper:** asserted with citations
- **References cited for it:** [19], [20], [21]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Polarised neutron results

### B-01
- **Text (verbatim):** "since σySF ≈ σzSF at Q = (0, 0.577, 0), spin fluctuations within the ac plane are isotropic without the need for any data manipulation"
- **Location:** Sec. 3, p. 5; Fig. 3d–f
- **Type:** interpretation
- **Tier:** 2, a new result within the standard polarisation-analysis framework
- **Headline:** no
- **Evidence offered in the paper:** raw σy^SF and σz^SF at l = 0 in Fig. 3d–f
- **References cited for it:** [3], [12], [13], [28]
- **Supplementary material:** partly needed, not available (NSF channels, polarisation correction)
- **Checklist items:** P-3, P-5, P-9, P-23

### B-02
- **Text (verbatim):** "antiferromagnetic (AFM) spin fluctuations at the Y point are highly isotropic within the ac-plane"
- **Location:** Abstract; p. 2 ("Ma ≈ Mc"); p. 5; Fig. 3c, g–i; Conclusion p. 13
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c, d–i at E = 1.0, 1.6 (text: 1.8) and 2.8 meV, T = 70 mK
- **References cited for it:** [3], [12], [13], [28]
- **Depends on:** B-01
- **Supplementary material:** partly needed, not available (raw NSF data, BG estimate, decomposition)
- **Checklist items:** P-3, P-4, P-15, P-20, P-23

### B-03
- **Text (verbatim):** "have no observable magnitude along the b-axis"
- **Location:** Abstract ("but have no observable magnitude along the b-axis"); p. 5; Fig. 3c, g–i; Conclusion p. 13 ("negligible component along the b-direction")
- **Type:** observation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** M_y(l) falling to zero at l = 3 (Fig. 3g–i); M_b values in Fig. 3c within error bars of zero
- **References cited for it:** [13]
- **Depends on:** B-01
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-4, P-6, P-20, P-24

### B-04
- **Text (verbatim):** "This conclusion is robust for all measured energies"
- **Location:** Sec. 3, p. 5; Fig. 3c–i
- **Type:** observation
- **Tier:** 1, a consistency statement over three energies
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d–i at 1.0, 1.6 and 2.8 meV
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-22

### B-05
- **Text (verbatim):** "is true below and above Tc (See supplementary information)"
- **Location:** Sec. 3, p. 5; also p. 18 ("The INS data strongly support this above and below Tc")
- **Type:** observation
- **Tier:** 2, the temperature comparison is what links the result to superconductivity
- **Headline:** no
- **Evidence offered in the paper:** "supplementary information", not supplied; Fig. 3 is at 70 mK only
- **Depends on:** B-02, B-03
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-1, P-27

### B-06
- **Text (verbatim):** "As l goes from 0 to 3, My changes with the magnetic form factor, but Mz gradually diminishes to 0"
- **Location:** Sec. 3, p. 6; Fig. 3g–i
- **Type:** observation
- **Tier:** 1, a description of a plotted result
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3g–i
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-07
- **Text (verbatim):** "The b-axis, therefore, is a hard axis for magnetic fluctuations."
- **Location:** Sec. 3, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c; Eq. 4 and Fig. 4g (dimer susceptibility along b quenched at T → 0)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-20

## Group C: Unpolarised neutron results and the Ising question

### C-01
- **Text (verbatim):** "Along the b-axis, the dispersion is almost vertical (Fig. 2c), indicating a strong coupling along the b-axis."
- **Location:** Sec. 2, p. 3; Fig. 2c
- **Type:** interpretation
- **Tier:** 1, consistent with earlier maps
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **References cited for it:** [27]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-02
- **Text (verbatim):** "Along the c-axis, the excitations are broad and diffusive (Fig. 2d)."
- **Location:** Sec. 2, p. 3; Fig. 2d
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d
- **Supplementary material:** not needed
- **Checklist items:** P-17

### C-03
- **Text (verbatim):** "Using the Ising-type magnetism structure and comparing the simulation among the assumptions of magnetic static moments parallel to the a-axis, b-axis, or c-axis, it was found that the a-axis static magnetism fits the INS data best"
- **Location:** Sec. 2, p. 3
- **Type:** citation
- **Tier:** 1, a statement taken from another work
- **Headline:** no
- **Evidence offered in the paper:** cites [23]
- **References cited for it:** [23]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-04
- **Text (verbatim):** "We believe the ac-plane magnetic fluctuation fits it best."
- **Location:** Sec. 2, p. 3; Fig. 2g, Sec. 6.4
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g (E = 2.8 meV, 70 mK and 2.35 K); "The fitting of other models can be found in the supplementary material"
- **References cited for it:** [23]
- **Depends on:** C-03
- **Supplementary material:** partly needed, not available (fits of other models)
- **Checklist items:** P-25, P-26, P-8

### C-05
- **Text (verbatim):** "The good agreement with the magnetic form factor of the dimer F 2 (Q) (see Sec. 6.5 for further details) confirms the picture in which the 5 f2 -moments sitting on the two uranium ions making up the dimer respond in unison because of the strong FM interaction between them."
- **Location:** Sec. 4.6, p. 10; Fig. 2g, Fig. 3g–i, Eq. 13
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2g, Fig. 3g–i
- **References cited for it:** [23]
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-06
- **Text (verbatim):** "Our results rule out the assumed Ising anisotropy"
- **Location:** Abstract; p. 2 ("rule out a-axis Ising antiferromagnetism as an origin of the possible spin-triplet superconductivity"); p. 13
- **Type:** interpretation
- **Tier:** 2, overturns an earlier working assumption within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c (M_c ≈ M_a), Fig. 2g
- **References cited for it:** [23], [25]
- **Depends on:** B-02, C-04
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-7, P-12, P-26

## Group D: Microscopic model

### D-01
- **Text (verbatim):** "by far the strongest, FM intra-dimer interaction between nearest neighbours along c"
- **Location:** Abstract; Sec. 4.4, p. 8; Fig. 4e
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e; Sec. 4.3 ("more than an order of magnitude for some parameters"); Eqs. 15–21
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-29

### D-02
- **Text (verbatim):** "maxima close to the Y and T points of the Brillouin zone, mediated by 5py and 6d3z2 −r2 orbitals respectively"
- **Location:** Abstract; Sec. 4.4, p. 8; Fig. 4a–d
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a–d; the maximum is at k ≈ 0.48 (Fig. 4c–e caption: "maximum in the exchange" at (0, 0.48, 0)); the T-point panel uses J1d ρ = 1 "to capture the T-point resonance"
- **References cited for it:** [41], [40]
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-29

### D-03
- **Text (verbatim):** "magnetically decoupled ab-planes"
- **Location:** Abstract; Fig. 1a; Sec. 4.4, p. 9; Fig. 4e
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4e; Fig. 2d (broad c-axis scattering)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-04
- **Text (verbatim):** "We capture the experimental observations within a microscopic framework that encompasses the dual nature of uranium’s 5 f electrons."
- **Location:** Abstract; Sec. 5, p. 13 ("We have been able to capture the main features of INS data within a single theoretical framework")
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2b, e, f and 4; Eq. 8; Secs. 4.2–4.6
- **References cited for it:** [41], [42], [34], [35]
- **Depends on:** D-01, D-02, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-13, P-28

### D-05
- **Text (verbatim):** "We find that anisotropy and strong dimerization of the moments can lead to gapped excitations. In combination with Landau damping, these can produce an overdamped response that is observed in the vicinity of the Y point."
- **Location:** Abstract; Sec. 4.6, p. 10; Eq. 8; Fig. 2e, f
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 7–8, 22–24; Fig. 2e, f
- **References cited for it:** [43]
- **Supplementary material:** not needed
- **Checklist items:** P-28

### D-06
- **Text (verbatim):** "The theoretical dispersion ωmax (Q) is plotted in Fig. 2b and the corresponding maximum intensity in Fig. 2e, again showing excellent agreement with experimental data."
- **Location:** Sec. 4.6, p. 10; Fig. 2b, e
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b, e; caption: "The fits are performed independently for each wave vector."
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-28

### D-07
- **Text (verbatim):** "Since the hopping parameters are independently set by fits to quantum oscillation measurements, our microscopic theory has only two tunable dimensionless parameters"
- **Location:** Sec. 4.3, p. 7; Abstract ("fitted independently to quantum oscillations data")
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Sec. 6.5 ("exactly the same parameters" as Ref. 41, with the f-electrons treated differently)
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-29

## Group E: Emergent O(2) symmetry and criticality

### E-01
- **Text (verbatim):** "We suggest that enhancement of the response and its observed near O(2) symmetry could both be driven by proximity of the localized moments to a quantum critical point where the dimer excitation gap closes and gives place to incommensurate helical order."
- **Location:** Abstract; Secs. 4.5, 4.7, pp. 9–11; Eq. 9; Sec. 5
- **Type:** interpretation
- **Tier:** 3, a proposed mechanism for the main observation that would add a new phase-transition picture
- **Headline:** no (see the decisions above)
- **Evidence offered in the paper:** Eqs. 6–9 and the criterion δ_c > (4/π)√(t/J_yy); the estimates t ≈ 0.16 meV, Δ1 ≈ 5.5 meV; Knight-shift relocalisation [33]
- **References cited for it:** [33], [42], [44], [45], [46], [47]
- **Depends on:** B-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-29

### E-02
- **Text (verbatim):** "The low-temperature anisotropy between a and c, parametrised by t, is more than 30 times smaller than the out-of-plane anisotropy, parametrised by ∆1 , in agreement with INS data"
- **Location:** Sec. 4.7, p. 11; Sec. 5 (iii)
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** the values Δ1 ≈ 42.5 mol/emu and t ≈ 1.25 mol/emu from Refs. 42 and 48
- **References cited for it:** [42], [48]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16

### E-03
- **Text (verbatim):** "≈ 42.5 mol/emu ∼ 5.5meV and t = … ≈ 1.25 mol/emu ∼ 0.16 meV in the low-temperature limit, where we have assumed an underlying spin-1/2 magnetic moment of 2µB to estimate the corresponding energies."
- **Location:** Sec. 4.7, p. 11
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** a stated conversion; the inputs are in Refs. 42 and 48
- **References cited for it:** [42], [48]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-14, P-16

## Group F: Implications for superconducting pairing

### F-01
- **Text (verbatim):** "AFM exchange, e.g., between the uranium ladders, is no longer pair forming in the triplet channel"
- **Location:** Abstract; Sec. 4.8, p. 12; Fig. 1f; Table 1; Sec. 5
- **Type:** model
- **Tier:** 3, changes the accepted pairing-glue picture
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 12; Table 1 (B1u sin k_y b entry ∝ J_b δ/4 → 0 at δ = 0); Eqs. 30–35
- **References cited for it:** [52]
- **Depends on:** B-02, B-03, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13, P-30

### F-02
- **Text (verbatim):** "the d vector along b is strongly favoured"
- **Location:** Abstract ("AFM exchange … and the d vector along b is strongly favoured"); Sec. 4.8, p. 12; Sec. 5; Sec. 6.5.2
- **Type:** interpretation
- **Tier:** 3, bears directly on the spin-triplet identification
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 31 and Table 1; Fig. 4j; Eqs. 36–38 and the discussion of 14.6 T (p. 19); Sec. 6.5.3
- **References cited for it:** [21], [49], [50], [57]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-14, P-30

### F-03
- **Text (verbatim):** "Analysis of the linearized gap equation for a nearest-neighbour pairing interaction favours the B1u triplet with a dominant d-vector component along b, although the possibility of spin singlet pairing cannot be ruled out."
- **Location:** Abstract; Sec. 4.8, pp. 12–13; Fig. 4j; Sec. 6.5, pp. 18–19
- **Type:** model
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4j; Eqs. 32–34
- **References cited for it:** [41], [52], [54]
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-28, P-30

### F-04
- **Text (verbatim):** "Our results revise the current microscopic picture of UTe2 ’s superconductivity."
- **Location:** Sec. 5, p. 13
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Secs. 3–4
- **Depends on:** C-06, F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Superconducting UTe2, which has an orthorhombic crystal structure…" | A-04 |
| Abstract 2: "If spin fluctuations bind the Cooper pair…" | (motivation; no claim) |
| Abstract 3: "Here we use polarised and unpolarised inelastic neutron scattering…" | B-01, B-02, B-03, A-03 |
| Abstract 4: "Our results rule out the assumed Ising anisotropy…" | C-06, F-01 |
| Abstract 5: "AFM exchange, e.g., between the uranium ladders…" | F-01, F-02 |
| Abstract 6: "We capture the experimental observations…" | D-04 |
| Abstract 7: "We include both itinerant and localized 5f-moments…" | D-07 |
| Abstract 8: "In congruence with INS measurements, the exchange…" | D-01, D-02, D-03 |
| Abstract 9: "We find that anisotropy and strong dimerization…" | D-05, D-06 |
| Abstract 10: "We suggest that enhancement of the response…" | E-01 |
| Abstract 11: "Analysis of the linearized gap equation…" | F-03 |
| Conclusion 1: "Our results revise the current microscopic picture…" | F-04, F-01 |
| Conclusion 2: "We have conclusively established that the fluctuating moments…" | B-02, B-03 |
| Conclusion 2 (i): "The moment-direction resolved INS intensity at the Y point…" | B-02, B-03 |
| Conclusion 2 (ii): "in the INS study, a much better fit is obtained…" | C-04 |
| Conclusion 2 (iii): "the non Curie-Weiss contribution to anisotropy…" | E-02, E-03 |
| Conclusion: "With an easy ac-plane anisotropy, AFM exchange is no longer pair forming…" | F-01 |
| Conclusion: "Our nearest-neighbour pairing interaction model points to the FM exchange along the uranium ladders…" | F-02, F-03 |
| Conclusion 3: "We have been able to capture the main features of INS data…" | D-04 |
| Conclusion 3: "The computed RKKY exchange … gives rise to strong dimerization…" | D-01, D-02, D-03 |
| Conclusion 3: "We suggest that the response is further enhanced by proximity to a quantum critical point…" | E-01 |

## Reading list for Phase 4

High priority from Phase 1, which are also the main outside support for headline claims: [23] Knafo et al. (C-03, C-06), [25] Duan et al. (C-06, source of Fig. 2b–f data), [42] Scott et al. (E-01 to E-03, F-01/F-02 inputs), [13] Liu et al. (B-01 to B-03, method), [41] Eaton et al. (D-07), [52] Tei et al. (F-01, the "previous model"). Read in Phase 3 or 4: [24] Butch et al. (opened for a statement on the 35 T field limit that F-02 uses).
