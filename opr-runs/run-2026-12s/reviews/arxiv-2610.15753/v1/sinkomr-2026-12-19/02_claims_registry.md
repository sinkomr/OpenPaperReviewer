# Phase 2: Claims registry

Locations are in the 15-page PDF of arXiv v1.  The text of each claim is quoted from the paper's text; where the printed claim contains a symbol the text extraction renders differently, the symbol is written as printed.

## Group A: Network framework (established background and theory)

### A-01
- **Text (verbatim):** "Thus, the established mechanisms of quantum Hall quantization are intrinsically connected to integer-valued topology or many-body mechanisms leading to rational values, but provide no obvious route toward a quantized response characterized by an irrational value."
- **Location:** Intro, p. 2
- **Type:** citation
- **Tier:** 1, standard background on IQH and FQH quantization
- **Headline:** no
- **Evidence offered in the paper:** Asserted; refs 1-4, 11-17
- **References cited for it:** [1]-[4], [11]-[17]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-02
- **Text (verbatim):** "the resulting value need not be rational even when all local circuit parameters are rational"
- **Location:** Main text, pp. 3-4 (after Eq. 1)
- **Type:** model
- **Tier:** 1, standard mathematics (an integral over the Brillouin zone of rational functions)
- **Headline:** no
- **Evidence offered in the paper:** Eq. 1; Eq. S6 gives 2/π for a square lattice
- **References cited for it:** [20]
- **Supplementary material:** partly needed, available (Suppl. A)
- **Checklist items:** P-17

### A-03
- **Text (verbatim):** "the equivalent resistance between two nodes can be written as (a + b/π)R0, where a and b are rational numbers"
- **Location:** Fig. 1 caption, p. 3
- **Type:** citation
- **Tier:** 1, known result for the infinite square lattice of identical resistors
- **Headline:** no
- **Evidence offered in the paper:** Suppl. Eqs. S5-S6 give R(1,1) = 2R0/π
- **References cited for it:** [20]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-04
- **Text (verbatim):** "The corresponding quantized resistances provide experimentally accessible circuit elements with precisely defined rational values when expressed in appropriate resistance units"
- **Location:** Main text, p. 3
- **Type:** method
- **Tier:** 2, requires that bars of quantum Hall gas between ohmic contacts act as two-terminal resistors in a network; a new use of the effect
- **Headline:** no
- **Evidence offered in the paper:** Asserted; refs 1, 4; Eq. 2
- **References cited for it:** [1], [4], [9], [10]
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-24

## Group B: Finite-size convergence and network design

### B-01
- **Text (verbatim):** "the leading finite-size error is exponentially small"
- **Location:** Main text, p. 5 (Fig. 2a, Eq. S11)
- **Type:** model
- **Tier:** 1, closed-form lattice sum, checkable
- **Headline:** no
- **Evidence offered in the paper:** Eq. S11; Fig. 2c red curve
- **References cited for it:** [20]
- **Depends on:** A-02
- **Supplementary material:** partly needed, available (Suppl. B)
- **Checklist items:** P-17

### B-02
- **Text (verbatim):** "Although the configuration shown in Fig. 2b exhibits power-law convergence, a different measurement configuration can yield much faster convergence"
- **Location:** Main text, p. 5 (Fig. 2b, 2c, Eqs. S11-S13)
- **Type:** model
- **Tier:** 1, closed-form lattice sums, checkable
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S11-S13; Fig. 2c
- **Depends on:** B-01
- **Supplementary material:** partly needed, available (Suppl. B)
- **Checklist items:** P-17

### B-03
- **Text (verbatim):** "The convergence is even faster than that described by Eq. S11."
- **Location:** Suppl. B, p. 13 (Fig. 3a, Eq. S14, Table S1)
- **Type:** model
- **Tier:** 1, closed form and table, checkable
- **Headline:** no
- **Evidence offered in the paper:** Eq. S14; Table S1; Fig. 3a continued fraction
- **Depends on:** B-01
- **Supplementary material:** needed, available (Suppl. B)
- **Checklist items:** P-17

### B-04
- **Text (verbatim):** "we identify a planar network whose normalized resistance converges to the irrational value √3"
- **Location:** Abstract; Fig. 3a; Eq. S14
- **Type:** model
- **Tier:** 1, a mathematical statement that can be verified from the continued fraction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a continued fraction; Eq. S14
- **Depends on:** B-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17

