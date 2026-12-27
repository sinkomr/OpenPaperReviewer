# Phase 2: Claims registry

Groups: A Sample and measurement (5), B Transport-reflectivity observations (4), C Effective-medium fits (5), D Duality and matching lattices (6), E Scaling and order of percolation (4), F Resistor-network simulations (10), G Interpretation and significance (4). Total: 38 claims.

## Group A: Sample and measurement

### A-01
- **Text (verbatim):** "Epitaxial thin films of VO2 were deposited on sapphire (0001) single crystal substrates ... The thickness of the as-deposited films is about 40 nm. XRD analysis was used to confirm the phase."
- **Location:** SM I, pp. 10-11; Figs. S1-S3
- **Type:** method
- **Tier:** 1, routine PLD growth and characterization of VO2 films.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1 (2theta scan), Fig. S2 (rocking curve FWHM ~0.08 deg), Fig. S3 (AFM rms ~4 nm)
- **Supplementary material:** fully needed; available (in PDF)
- **Checklist items:** P-32, P-33, P-34, P-35, P-36, P-37

### A-02
- **Text (verbatim):** "The exceptionally clean measurements [Fig. 1] over the large dynamic range (h ≈ 4.7 × 10−4) were accomplished using the arrangement shown in Fig. EM1."
- **Location:** End Matter, Experimental details, p. 8; Fig. EM1
- **Type:** method
- **Tier:** 1, a factor ~2000 resistance change measured with lock-ins is routine.
- **Headline:** no
- **Evidence offered in the paper:** Fig. EM1; Fig. 1(a)
- **References cited for it:** [53], [96]
- **Supplementary material:** not needed
- **Checklist items:** P-27, P-28, P-30, P-53-P-59

### A-03
- **Text (verbatim):** "As the sample reflectivity (suitably scaled) directly measures the metallic phase fraction p"
- **Location:** Fig. 1 caption, p. 2; also p. 2 text ("converting the sample reflectivity to the metallic phase fraction, scaled to the values at the two ends of the hysteresis loop where p is presumed to be 0 and 1")
- **Type:** method
- **Tier:** 2, a quantitative linear mapping from 521 nm reflectivity to area fraction is the foundation of every sigma~(p) curve.
- **Headline:** no
- **Evidence offered in the paper:** asserted with references
- **References cited for it:** [17], [18], [54]-[56]
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-31, A-1

### A-04
- **Text (verbatim):** "h ≈ 4.7 × 10−4 and slightly dependent on the thermal scan rate. For simplicity of the analysis, we have assumed h to be temperature independent in the hysteresis window (330–374 K)."
- **Location:** p. 2
- **Type:** quantity
- **Tier:** 1, a stated value and simplifying assumption.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(a) endpoints
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, A-1

### A-05
- **Text (verbatim):** "We emphasize that even at our highest temperature sweep rate of 15 K/min, we are in the dc transport regime."
- **Location:** p. 2
- **Type:** method
- **Tier:** 1, ~9 Hz excitation vs minutes-long sweeps.
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-30, P-58

## Group B: Transport-reflectivity observations

### B-01
- **Text (verbatim):** "Here, the insulating and the metallic phases coexist, with the metallic fraction continuously increasing as the temperature is raised."
- **Location:** Abstract
- **Type:** observation
- **Tier:** 1, phase coexistence across the VO2 transition is well established.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(b) (reflectivity vs T)
- **References cited for it:** [8]-[11], [21], [22] (in introduction)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-31

### B-02
- **Text (verbatim):** "σ̃(p) for seven temperature sweep rates. The cooling-heating gap increases with the sweep rate."
- **Location:** Fig. 2 caption, p. 2; Fig. 1(c)-(e)
- **Type:** observation
- **Tier:** 2, a new representation of rate-dependent hysteresis in conductivity vs phase fraction.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1(c)-(e), 2(a)
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-24, P-50, P-51

### B-03
- **Text (verbatim):** "The nucleation pathways are sensitive to the temperature sweep rate with hysteresis in the conductivity versus the phase fraction plots measured during heating and cooling."
- **Location:** Abstract; p. 2 ("rate dependence is a manifestation of a change in the phase nucleation pathway across the transition")
- **Type:** interpretation
- **Tier:** 2, attributes the loop to the sample's nucleation pathway rather than to the measurement.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 2(a)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-24, P-51

