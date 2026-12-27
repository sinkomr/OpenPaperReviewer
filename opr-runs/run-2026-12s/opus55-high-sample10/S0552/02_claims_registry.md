# Phase 2: Claims registry

41 claims in six groups (10 headline). Locations refer to arXiv:2611.13532v1. No supplementary material exists, so every entry reads "not needed".

## Group A: Sample, structure and measurement quality

### A-01
- **Text (verbatim):** "the compound crystallizes in a bilayer structure with an AB stacking sequence, and K+ ions are located between the bilayers."
- **Location:** Sec. II, p. 2; Fig. 1
- **Type:** citation
- **Tier:** 1, a structural description from a diffraction study
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 (schematic); ref. 37 ("to be published")
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-12

### A-02
- **Text (verbatim):** "In the paramagnetic (PM) phase, β ≈ 1, indicating high quality of the material."
- **Location:** Sec. II, p. 2
- **Type:** interpretation
- **Tier:** 1, a routine quality statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no β values shown)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-19

### A-03
- **Text (verbatim):** "The relative spectral weight of P1 and P2 is approximately 2:1, consistent with the presence of three inequivalent 31P sites in the crystal structure."
- **Location:** Sec. III A, p. 2; Fig. 2(a)
- **Type:** observation
- **Tier:** 1, a routine line-assignment statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a) spectra; no integrated intensities
- **References cited for it:** [37] (implicitly, for the three sites)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-17

## Group B: Paramagnetic and short-range-ordered regime

### B-01
- **Text (verbatim):** "Kn(T) can also be fitted to the Curie-Weiss form Kn(T) ∼ 1/(T + θCW) at high temperatures with Curie-Weiss temperature θCW ≈ 52.3 K."
- **Location:** Sec. III A, p. 3; Fig. 2(b) and caption ("15 K to 50 K")
- **Type:** quantity
- **Tier:** 1, a standard fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b) red dotted fit
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-28

### B-02
- **Text (verbatim):** "The FWHM stays nearly constant above 20 K and then increases below 15 K, which is the same temperature at which Kn peaks."
- **Location:** Sec. III A, p. 3; Fig. 2(b), 2(c)
- **Type:** observation
- **Tier:** 1, a line-width observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c)
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### B-03
- **Text (verbatim):** "we attribute the phase to a short-range order antiferromagnetism (SROAFM) rather than the long-range order below Tx."
- **Location:** Sec. III B, p. 3; also Sec. IV B, p. 4, and Fig. 9 ("SRO")
- **Type:** interpretation
- **Tier:** 2, assignment of a regime from several NMR signatures
- **Headline:** no
- **Evidence offered in the paper:** Kn maximum (Fig. 2b), FWHM increase (Fig. 2c), 1/T1 kink at 10 K (Fig. 3), 1/T1 broad maxima Tx (Fig. 5)
- **References cited for it:** [38]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12

### B-04
- **Text (verbatim):** "The frustration factor is then estimated to be θCW /TN ≈ 20 at low fields, indicating strong magnetic frustration."
- **Location:** Sec. III B, p. 3
- **Type:** quantity
- **Tier:** 1, a ratio of two quoted numbers
- **Headline:** no
- **Evidence offered in the paper:** θCW (p. 3) and TN (p. 3)
- **Depends on:** B-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16

## Group C: Low-field ordered phase (AFM1) and HC1

### C-01
- **Text (verbatim):** "In the field range of 0.5 T to 4 T, the low-temperature spin-lattice relaxation rate 1/T1 exhibits a peak, signaling the onset of a magnetically ordered state."
- **Location:** Abstract; Sec. III B, p. 3; Fig. 3
- **Type:** interpretation
- **Tier:** 2, a new ordered phase identified by one NMR signature
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (1/T1 peaks at TN)
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-15, P-23