### B-05
- **Text (verbatim):** "The calculated resistance of this finite network differs from the infinite-network limit by only approximately 4 × 10−6 in relative terms"
- **Location:** Main text, pp. 6-7 (Table S1, L = 4)
- **Type:** model
- **Tier:** 1, arithmetic from Eq. S14
- **Headline:** no
- **Evidence offered in the paper:** Table S1; Eq. S14
- **Depends on:** B-04
- **Supplementary material:** needed, available (Suppl. B, Table S1)
- **Checklist items:** P-17

### B-06
- **Text (verbatim):** "irrational forms involving the square root of any rational number can be obtained by adjusting the parameters"
- **Location:** Suppl. B, p. 14 (Eq. S15)
- **Type:** model
- **Tier:** 1, closed form, checkable
- **Headline:** no
- **Evidence offered in the paper:** Eq. S15
- **Depends on:** B-01
- **Supplementary material:** needed, available
- **Checklist items:** P-17

### B-07
- **Text (verbatim):** "when the limiting value is rational, a well-designed network can converge to the exact value at a finite size"
- **Location:** Conclusion, p. 9
- **Type:** model
- **Tier:** 1, general statement; no instance given
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-08
- **Text (verbatim):** "Our results suggest that increasing the dimensionality of the structure may expand the range of irrational number limits accessible to the network."
- **Location:** Conclusion, p. 9
- **Type:** model
- **Tier:** 2, extrapolation beyond the one-dimensional ladders studied
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; only one-dimensional ladders (Figs. 2, 3) and Eq. S15 are analysed
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-09
- **Text (verbatim):** "A sequence of finite systems may possess rational or otherwise conventional responses at every finite size while converging to an irrational value in the infinite-size limit."
- **Location:** Conclusion, p. 9
- **Type:** model
- **Tier:** 1, consequence of Kirchhoff's laws with rational resistors and the limit √3
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S11, S14; Table S1
- **Depends on:** B-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-17, P-27

## Group C: Device realization and control

### C-01
- **Text (verbatim):** "As illustrated in Fig. 3a, we implement a finite network with L = 4"
- **Location:** Main text, p. 6 (Fig. 3a, Fig. 4b inset)
- **Type:** method
- **Tier:** 2, central to the experiment; needs the device pattern, its mapping to the design and measured contacts
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a schematic; Fig. 4a inset photograph; Fig. 4b inset layout
- **Depends on:** B-04, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-24, P-16

### C-02
- **Text (verbatim):** "realize a finite approximation with high-precision geometric control"
- **Location:** Abstract, p. 1
- **Type:** method
- **Tier:** 2, a claim about the fabricated device
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-25, P-5

### C-03
- **Text (verbatim):** "At 300 mK, several well-developed IQH plateaus are observed, as shown in Fig. 4b."
- **Location:** Main text, p. 7 (Fig. 4b)
- **Type:** observation
- **Tier:** 1, routine IQH characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b (R_H against 1/ν points)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-18

### C-04
- **Text (verbatim):** "This establishes the accuracy of the measurement system and provides a reference for the network measurements under the same conditions."
- **Location:** Main text, p. 7
- **Type:** method
- **Tier:** 2, the claimed ±0.001 precision rests on it
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b R_H points on the line y = x; no numbers or traces
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-3, P-5, P-6

## Group D: Measured network resistance

### D-01
- **Text (verbatim):** "The measured normalized resistance is 1.735 ± 0.001 … for a fully occupied Landau level in the designed pattern."
- **Location:** Abstract; main text, p. 7; Fig. 4b
- **Type:** quantity
- **Tier:** 2, a new quantity in an established regime; needs raw data and an uncertainty budget
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b square at 1/ν = 1; no ν = 1 trace; no uncertainty budget
- **Depends on:** C-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-10, P-16, P-24

### D-02
- **Text (verbatim):** "The measured value is slightly higher than the theoretical value, as expected because the finite ohmic contact resistance contributes positively to the measured value."
- **Location:** Main text, p. 7; repeated p. 9
- **Type:** interpretation
- **Tier:** 2, mechanism is untested
- **Headline:** no
- **Evidence offered in the paper:** asserted; no contact-resistance measurement, no stated configuration
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