### B-04
- **Text (verbatim):** "The transition pathways while cooling and heating are different but appear to coincide in the quasistatic limit."
- **Location:** Fig. 1 caption; p. 2 ("The loop seems to close on the approach to the quasistatic limit.")
- **Type:** observation
- **Tier:** 2, extrapolation to zero rate from data down to 1 K/min.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1(c), 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-51, P-63

## Group C: Effective-medium fits

### C-01
- **Text (verbatim):** "The fit is remarkable for being able to describe the data in the full range 0 ≤ p ≤ 1."
- **Location:** p. 2; Fig. 1(c)-(e)
- **Type:** observation
- **Tier:** 2, a two-parameter empirical fit over a three-decade range.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1(c)-(e) solid lines
- **References cited for it:** [57]-[61]
- **Supplementary material:** partly needed (SM II); available
- **Checklist items:** P-38, P-40, P-41, P-44

### C-02
- **Text (verbatim):** "The complete data set [Fig. 2 (a)] needed only one global fitting parameter (the exponent t = 2.25) and the pair of curves ... needed only one additional parameter pc ... then pc2 = 1 − pc1 fits the heating curve"
- **Location:** p. 2; Fig. 2 caption ("Here we fixed pc2 = 1 − pc1")
- **Type:** method
- **Tier:** 1, a description of the fit constraints.
- **Headline:** no
- **Evidence offered in the paper:** Figs. 1(c)-(e), 2(b)
- **Depends on:** C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-39, P-43

### C-03
- **Text (verbatim):** "the more microscopically motivated formulations [67, 68] (e.g., Maxwell-Garnett's and Bruggeman's) do not fit the data and do not have this symmetry [69]."
- **Location:** p. 2
- **Type:** comparison
- **Tier:** 2, a model-comparison statement.
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no fits shown); SM II gives the Bruggeman formula (SM Eq. S2)
- **References cited for it:** [67], [68], [69]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-42

### C-04
- **Text (verbatim):** "Note that the inferred thresholds pc1 and pc2 for each heating-cooling pair obey pc1 + pc2 ≈ 1 and are consistent with the generalized effective medium theory fits in Fig. 1 (c–e)."
- **Location:** p. 3; Fig. 2(b)
- **Type:** comparison
- **Tier:** 2, agreement between two threshold estimates.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Depends on:** C-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-43

### C-05
- **Text (verbatim):** "Nevertheless, the data fit well with the generalized effective medium theory with parameters t = 0.78 and pc = 0.8875."
- **Location:** SM IV, p. 14; Fig. S9(c)
- **Type:** observation
- **Tier:** 1, a fit to a single curve.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9(c)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-41, P-44

## Group D: Duality and matching lattices

### D-01
- **Text (verbatim):** "This 180o rotation symmetry between the heating and cooling curves for a given scan rate implies σ̃heat (p, h) · σ̃cool (1 − p, h) ≈ h. (2) The realization of this relationship can be seen as the nearly flat line at the bottom of Fig. 2 (a)."
- **Location:** p. 2, Eq. 2; Fig. 2(a)
- **Type:** observation
- **Tier:** 2, an empirical symmetry of the measured curves.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a) (product curves)
- **Depends on:** A-03, A-04, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16, P-18, P-21, A-1

### D-02
- **Text (verbatim):** "Thus the nearly flat line in Fig. 2 (a) implies that the heating and cooling transitions obey duality, viz., they proceed through statistically equivalent microstructures with the role of metallic and insulating regions interchanged."
- **Location:** p. 3; Abstract ("These plots show a clear manifestation of the duality of the two-dimensional conductivity ... The cooling ... and the heating ... transitions show Keller-Dykhne-Mendelson phase-inversion relationship")
- **Type:** interpretation
- **Tier:** 3, asserts that the forward and reverse first-order transitions pass through statistically phase-inverted microstructures, a result the authors call "perhaps surprising".
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(a); SM V derivation
- **References cited for it:** [48]-[52], [61], [68], [70]
- **Depends on:** D-01
- **Supplementary material:** partly needed (SM V); available
- **Checklist items:** P-7, P-9, P-10, P-11, P-24, P-29, A-1

