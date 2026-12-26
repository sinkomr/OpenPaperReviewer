# Group D: Proposed designs

### D-01: LTspice verification

**Claim (verbatim).** "The designs were modeled in LTspice to verify the expected quantized resistances" (Sec. II.A)

**Internal evidence.** No netlist or output is shown. I recomputed the star-mesh values by hand formulas (7662, 775, 631, 77,173, 7741, 889, 78, 778, 7750 RH) and they agree.

**Literature.** [18], [19] are SPICE modelling references; not opened.

**Alternatives.** None apply.

**Standard practice.** P-1.

**Strongest reading.** The nominal values are right whether or not simulated.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II.A
- **Would settle it:** The netlists and simulated values.
- **Summary:** Simulation output is not shown.

### D-02: In-text P(A) values of the supplement

**Claim (verbatim).** "𝑃(𝐴)sub,4 = ... ≈ 7.6765 × 10−11 ." (SM p. 33)

**Internal evidence.** Recomputing from the paper's windows and determinants reproduces Table S1, not the text. Text against recomputed: series n = 4 7.68e-11 vs 7.68e-8; schemes I-III 2.04e-12, 3.11e-12, 1.69e-12 vs e-9; ladder series 1.47e-14 vs 1.47e-11; star-mesh 3.41e-15 vs 3.41e-12; DSB-optimized 5.16e-16 vs 5.16e-12; Design 2B Y-Δ 2.71e-16 vs 2.70e-14. The "28.5-fold improvement" is 2.85-fold. The ratios 37.7, 45.4, 4.31 and the main-text 2.85 are right.

**Literature.** None.

**Alternatives.** Typographical exponent slips.

**Standard practice.** P-2 not met.

**Strongest reading.** Table S1 is correct; the in-text values listed are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM pp. 33-39 against Table S1 p. 40
- **Would settle it:** Correcting the exponents and the 28.5 factor.
- **Summary:** Many supplement exponents are wrong by 10^2 to 10^4; Table S1 is right.

### D-03: Ladder design: 2.85× and above 5σ

**Claim (verbatim).** "In the first five-partition architecture (Fig. 1 (c)), even though a 2.85× improvement is predicted for star-mesh over subarray-only measurements, all SPQR criteria are predicted to exceed the 5σ proposed confidence level" (Sec. IV.C)

**Internal evidence.** The numbers reproduce (1.469e-11 / 5.157e-12 = 2.85; the other star-mesh set gives 4.31). But every protocol the text describes for this design uses a path that ends at an internal node, A or B (series: 2+4, 2+5; star-mesh: Δ2 with 2+4 or 2+5). Neither Fig. 1c nor the layout (Fig. 1-SM b) gives these nodes a contact. The spare contacts of each shunt element lie on the far side of that element: a quantum Hall element has resistance RH between any two of its contacts, so as current terminals they add one RH. They can reach a node only as voltage taps, with three or more terminals, which does not give Δ2 on a two-terminal bridge. Series-only sets on the four external terminals do exist; the best I find gives P ≈ 6e-9 at the stated floors and µ = 1 Ω, still beyond 5σ but about 400 times the quoted 1.47e-11.

**Literature.** Floors: B-02.

**Alternatives.** None apply.

**Standard practice.** P-2: a contact list would be good to have.

**Strongest reading.** Five-partition levels beyond 5σ are reachable at the stated floors; the 2.85× figure applies to measurement sets the design as drawn does not offer to a two-terminal bridge.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, SM pp. 35-37, Table S1, Fig. 1-SM
- **Would settle it:** A contact for nodes A and B, or protocols on the external terminals only.
- **Summary:** Arithmetic reproduces, but the listed protocols need internal nodes that the design does not bring out.

### D-04: Multi-tier design reaches similar levels

**Claim (verbatim).** "In the second five-partition topology (Fig. 1 (d)), similar heightened levels of SPQR criterion are attainable merely by measuring a high number of partitions." (Sec. IV.C)

**Internal evidence.** |det| = 2, 11,904 and 38,807,026 reproduce, and every Table S1 value for this design is beyond the 5σ level (P far below 6e-7). Here the star-mesh sets give larger P than the series set: 6.4e-17 and 2.7e-14 against 1.4e-18, factors of 46 and 19,000, partly because the series set is all CCC while the star-mesh sets include DSB paths. The text does not say so.

**Literature.** None.

**Alternatives.** None apply.

**Standard practice.** P-2.

**Strongest reading.** As written, under the stated floors and µ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** True as a statement about levels, with series-only doing better than star-mesh.

### D-05: Single chips with six-decade outputs above 5σ

**Claim (verbatim).** "single-chip devices can simultaneously deliver decadic resistance outputs spanning up to six orders of magnitude while exceeding the proposed 5σ metrological reliability threshold." (Sec. V)

**Internal evidence.** The nominal values are right (some are a few percent from a decade, as the SM states), but in the six-decade ladder (Design 2A) the 100 kΩ and 10 MΩ outputs end at internal nodes that have no contact (D-03), so as drawn they are not two-terminal outputs; the 100 kΩ one could be read with a voltage tap. "Simultaneously" means on one chip: different outputs need different grounding states. The 5σ part assumes floors not reached here (B-02) and µ = 1 Ω (A-06). For the four-partition design, µ = 0.1 Ω raises the four-partition P(A) to 7e-6 (star-mesh, scheme I) and 1.6e-4 (series), by direct integration, both above the 5σ level of about 6e-7.

**Literature.** None.

**Alternatives.** None apply.

**Standard practice.** P-4, P-10.

**Strongest reading.** The nominal networks give near-decade values over five to six orders; they would pass 5σ if the assumed floors were reached and µ were 1 Ω.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-06, B-02
- **Basis:** paper: Fig. 1b-d, SM pp. 32-40
- **Would settle it:** Projections over a range of µ and floors, with floors demonstrated at each resistance.
- **Summary:** Resistance range holds; the 5σ part is conditional on unestablished floors and fault scale.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