### D-03
- **Text (verbatim):** "the observed deviation from the ideal value is dominated by experimental factors rather than by the finite size of the network"
- **Location:** Main text, p. 7
- **Type:** interpretation
- **Tier:** 1, arithmetic comparison of 1.7×10⁻³ with 3.8×10⁻⁶
- **Headline:** no
- **Evidence offered in the paper:** Table S1; p. 7 values
- **Depends on:** B-05, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-04
- **Text (verbatim):** "The measured quantized resistance is consistent with the predicted limiting value with experimental accuracy."
- **Location:** Intro, p. 2; conclusion p. 9
- **Type:** comparison
- **Tier:** 2, comparison with a prediction at the 10⁻³ level
- **Headline:** yes
- **Evidence offered in the paper:** 1.735 ± 0.001 against √3 (p. 7)
- **Depends on:** D-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21, P-15

## Group E: Scaling, temperature and fractional states

### E-01
- **Text (verbatim):** "the quantized network resistance remains essentially unchanged over this temperature range"
- **Location:** Main text, p. 7 (Fig. 4a)
- **Type:** observation
- **Tier:** 1, routine temperature series
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a (three curves, ν = 2)
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-18, P-23

### E-02
- **Text (verbatim):** "the network resistance for the IQH states follows the same dependence with a slope smaller by a factor of √3"
- **Location:** Main text, p. 7 (Fig. 4b)
- **Type:** observation
- **Tier:** 2, quantitative statement on four filling factors
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-21, P-23

### E-03
- **Text (verbatim):** "The agreement across multiple integer filling factors provides a quantitative verification of the predicted irrational scaling."
- **Location:** Main text, p. 7 (Fig. 4b)
- **Type:** interpretation
- **Tier:** 2, quantitative test needs uncertainties
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b; no error bars
- **Depends on:** E-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13, P-21

### E-04
- **Text (verbatim):** "demonstrating that the irrational coefficient is a systematic consequence of the network structure rather than an isolated feature of a particular quantum Hall plateau"
- **Location:** Main text, p. 7
- **Type:** interpretation
- **Tier:** 1, qualitative statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-05
- **Text (verbatim):** "indicating that the fractional states themselves are quantized with acceptable experimental uncertainty"
- **Location:** Main text, p. 7 (Fig. 4b, Fig. S1)
- **Type:** observation
- **Tier:** 1, known FQH plateaus; 'acceptable' undefined
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b open triangles; Fig. S1 R_H
- **Supplementary material:** partly needed, available (Fig. S1)
- **Checklist items:** P-3, P-18

### E-06
- **Text (verbatim):** "the network resistances at these fractional filling factors deviate from the √3 scaling established by the integer states beyond the experimental uncertainty"
- **Location:** Main text, p. 7 (Suppl. C, Fig. S1)
- **Type:** observation
- **Tier:** 1, a plain report of a discrepancy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b open triangles; Fig. S1
- **Supplementary material:** partly needed, available (Fig. S1)
- **Checklist items:** P-18, P-21

### E-07
- **Text (verbatim):** "the finite contact resistance and reduced contact quality may have a stronger influence on FQH transport and edge-state equilibration"
- **Location:** Main text, p. 7
- **Type:** interpretation
- **Tier:** 1, hedged hypothesis
- **Headline:** no
- **Evidence offered in the paper:** asserted; no test
- **Depends on:** E-06
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-24

## Group F: Interpretation and significance

### F-01
- **Text (verbatim):** "Here we show that such a quantized response can emerge from the limiting behavior of a finite, experimentally realizable geometric network."
- **Location:** Abstract, p. 1; conclusion p. 8
- **Type:** interpretation
- **Tier:** 3, asserts a new kind of quantization
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4, Eqs. S11-S14
- **Depends on:** B-04, D-01, D-04, E-03
- **Supplementary material:** partly needed, available
- **Checklist items:** P-12, P-13, P-14, P-27

### F-02
- **Text (verbatim):** "Our experimental results extend the concept of quantization beyond rational values and demonstrate that an irrational quantized response can be approached through a finite physical system."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 3, would change what is meant by quantized response
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; Table S1
- **Depends on:** F-01, D-04, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14, P-27

