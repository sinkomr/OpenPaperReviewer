# Phase 2: Claims registry

34 claims in five groups. Pages are those of the arXiv PDF. Claim texts are verbatim; mathematical symbols are written as they read in the PDF (the plain-text extraction doubles italic symbols, so a text match on those quotes needs a hand check).

## Group A: Framing and general framework

### A-01
- **Text (verbatim):** "Thus, the established mechanisms of quantum Hall quantization are intrinsically connected to integer-valued topology or many-body mechanisms leading to rational values, but provide no obvious route toward a quantized response characterized by an irrational value."
- **Location:** Introduction, p. 2
- **Type:** interpretation
- **Tier:** 1, a summary of textbook quantum Hall physics
- **Headline:** no
- **Evidence offered in the paper:** asserted, with references
- **References cited for it:** [1]–[4], [9]–[17]
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "A fundamentally different mechanism is therefore required to extend quantization beyond the rational numbers."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, a statement about what a new kind of quantisation would need
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-03
- **Text (verbatim):** "Whether the geometric organization of quantized elements can produce a quantized response with an irrational value remains an open question."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, a claim of novelty
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-24

### A-04
- **Text (verbatim):** "For a source and measurement configuration described by … the corresponding response can be written as Eq. 1"
- **Location:** p. 3, Eq. 1; SM Section A
- **Type:** model
- **Tier:** 1, a standard result of linear-network theory
- **Headline:** no
- **Evidence offered in the paper:** SM Section A, Eqs. S1–S6
- **References cited for it:** [20]
- **Supplementary material:** partly needed; available
- **Checklist items:** P-21

### A-05
- **Text (verbatim):** "We develop a method based on infinite geometric structures, in which a sequence of finite networks rapidly converges toward an infinite limit."
- **Location:** Abstract; p. 2
- **Type:** method
- **Tier:** 2, a design method within established network theory
- **Headline:** yes
- **Evidence offered in the paper:** Eq. 1; Fig. 2; SM Section B, Eqs. S7–S14; Table S1
- **References cited for it:** [20]
- **Depends on:** A-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15, P-21

## Group B: Network theory and finite-size convergence

### B-01
- **Text (verbatim):** "For the infinite square lattice, if all connections have the same resistance R0, the equivalent resistance between two nodes can be written as (a + b/π)R0, where a and b are rational numbers."
- **Location:** Fig. 1 caption, p. 3; Eq. S6, p. 12
- **Type:** model
- **Tier:** 1, a known result
- **Headline:** no
- **Evidence offered in the paper:** Eq. S6 for one pair of nodes; otherwise asserted
- **Supplementary material:** partly needed; available
- **Checklist items:** P-21

### B-02
- **Text (verbatim):** "the resulting value need not be rational even when all local circuit parameters are rational"
- **Location:** p. 4
- **Type:** model
- **Tier:** 1, follows from a worked example
- **Headline:** no
- **Evidence offered in the paper:** Eq. S6; Eqs. S11, S12
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15

### B-03
- **Text (verbatim):** "Therefore, the leading finite-size error is exponentially small, E_L ∼ 2√3R0(2 + √3)^−L."
- **Location:** p. 5; Fig. 2a, Fig. 2c; Eqs. S8–S11
- **Type:** model
- **Tier:** 2, a new closed form within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S8–S11; Fig. 2c
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15

### B-04
- **Text (verbatim):** "the specific structural design and node selection combine to suppress the contribution associated with the … mode, thereby removing the source of leading finite-size error"
- **Location:** p. 5; SM Section B, Eq. S10 and following text
- **Type:** interpretation
- **Tier:** 2, the mechanism offered for the exponential convergence
- **Headline:** no
- **Evidence offered in the paper:** Eq. S10 and the text after it
- **Depends on:** B-03
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15

### B-05
- **Text (verbatim):** "Therefore, the asymptotic form of the error is E_L ∼ −R0/L."
- **Location:** p. 5; Fig. 2b, Fig. 2c; Eq. S12
- **Type:** model
- **Tier:** 2, a new closed form within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Eq. S12; Fig. 2c
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15