### D-03
- **Text (verbatim):** "Furthermore, σ̃cool (p) and σ̃heat (p) seem to individually fold onto themselves in the quasistatic limit of small temperature scan rates [71], suggesting an approach to self-duality."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, extrapolation of the loop closure toward the self-dual point.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-51, P-63

### D-04
- **Text (verbatim):** "the inferred percolation thresholds seem to obey the Sykes-Essam matching lattice condition [81, 83, 84] pc^cool + pc^heat = 1"
- **Location:** p. 3; Fig. 2(b)
- **Type:** observation
- **Tier:** 2, a numerical regularity of the extracted thresholds.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **References cited for it:** [81], [83], [84]
- **Depends on:** D-01, E-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-18, P-43

### D-05
- **Text (verbatim):** "Quite remarkably, Fig. 2 (b) provides an independent motivation for the mapping to the square lattice ... implying that the percolation transitions while cooling and heating essentially occur on phase-interchanged dual lattices [85]."
- **Location:** p. 3; Abstract ("as if occurring on Sykes-Essam matching lattices")
- **Type:** interpretation
- **Tier:** 3, maps a hysteretic oxide transition onto a pair of matching lattices.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b)
- **References cited for it:** [81], [83]-[85], [97]
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-43, A-1

### D-06
- **Text (verbatim):** "Note that the behavior of normalized conductivity is quite different than the 2D data."
- **Location:** SM IV ("Absence of phase-inversion duality in a thicker VO2 film"), pp. 13-14; Fig. S9
- **Type:** comparison
- **Tier:** 2, used as the control that the effect is two-dimensional.
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9
- **References cited for it:** [18]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-7, P-60, P-61, P-62

## Group E: Scaling and order of percolation

### E-01
- **Text (verbatim):** "In two dimensions, this becomes σ(pc , σM , σI ) ∼ √(σM σI) or σ̃(pc , h) ∼ √h because ... now the exponent u = t/(t + s) = 1/2 as s = t (≈ 1.3) [72, 77]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, a textbook result for 2D lattice percolation.
- **Headline:** no
- **Evidence offered in the paper:** cited; SM VI
- **References cited for it:** [70], [72], [73], [77]
- **Supplementary material:** partly needed (SM VI); available
- **Checklist items:** A-2

### E-02
- **Text (verbatim):** "Excellent scaling collapse is observed in the critical window (p − pc)h^{−1/(t+s)} ∈ [−1, 1] as predicted [78], with t = s = 1.3."
- **Location:** p. 3; Fig. 3
- **Type:** observation
- **Tier:** 2, a collapse of 14 curves.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [72]-[75], [78]
- **Depends on:** E-01
- **Supplementary material:** partly needed (SM VI); available
- **Checklist items:** P-4, P-23, P-26, A-2

### E-03
- **Text (verbatim):** "The Efros-Shklovskii-Straley scaling collapse of the data indicates a critical percolative transition, despite the hysteresis."
- **Location:** Abstract; p. 4 ("The scaling collapse [Fig. 3] also strongly suggests critical (continuous) percolation.")
- **Type:** interpretation
- **Tier:** 3, continuous critical percolation inside a strongly first-order, hysteretic transition.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-23, P-26, A-2

### E-04
- **Text (verbatim):** "The observed scaling collapse seems to rule out first-order percolation; the hysteresis-like curves [e.g., Fig. 2] probably only indicate different pathways for the forward and the backward transitions."
- **Location:** Conclusions, p. 5
- **Type:** interpretation
- **Tier:** 3, excludes a scenario discussed in the literature [31].
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; note [91]
- **References cited for it:** [31], [91]
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-23

## Group F: Resistor-network simulations

### F-01
- **Text (verbatim):** "Although the simulations also pass through (p, σ̃) = (0.5, √h) (as the problem is self-dual), the overall effective conductivity [Fig. 4(a)] does not at all otherwise match the experiment."
- **Location:** p. 3; Fig. 4(a)
- **Type:** comparison
- **Tier:** 1, standard Bernoulli network vs data.
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a); Fig. S5
- **References cited for it:** [86]-[89]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-45, P-47