### C-02
- **Text (verbatim):** "a peak feature is resolved in 1/T1, as marked by TN at about 1.8 K, signaling a second-order magnetic phase transition accompanied by critical spin fluctuations."
- **Location:** Sec. III B, p. 3; Fig. 3
- **Type:** quantity
- **Tier:** 1, a transition temperature read from a peak
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 arrows
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-03
- **Text (verbatim):** "Within this ordered phase, 1/T1 shows gapless behavior"
- **Location:** Abstract; Sec. III B, p. 3; Fig. 3
- **Type:** observation
- **Tier:** 2, a statement about the excitation spectrum from a power law
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, linear fits at 1 T and 2 T (and 4 T)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-04
- **Text (verbatim):** "In the ordered state, 1/T1 follows a linear temperature dependence (1/T1 ∝ T ) at 1 T, 2 T, and 4 T (see Fig. 3), indicating that gapless low-energy excitation is a feature of the AFM1 phase"
- **Location:** Sec. III B, p. 3; Fig. 3 caption
- **Type:** observation
- **Tier:** 1, a fit description
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Depends on:** C-01, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-25

### C-05
- **Text (verbatim):** "Within this ordered phase, 1/T1 shows gapless behavior, suggesting a spin supersolid phase."
- **Location:** Abstract; Sec. III B, p. 3 ("consistent with the reported supersolid Y phase … Na2BaCo(PO4)2 39"); Sec. VI, p. 6 (ref. 41); Summary; Fig. 9 caption
- **Type:** interpretation
- **Tier:** 3, identifies an exotic phase from a single non-specific signature
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (linear-T 1/T1); comparison with ref. 39
- **References cited for it:** [39], [41]
- **Depends on:** C-01, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-11, P-12, P-23, P-25

### C-06
- **Text (verbatim):** "This ordering is suppressed around 4 T."
- **Location:** Abstract; Sec. III B, p. 3 ("the peak at TN is progressively reduced and disappears near 4 T"); Fig. 3
- **Type:** observation
- **Tier:** 2, a field-induced suppression of order
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3 (no peak at 4 T)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### C-07
- **Text (verbatim):** "This establishes a field-induced quantum phase transition at HC1 ≈ 4 T, as summarized in the phase diagram (Fig. 9)."
- **Location:** Sec. III B, p. 3; Summary; Fig. 9
- **Type:** interpretation
- **Tier:** 2, a QPT located from one field point
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. 9
- **Depends on:** C-06, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

## Group D: Intermediate- and high-field ordered phase (AFM2) and its excitations

### D-01
- **Text (verbatim):** "Between 6 T and 18 T, clear splittings of the NMR spectra are observed"
- **Location:** Abstract; Sec. IV A, p. 3; Sec. V A, p. 5 ("(4–18 T)"); Fig. 4, Fig. 6(a)
- **Type:** observation
- **Tier:** 2, line splitting over a field range
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (8 T, 15.5 T); Fig. 6(a) (1.6 K); TN(spectra) in Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-15, P-17

### D-02
- **Text (verbatim):** "indicating the emergence of a second ordered magnetic phase."
- **Location:** Abstract; Sec. IV A, p. 3 ("such further NMR line splits clearly demonstrate the onset of a second long-range ordered antiferromagnetic phase")
- **Type:** interpretation
- **Tier:** 2, symmetry breaking inferred from line splitting
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; coincident 1/T1 drop (Fig. 5)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-12

### D-03
- **Text (verbatim):** "The transition temperature, named as TN , determined by the line split temperature, is 2.0±0.2 K and 4.0±0.2 K, at 8 T and 15.5 T, respectively."
- **Location:** Sec. IV A, p. 3; Fig. 4(c)–(d); Fig. 9
- **Type:** quantity
- **Tier:** 1, transition temperatures with uncertainties
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15

### D-04
- **Text (verbatim):** "The extracted TN values agree well with those determined from the NMR spectra and are summarized in the phase diagram (Fig. 9)."
- **Location:** Sec. IV B, p. 4; Fig. 5; Fig. 9
- **Type:** comparison
- **Tier:** 1, agreement between two determinations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-12