### B-06
- **Text (verbatim):** "if we measure between two adjacent nodes on the same outer ring in Fig. 2a, then the general form of R_L will become [3 − √3/2 − 3/(2L) − √3/((2+√3)^L − 1)]R0"
- **Location:** p. 6; Eq. S13
- **Type:** model
- **Tier:** 2, a new closed form within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Eq. S13
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15

### B-07
- **Text (verbatim):** "Power-law decay is generally expected in general networks, particularly under periodic boundary conditions where … multiplied by an additional constant factor serves as the primary decay component"
- **Location:** p. 5–6; SM Section B, p. 13
- **Type:** model
- **Tier:** 2, a general statement drawn from examples
- **Headline:** no
- **Evidence offered in the paper:** Eqs. S12 and S13 (two one-dimensional examples); an argument about the k = 0 term
- **Depends on:** B-05, B-06
- **Supplementary material:** partly needed; available

### B-08
- **Text (verbatim):** "we identify a planar network whose normalized resistance converges to the irrational value √3"
- **Location:** Abstract; Fig. 3a, p. 6; Eq. S14, p. 13
- **Type:** model
- **Tier:** 2, a specific design within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a (continued fraction); Eq. S14; Table S1
- **Supplementary material:** partly needed; available
- **Checklist items:** P-15, P-24

### B-09
- **Text (verbatim):** "The calculated resistance of this finite network differs from the infinite-network limit by only approximately 4 × 10−6 in relative terms"
- **Location:** p. 6–7; Table S1, p. 14
- **Type:** quantity
- **Tier:** 2, a computed value the experiment's interpretation rests on
- **Headline:** yes
- **Evidence offered in the paper:** Eq. S14; Table S1
- **Depends on:** B-08
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15, P-24

### B-10
- **Text (verbatim):** "irrational forms involving the square root of any rational number can be obtained by adjusting the parameters"
- **Location:** SM Section B, Eq. S15, p. 14; p. 9
- **Type:** model
- **Tier:** 2, a generalisation of the design
- **Headline:** no
- **Evidence offered in the paper:** Eq. S15 and two worked parameter choices
- **Supplementary material:** fully needed; available
- **Checklist items:** P-15

### B-11
- **Text (verbatim):** "For instance, when the limiting value is rational, a well-designed network can converge to the exact value at a finite size."
- **Location:** Conclusion, p. 9
- **Type:** model
- **Tier:** 1, an elementary property of finite resistor networks
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Group C: Device and the measured value

### C-01
- **Text (verbatim):** "The corresponding quantized resistances provide experimentally accessible circuit elements with precisely defined rational values when expressed in appropriate resistance units"
- **Location:** p. 3
- **Type:** method
- **Tier:** 1, a standard property of quantum Hall plateaus
- **Headline:** no
- **Evidence offered in the paper:** asserted, with references
- **References cited for it:** [1], [4]
- **Supplementary material:** not needed
- **Checklist items:** P-22, P-23, P-25

### C-02
- **Text (verbatim):** "we implement a finite network with L = 4, constrained by the sample size and the practical difficulty of fabricating a large number of ohmic contacts"
- **Location:** p. 6; Fig. 3a; Fig. 4a inset; Fig. 4b inset
- **Type:** method
- **Tier:** 1, a description of the device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b inset (device pattern); Fig. 4a inset (photograph)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-18

### C-03
- **Text (verbatim):** "realize a finite approximation with high-precision geometric control"
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, a statement about fabrication
- **Headline:** no. It is in the abstract, but no conclusion of the paper depends on the precision of the geometry: the resistance of a quantum Hall element does not depend on its dimensions, and the realisation itself is claim C-02.
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-04
- **Text (verbatim):** "This establishes the accuracy of the measurement system and provides a reference for the network measurements under the same conditions."
- **Location:** p. 7; Fig. 4b (R_H points)
- **Type:** method
- **Tier:** 1, a control measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, R_H points at ν = 1, 2, 3, 4
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-9