### F-02
- **Text (verbatim):** "The random resistance network cannot explain any of the results [12, 32]. Even under deep supersaturation the phase nucleation and growth evidently proceeds via correlated clusters."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, infers spatial correlation from the mismatch with a Bernoulli lattice.
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4(a)
- **References cited for it:** [12], [32]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-46

### F-03
- **Text (verbatim):** "The experiments are reproduced with simulations of a square lattice resistor network with correlated disorder."
- **Location:** Abstract; p. 3 ("the simulations are now made to match the experimental data, by trial and error, cherry-picking the location of the metallic bonds"); Figs. 4(b), S6
- **Type:** model
- **Tier:** 2, a constructed network reproducing measured curves.
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4(b), S6
- **Supplementary material:** partly needed (SM III); available
- **Checklist items:** P-46, P-47, P-49

### F-04
- **Text (verbatim):** "Fig. 4 (c) shows another rough visualization—the average number of metallic clusters while simulating the 1 K/min heating curve is similar to the average number of insulating clusters for the cooling curve, with p → (1−p)."
- **Location:** p. 4; Fig. 4(c); Fig. S8
- **Type:** model
- **Tier:** 2, a simulated microstructural statistic said to "vindicate Eq. 2".
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4(c), S8
- **Depends on:** F-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-47, P-49

### F-05
- **Text (verbatim):** "We show here that the hysteresis and the phase interchange symmetry between the σ̃ versus p cooling and the heating curves [Fig. 2 (a)] can be qualitatively reproduced in the random resistor network by introducing a spatial correlations via a simple algorithm [Fig. EM2]."
- **Location:** End Matter, p. 9; Fig. EM2
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. EM2
- **Supplementary material:** not needed
- **Checklist items:** P-47, P-48

### F-06
- **Text (verbatim):** "Thus in respect of the calculated conductivity value the lattice size greater than 40 makes no significant difference."
- **Location:** SM III, p. 13; Fig. S7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7 (Bernoulli networks only)
- **Supplementary material:** fully needed; available
- **Checklist items:** P-47

### F-07
- **Text (verbatim):** "The results obtained from our method of simulation (solid lines) fully match with those reported in Ref. 86 (symbols)."
- **Location:** SM III, Fig. S5 caption, p. 12
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **References cited for it:** [86]
- **Supplementary material:** fully needed; available
- **Checklist items:** P-45

### F-08
- **Text (verbatim):** "We also note the similarity of Fig. 4 (c) to published data [Fig. 4 (a) of Ref. 20] on the number of clusters in V2O3 obtained from direct imaging."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c) vs cited figure
- **References cited for it:** [20]
- **Depends on:** F-04
- **Supplementary material:** not needed
- **Checklist items:** P-64

### F-09
- **Text (verbatim):** "We note that Mendelson [97] had already discovered in the corresponding bond percolation problem on the square lattice ... that such correlated placement of bonds systematically shifts the percolation threshold away from pc = 0.5 and also results in Sykes-Essam matching lattices [97]."
- **Location:** End Matter, p. 9
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [97]
- **Supplementary material:** not needed
- **Checklist items:** P-64

### F-10
- **Text (verbatim):** "These results demonstrate how incorporating even basic spatial correlations can qualitatively alter the effective transport behavior of a composite medium and explain the unexpected hysteresis observed in McLachlan's experiments [58, 59]."
- **Location:** End Matter, p. 9; note [58]
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. EM2
- **References cited for it:** [58], [59]
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-64

## Group G: Interpretation and significance

### G-01
- **Text (verbatim):** "We thus infer that the percolation physics manifests only at the mesoscale, which is also independently suggested by the fact that ∼ 40 nm film has an effective two-dimensional conductivity."
- **Location:** Conclusions, p. 5; note [79]
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; relies on D-02 and D-06
- **References cited for it:** [68], [79]
- **Depends on:** D-02, D-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-33, P-61, P-62