### D-05
- **Text (verbatim):** "TN first increases and then decreases with field. Such a domed feature of TN is typical for field-induced magnetic ordering in the triangular lattice antiferromagnet40 ."
- **Location:** Sec. IV A, p. 3; Fig. 9
- **Type:** comparison
- **Tier:** 1, a familiar phase-boundary shape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **References cited for it:** [40]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-06
- **Text (verbatim):** "Tx at each field is higher than the TN determined by the NMR line splitting, indicating that this feature corresponds to a crossover into a short-range antiferromagnetic regime"
- **Location:** Sec. IV B, p. 4; Fig. 5
- **Type:** interpretation
- **Tier:** 1, a crossover assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 (Tx arrows), Fig. 9
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "Below TN , 1/T1 follows a thermal activation behavior, 1/T1 ∼ e−∆/kB T , indicating the opening of a spin gap. At 11.5 T, the gap is obtained as ∆ ≈ 7.73 K."
- **Location:** Sec. IV B, p. 4; Fig. 5 caption
- **Type:** quantity
- **Tier:** 2, a gap value from an activated fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 (black fit line)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10, P-21, P-24

### D-08
- **Text (verbatim):** "the low-field ordered phase exhibits gapless spin excitations, whereas the high-field ordered phase is gapped."
- **Location:** Sec. I, p. 1; Summary ("A spin gap is also resolved in the ordered phases with fields from 5 T to 18 T")
- **Type:** interpretation
- **Tier:** 2, contrast between excitation spectra of two phases
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Fig. 5, Fig. 7
- **Depends on:** C-03, D-07
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-24, P-25

### D-09
- **Text (verbatim):** "The gap remains nearly constant with field up to 18 T and increases for fields above 18 T, indicating an enhancement of the spin gap in the high-field FP phase."
- **Location:** Sec. V B, p. 5; Fig. 7(b) inset; also Sec. IV B, p. 4
- **Type:** observation
- **Tier:** 1, a trend read from fitted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b) inset
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-24

### D-10
- **Text (verbatim):** "Such gapped behavior may be caused by the field: with applied field, the most probable orientation of the sample is with the field along the ab-plane, which breaks the rotational symmetry."
- **Location:** Sec. IV B, p. 4
- **Type:** interpretation
- **Tier:** 2, a mechanism for the gap
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-11
- **Text (verbatim):** "The field dependence of 1/T1 at a fixed temperature below Tx , for example at 3 K, shows a nonmonotonic behavior: 1/T1 increases with field up to 11.5 T and decreases at higher fields."
- **Location:** Sec. IV B, p. 4; Fig. 7(a)
- **Type:** observation
- **Tier:** 1, a reading of plotted data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5, Fig. 7(a)
- **Supplementary material:** not needed

### D-12
- **Text (verbatim):** "the 1/T1 T exhibits the strongest high-temperature spin fluctuations at about 11.5 T, consistent with the largest TN revealed by the NMR line splitting."
- **Location:** Sec. VI, p. 6; Fig. 9
- **Type:** comparison
- **Tier:** 1, consistency between two observations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-13
- **Text (verbatim):** "The double-peak structure persists up to 30 K, indicating that it arises from crystallographically inequivalent P sites rather than from magnetic ordering."
- **Location:** Sec. V A, p. 5; Fig. 6(b)
- **Type:** interpretation
- **Tier:** 1, a routine control
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-17

## Group E: Magnetization from the NMR shift, plateaus and HC2

### E-01
- **Text (verbatim):** "Note that ∆f (H)∝M (H), where M (H) is the bulk magnetization of the material."
- **Location:** Sec. VI, p. 5; Fig. 8
- **Type:** method
- **Tier:** 1, a standard proxy, if its conditions hold
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-12, P-26

### E-02
- **Text (verbatim):** "∆f reaches a constant value with field from 20 T to 26 T, indicating the fully polarized (FP) state."
- **Location:** Sec. VI, p. 5; Fig. 8
- **Type:** observation
- **Tier:** 1, saturation read from a curve
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-26

### E-03
- **Text (verbatim):** "The field derivative of the low-temperature Knight shift Kn reveals changes in slope at approximately 10 T, 15.5 T, and 18 T."
- **Location:** Abstract; Sec. VI, p. 5; Fig. 8
- **Type:** observation
- **Tier:** 2, features in a derivative of sparse data
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 (interpolated derivative)
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-10, P-20, P-22