### C-05
- **Text (verbatim):** "The measured normalized resistance is 1.735 ± 0.001 h/e² for a fully occupied Landau level in the designed pattern."
- **Location:** Abstract; p. 7; Fig. 4b (ν = 1 point)
- **Type:** quantity
- **Tier:** 2, the paper's central measured number
- **Headline:** yes
- **Evidence offered in the paper:** one point in Fig. 4b; no field sweep at ν = 1
- **Depends on:** C-02, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-8, P-9, P-10, P-18, P-20

### C-06
- **Text (verbatim):** "The measured value is slightly higher than the theoretical value, as expected because the finite ohmic contact resistance contributes positively to the measured value."
- **Location:** p. 7; repeated in the conclusion, p. 9
- **Type:** interpretation
- **Tier:** 2, the explanation of the difference between measurement and prediction
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7, P-22, P-23

### C-07
- **Text (verbatim):** "the observed deviation from the ideal value is dominated by experimental factors rather than by the finite size of the network"
- **Location:** p. 7
- **Type:** comparison
- **Tier:** 1, a comparison of two stated numbers
- **Headline:** no
- **Evidence offered in the paper:** Table S1 against the stated value and uncertainty
- **Depends on:** B-09, C-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-24

### C-08
- **Text (verbatim):** "The measured quantized resistance is consistent with the predicted limiting value with experimental accuracy."
- **Location:** p. 2; conclusion, p. 9 ("the experimental result agrees with the predicted behavior")
- **Type:** comparison
- **Tier:** 2, the agreement the paper's conclusion rests on
- **Headline:** yes
- **Evidence offered in the paper:** the ν = 1 value; Fig. 4a; Fig. 4b
- **Depends on:** C-05, C-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-7, P-13

### C-09
- **Text (verbatim):** "Measurements performed at 300, 600, and 1200 mK show that the quantized network resistance remains essentially unchanged over this temperature range."
- **Location:** p. 7; Fig. 4a
- **Type:** observation
- **Tier:** 1, read directly from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-20

## Group D: Scaling with filling factor

### D-01
- **Text (verbatim):** "the network resistance for the IQH states follows the same dependence with a slope smaller by a factor of √3"
- **Location:** p. 7; Fig. 4b
- **Type:** observation
- **Tier:** 1, a description of a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-02
- **Text (verbatim):** "The network data at ν = 1, 2, 3, 4 consistently follow this scaling relation, demonstrating that the irrational coefficient is a systematic consequence of the network structure rather than an isolated feature of a particular quantum Hall plateau."
- **Location:** p. 7; Fig. 4b
- **Type:** observation
- **Tier:** 2, the systematic test the paper offers
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, four R_n points; no values or uncertainties are tabulated
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-16, P-20, P-25

### D-03
- **Text (verbatim):** "The agreement across multiple integer filling factors provides a quantitative verification of the predicted irrational scaling."
- **Location:** p. 7; Fig. 4b
- **Type:** interpretation
- **Tier:** 2, what the scaling test is said to show
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### D-04
- **Text (verbatim):** "The corresponding Hall resistances remain consistent with the same 1/ν scaling established by the IQH states, indicating that the fractional states themselves are quantized with acceptable experimental uncertainty."
- **Location:** p. 7; Fig. 4b (triangles); Fig. S1
- **Type:** observation
- **Tier:** 1, read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1 (R_H trace); Fig. 4b
- **Supplementary material:** fully needed; available
- **Checklist items:** P-25

### D-05
- **Text (verbatim):** "the network resistances at these fractional filling factors deviate from the √3 scaling established by the integer states beyond the experimental uncertainty"
- **Location:** p. 7; Fig. S1; Fig. 4b (triangles)
- **Type:** observation
- **Tier:** 1, read from a figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1 (R_n trace); Fig. 4b
- **Supplementary material:** fully needed; available

## Group E: Significance and outlook

### E-01
- **Text (verbatim):** "Our experimental results extend the concept of quantization beyond rational values"
- **Location:** Abstract; title; Fig. 4 caption title ("Experimental observation of irrational quantization"); conclusion, p. 8–9
- **Type:** significance
- **Tier:** 3, would change what "quantised" is taken to mean
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4; the ν = 1 value; the convergence calculation of Table S1
- **Depends on:** B-08, B-09, C-05, C-08
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-12, P-13, P-24