### F-03
- **Text (verbatim):** "Whether such asymptotic responses constitute a distinct form of quantization remains an open question."
- **Location:** Conclusion, p. 9
- **Type:** significance
- **Tier:** 1, a statement that the question is open
- **Headline:** no
- **Evidence offered in the paper:** none needed
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "our approach shows how the limiting properties of geometric networks can provide well-defined quantized responses beyond conventional rational values, offering a framework for exploring quantization associated with non-periodic or infinite structures using finite physical systems"
- **Location:** Conclusion, p. 9
- **Type:** significance
- **Tier:** 2, generalisation beyond the one structure studied
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2-4; no non-periodic structure studied
- **Depends on:** F-01, B-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "If contact resistance could be eliminated by replacing conventional ohmic contacts with artificial contacts based on density-mismatch junctions21, more complex networks of edge currents might provide a more direct realization of the theoretical result."
- **Location:** Conclusion, p. 9
- **Type:** citation
- **Tier:** 1, hedged outlook resting on a cited result
- **Headline:** no
- **Evidence offered in the paper:** ref. 21
- **References cited for it:** [21]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The integer and fractional quantum Hall effects reveal…" | A-01 |
| Abstract 2: "This naturally raises the question…" | A-01 (a question, no assertion) |
| Abstract 3: "Here we show that such a quantized response can emerge…" | F-01 |
| Abstract 4: "We develop a method based on infinite geometric structures…" | A-02, B-01, B-02, B-03 |
| Abstract 5: "Following this approach, we identify a planar network…" | B-04, B-05, C-01, C-02 |
| Abstract 6: "The measured normalized resistance is 1.735…" | D-01 |
| Abstract 7: "Our experimental results extend the concept of quantization…" | F-02, D-04 |
| Conclusion p. 8, "In this work, we have established a route toward irrational quantization…" | F-01, B-04 |
| Conclusion p. 8-9, "Although different structures and configurations can approach the same limit…" | B-01, B-02, B-03 |
| Conclusion p. 9, "For instance, when the limiting value is rational…" | B-07 |
| Conclusion p. 9, "Our results suggest that increasing the dimensionality…" | B-08 |
| Conclusion p. 9, "For the structure studied here, the normalized resistance approaches √3…" | D-04, E-03 |
| Conclusion p. 9, "The small positive deviation is consistent with the contribution of contact resistance." | D-02 |
| Conclusion p. 9, "If contact resistance could be eliminated…" | F-05 |
| Conclusion p. 9, "More broadly, our approach shows how the limiting properties…" | F-04 |
| Conclusion p. 9, "Beyond this specific realization… A sequence of finite systems may possess rational…" | B-09 |
| Conclusion p. 9, "As shown in Supplementary Material, Section B and Eq. S15, different irrational quantization values are possible." | B-06 |
| Conclusion p. 9, "Whether such asymptotic responses constitute a distinct form of quantization remains an open question." | F-03 |
| Conclusion p. 9, "The convergence law may also provide an additional means of characterizing…" | F-04 (not judged separately; no evidence offered) |
| Intro p. 2, "Using this approach, we identify a finite planar structure that is experimentally accessible…" | B-04, C-01 |
| Intro p. 2, "The measured quantized resistance is consistent with the predicted limiting value…" | D-04 |

## Reading list for Phase 4

- Ref. 20 (Cserti, Széchenyi, Dávid 2011): theoretical basis of Eq. 1 (high priority).
- Ref. 21 (Yan et al. 2023): sole support for the outlook in F-05 (medium; opened in this run).
- Outside source C-001 (Callegaro and Ortolano, arXiv:1310.5583): the basis of ad hoc items P-24 to P-26 and of the point that quantum Hall resistor networks give rational values with contact resistance rejected; opened in this run.
- Outside source C-004 (Cserti, Am. J. Phys. 68, 896 (2000), arXiv:cond-mat/9909120): original source of the square-lattice values behind A-03; opened in this run.
- Refs. 9 and 10 (Landauer; Büttiker et al.): basis of treating links as circuit elements. Only the bibliographic records were reached (paywalled); recorded as unverified in the synthesis, not deep-dived.