### E-04
- **Text (verbatim):** "The first two features correspond to bulk magnetizations of 1/3 and 2/3 of the fully saturated moment, respectively"
- **Location:** Abstract; Fig. 8 caption; Summary
- **Type:** quantity
- **Tier:** 2, fractional magnetization values at two fields
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8 (dashed 1/3 and 2/3 lines)
- **Depends on:** E-01, E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-26

### E-05
- **Text (verbatim):** "Quantitatively, the magnetization reaches approximately 1/3 MS around 10 T, where a pronounced peak in dM/dH is also observed, indicating a field-induced stabilization of a fractional magnetization state."
- **Location:** Sec. VI, p. 5; Fig. 8; Fig. 9 caption ("AFM2 … the 1/3-plateau")
- **Type:** interpretation
- **Tier:** 2, a magnetization plateau inferred from NMR
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-03, E-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-27

### E-06
- **Text (verbatim):** "Upon further increasing the field, ∆f (H) shows another flat region around 15.5 T, corresponding to approximately 2/3 MS ."
- **Location:** Sec. VI, p. 5–6; Fig. 8; Fig. 9 ("AFM3?")
- **Type:** observation
- **Tier:** 2, a plateau-like region in sparse data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-22, P-27

### E-07
- **Text (verbatim):** "the magnetization inferred from the Knight shift reveals plateaus at approximately 1/3 and 2/3 of the saturated moment, which are consistent with the gapped excitations observed in the corresponding field regions."
- **Location:** Sec. I, p. 1–2
- **Type:** interpretation
- **Tier:** 2, plateau phases tied to gapped excitations
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b), Fig. 8
- **Depends on:** E-05, E-06, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-27

### E-08
- **Text (verbatim):** "while the last one marks a quantum phase transition from the second ordered phase to the fully polarized state."
- **Location:** Abstract; Sec. V B, p. 5; Sec. VI, p. 6 ("HC2 ≈ 18 T corresponds to the AFM3–FP transition"); Fig. 8 caption ("the transition field to the paramagnetic phase"); Fig. 9 caption
- **Type:** interpretation
- **Tier:** 2, a QPT located from a derivative feature and a gap trend
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(b) inset, Fig. 8
- **Depends on:** E-02, E-03, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-15

### E-09
- **Text (verbatim):** "Therefore, a second transition field is suggested at HC2 ≈ 18 T."
- **Location:** Sec. V B, p. 5; Fig. 9
- **Type:** quantity
- **Tier:** 1, a critical field estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b) inset
- **Depends on:** D-09
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group F: Phase diagram, comparisons with the literature and significance

### F-01
- **Text (verbatim):** "Several distinct magnetic phases are identified as a function of field, including the low-field AFM1 phase, the fieldinduced AFM2 phase, the fully polarized (FP) phase, and a possible intermediate AFM3 phase."
- **Location:** Sec. VI, p. 6; Fig. 9
- **Type:** interpretation
- **Tier:** 2, a phase diagram assembled from several probes
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Depends on:** C-01, D-02, E-06, E-08
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-17