### E-02
- **Text (verbatim):** "demonstrate that an irrational quantized response can be approached through a finite physical system"
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 3, the experimental demonstration behind the title
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a, Fig. 4b; the ν = 1 value; Table S1
- **Depends on:** B-09, C-05, C-08, D-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11, P-12, P-13, P-18, P-24

### E-03
- **Text (verbatim):** "Our results suggest that increasing the dimensionality of the structure may expand the range of irrational number limits accessible to the network."
- **Location:** Conclusion, p. 9
- **Type:** significance
- **Tier:** 1, a hedged suggestion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1 caption; Eq. S6
- **Depends on:** B-01
- **Supplementary material:** partly needed; available

### E-04
- **Text (verbatim):** "If contact resistance could be eliminated by replacing conventional ohmic contacts with artificial contacts based on density-mismatch junctions … more complex networks of edge currents might provide a more direct realization of the theoretical result."
- **Location:** Conclusion, p. 9
- **Type:** citation
- **Tier:** 1, an outlook resting on one reference
- **Headline:** no
- **Evidence offered in the paper:** reference only
- **References cited for it:** [21]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "The integer and fractional quantum Hall effects reveal…" | A-01 |
| Abstract 2: "This naturally raises the question…" | A-02, A-03 |
| Abstract 3: "Here we show that such a quantized response can emerge…" | B-08, E-01, E-02 |
| Abstract 4: "We develop a method based on infinite geometric structures…" | A-05 |
| Abstract 5: "Following this approach, we identify a planar network…" | B-08, C-02, C-03 |
| Abstract 6: "The measured normalized resistance is 1.735 ± 0.001…" | C-05 |
| Abstract 7: "Our experimental results extend the concept…" | E-01, E-02 |
| Conclusion, p. 8: "In this work, we have established a route toward irrational quantization…" | A-05, E-01 |
| Conclusion, p. 8: "The central idea is to encode the target value…" | A-05, B-08, B-09 |
| Conclusion, p. 9: "Although different structures and configurations can approach the same limit…" | B-03, B-05, B-06 |
| Conclusion, p. 9: "The asymptotic behavior of the network response near k = 0…" and "Thus, the rate of convergence can be optimized…" | B-04, B-07 |
| Conclusion, p. 9: "For instance, when the limiting value is rational…" | B-11 |
| Conclusion, p. 9: "Our results suggest that increasing the dimensionality…" | E-03 |
| Conclusion, p. 9: "For the structure studied here, the normalized resistance approaches √3, and the experimental result agrees…" | B-08, C-08, D-03 |
| Conclusion, p. 9: "The small positive deviation is consistent with the contribution of contact resistance." | C-06 |
| Conclusion, p. 9: "If contact resistance could be eliminated…" | E-04 |
| Conclusion, p. 9: "More broadly, our approach shows how the limiting properties of geometric networks…" | E-01 |
| Conclusion, p. 9: "Beyond this specific realization, the framework raises the possibility…" and "A sequence of finite systems may possess rational…" | B-08, B-09, E-01 |
| Conclusion, p. 9: "As shown in Supplementary Material, Section B and Eq. S15, different irrational quantization values are possible." | B-10 |
| Conclusion, p. 9: "Whether such asymptotic responses constitute a distinct form of quantization remains an open question." | E-01 (a question the paper leaves open; weighed in that block) |
| Conclusion, p. 9: "The convergence law may also provide an additional means of characterizing…" | B-03, B-05 (a suggestion built on those results) |

## Reading list for Phase 4

- [20] Cserti, Széchenyi, Dávid (2011): high priority in Phase 1; outside support for A-04 and A-05.
- [21] Yan et al. (2023): sole support for E-04.
- C-001 Ortolano, Abrate, Callegaro (2015): brought in by this review; A-03, E-01 and E-02 turn on it.
- C-003 Cserti (2000): brought in by this review; B-01 turns on it.
- C-004 Ahlers et al. (2009): brought in by this review; benchmark for C-06.