### G-02
- **Text (verbatim):** "Our work highlights how the ill-understood spinodal nucleation can be connected to correlated percolation"
- **Location:** Abstract; Conclusions ("The results highlight the connection of correlated percolation to unresolved problem of phase nucleation under deep supersaturation, close to the spinodals.")
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** asserted; relies on B-03, F-02
- **References cited for it:** [26]-[29]
- **Depends on:** B-03, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### G-03
- **Text (verbatim):** "and is a step toward elucidating the percolative conduction in neuromorphic Mott switching devices."
- **Location:** Abstract; Conclusions
- **Type:** significance
- **Tier:** 1, a statement of motivation.
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [40]-[47]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### G-04
- **Text (verbatim):** "It has been further speculated that the percolation transition is discontinuous, given that the underlying metal-insulator is strongly first-order [31]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** cited
- **References cited for it:** [31]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Correlation-driven metal-insulator transitions..." | background, no claim |
| Abstract 2: "Typically, the resistance across..." | background, no claim |
| Abstract 3: "Here, the insulating and the metallic phases coexist..." | B-01 |
| Abstract 4: "We have studied percolation in thin film VO2..." | A-01, A-02, A-03 |
| Abstract 5: "The nucleation pathways are sensitive..." | B-02, B-03 |
| Abstract 6: "These plots show a clear manifestation of the duality..." | D-01, D-02 |
| Abstract 7: "The cooling (metal-insulator) and the heating..." | D-02, D-04, D-05 |
| Abstract 8: "The Efros-Shklovskii-Straley scaling collapse..." | E-02, E-03 |
| Abstract 9: "The experiments are reproduced with simulations..." | F-03, F-05 |
| Abstract 10: "Our work highlights how the ill-understood spinodal nucleation..." | G-02, G-03 |
| Conclusions 1: "We have observed manifestations of number of celebrated results..." | D-02, D-05, E-03 |
| Conclusions 2: "The forward ... and the backward ... transitions appear to share between them dual lattice percolation..." | D-02, D-05 |
| Conclusions 3: "We thus infer that the percolation physics manifests only at the mesoscale..." | G-01, D-06 |
| Conclusions 4: "The observed scaling collapse seems to rule out first-order percolation..." | E-04 |
| Conclusions 5: "The percolation pathways are also dependent on the temperature scan rates, while retaining these symmetries in each case." | B-03, D-01 |
| Conclusions 6: "The results highlight the connection of correlated percolation to unresolved problem of phase nucleation..." | G-02 |
| Conclusions 7: "The issue is also technologically relevant..." | G-03 |
| Discussion p. 4: "Despite the quasistatic curves ... we do not actually observe this phase-inversion symmetric percolation" | D-03 |

## Reading list for Phase 4

High priority from Phase 1, plus main outside support for headline or tier-3 claims:

1. [49] Keller 1964 (duality theorem; D-02)
2. [50] Mendelson 1975 (duality for 2D heterogeneous media; D-02)
3. [48] Dykhne 1971 (duality; D-02) — no DOI; attempt access
4. [73] Efros & Shklovskii 1976 (scaling; E-01-E-03)
5. [72] Straley 1977 (scaling; E-01)
6. [77] Clerc et al. 1990 (t = s ~ 1.3; E-01)
7. [84] Sykes & Essam 1963 (matching lattices; D-04, D-05)
8. [97] Mendelson 1997 (correlated lattices, shifted pc; D-05, F-09)
9. [57] McLachlan et al. 1990 (GEM; C-01, C-02)

Medium priority, read if time allows: [20] Lin et al. 2022 (F-08), [18] Rozen et al. 2006 (A-03, D-06), [31] Burgy et al. 2003 (G-04, E-04).

## Note to the user (after Phase 2)

38 claims in 7 groups (A 5, B 4, C 5, D 6, E 4, F 10, G 4); 13 headline (B-01, B-02, B-03, C-01, D-01, D-02, D-05, E-03, E-04, F-02, F-03, G-01, G-02). Cards: all 7 core plus phase-transitions, transport, optical-spectroscopy, thin-film-growth, xrd, model-fitting, monte-carlo-inference, sample-environment, low-noise-electronics, reproducibility-across-samples; two ad hoc items (A-1 duality preconditions, A-2 finite-h scaling). Reading list: [49], [50], [48], [73], [72], [77], [84], [97], [57]. No supplementary material is missing (End Matter and SM are inside the PDF). The data set on Zenodo could not be opened from this session. (Automated run: recorded here, no reply awaited.)