### F-02
- **Text (verbatim):** "The 2/3 plateau is rarely observed in singlelayer TLAFMs."
- **Location:** Sec. I, p. 2; Sec. VI, p. 6 ("such a plateau phase is rarely seen in single-layered triangular lattice antiferromagnet15,42")
- **Type:** citation
- **Tier:** 1, a survey statement
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [15], [42]
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "This compound shows field-induced 1/3, 1/2, 2/3 and 5/6 plateau phases when the field is applied along the crystalline c axis39,43 ."
- **Location:** Sec. VI, p. 6 (the compound is Rb2Co2(SeO3)3, named in the preceding sentence)
- **Type:** citation
- **Tier:** 1, a literature result
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [39], [43]
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Nevertheless, our results suggest that the dimerization inside the bilayers is not strong enough to induce a spin-gapped dimer phase."
- **Location:** Sec. VI, p. 6
- **Type:** interpretation
- **Tier:** 1, an inference from the absence of a low-field gap
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3 (gapless low-field 1/T1)
- **Depends on:** C-03
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "These results establish the studied compound as a platform for investigating field-induced quantum phase transitions and emergent phases in frustrated bilayer triangular-lattice antiferromagnets."
- **Location:** Abstract; Summary ("a unique bilayer platform")
- **Type:** significance
- **Tier:** 1, a statement of usefulness for further study
- **Headline:** yes
- **Evidence offered in the paper:** the results as a whole
- **Depends on:** A-01, C-06, D-02, E-08
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We present a 31P nuclear magnetic resonance…" | A-01 (describes the study; the bilayer identity) |
| Abstract 2: "Measurements were performed at temperatures down to 0.06 K…" | (method statement; data at 0.06 K in Fig. 2a, at 26 T in Fig. 6–8; no separate claim) |
| Abstract 3: "In the field range of 0.5 T to 4 T…" | C-01, C-02 |
| Abstract 4: "Within this ordered phase, 1/T1 shows gapless behavior, suggesting…" | C-03, C-04, C-05 |
| Abstract 5: "This ordering is suppressed around 4 T." | C-06, C-07 |
| Abstract 6: "Between 6 T and 18 T, clear splittings…" | D-01, D-02, D-03 |
| Abstract 7: "The field derivative of the low-temperature Knight shift…" | E-01, E-03 |
| Abstract 8: "The first two features correspond to bulk magnetizations…" | E-02, E-04, E-05, E-06, E-08, E-09 |
| Abstract 9: "These results establish the studied compound as a platform…" | F-05 |
| Summary: "At fields below 4 T, a gapless ordered ground state is suggested, which is a candidate spin supersolid phase." | C-03, C-05 |
| Summary: "the system undergoes a quantum phase transition at a critical field HC1 ≈ 4 T." | C-07 |
| Summary: "Above 4 T, fieldinduced magnetically ordered phases AFM2, emerge as evidenced by the clear NMR line splitting." | D-01, D-02 |
| Summary: "A spin gap is also resolved in the ordered phases with fields from 5 T to 18 T, before the system becomes fully polarized." | D-07, D-08, D-09, E-02 |
| Summary: "The differential magnetization … exhibits the peak and the dip features at 1/3 and 2/3 of full saturation moments." | E-03, E-04 |
| Summary: "Our results establish K2Co2(HPO3)2(C2O4)(H2O)2 as a unique bilayer platform…" | F-05, A-01 |
| Summary: "The transition from a low-field gapless ordered state to a field-induced ordered phase highlights the delicate balance…" | C-03, D-02, F-04 |
| Fig. 9 caption: "AFM1 and AFM2 phases are proposed to correspond to the supersolid and the 1/3-plateau phases…" | C-05, E-05, F-01 |
| Sec. VI: "the 2/3-plateau phase may be caused by strong bilayer coupling…" | E-06, F-02, F-03 |

## Reading list for Phase 4

- Ref. 39 (Xu X Y et al., PRB 112, 125163): main outside support for the headline C-05; also cited for F-03. High priority.
- Ref. 43 (Fu Y et al., arXiv:2501.09619): cited for F-03; bears on E-06/F-02. High priority.
- Ref. 41 (Sakai and Nakano, PRB 83, 100405): cited for the supersolid onset (C-05). High priority.
- Ref. 37 (unpublished structure): sole support for A-01. High priority; cannot be read.
- Ref. 42 (Momoi, Sakamoto and Kubo, PRB 59, 9491; cited as Momoi and Totsuka): F-02. Medium.
- Ref. 40 (Cui et al., PRM 2, 044403): D-05. Medium.
- Ref. 30 (Xu X H et al., Chem. Mater. 36, 4157): Rb2Co2(SeO3)3 background and the gap/plateau proximity remark. Medium; full text not openly available.
- Sources brought in by the review: Zhang S et al., arXiv:2601.19882 (Rb2Co2(SeO3)3 plateaus) for F-03; Honecker et al. 2004 (plateau definition) for E-05.
