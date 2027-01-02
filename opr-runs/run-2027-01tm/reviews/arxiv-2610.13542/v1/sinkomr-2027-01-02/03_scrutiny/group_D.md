# Group D

### D-01: Record responsivity of 10^4 µm/V

**Claim (verbatim).** "inhomogeneously strained macroscopic slabs of the topological insulator Bi2Se3 achieve a record-high nonlinear responsivity of 10⁴ µm/V" (Abstract)

**Internal evidence.** The headline number is E_yyy/E_yy² = 14.6e3 µm/V at 10 K (Fig. 2h). It is U_yyy L_y/U_yy², with L_y not stated. Raw data in the main text are at 30 K only. No uncertainty is given. From the 30 K raw data and Fig. 2h one infers L_y = 2.7 mm and L_x = 1.7 mm (calculation, see D-06). At 150-250 K, up to the quoted 200 K of Table I, values are 2.5e3 µm/V or less.

**Literature.** A search in this run found no larger value reported in this metric; the search was not exhaustive.

**Alternatives.** Any I² voltage (thermovoltage, contact rectification) counts in this metric (C-07). The metric is a ratio of voltages times a length of a device with non-uniform current, not a local material property.

**Standard practice.** Stated geometry, uncertainty, and exclusion of thermal and contact terms (P-3, P-6, P-9).

**Strongest reading.** On one slab at 10 K the apparent ratio for one channel reaches about 1.5e4 µm/V; its attribution to an intrinsic slab responsivity is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, Fig. 3, pp. 4, 9
- **Would settle it:** A four-probe bar cut from the same strained slab with known L, frequency-independent 2ω equal to DC, and raw 10 K data.
- **Summary:** The apparent value follows from one slab; geometry is unstated and thermal or contact terms are not excluded.

### D-02: Six orders above thin films

**Claim (verbatim).** "a six orders of magnitude boost compared to its thin-film counterparts." (Abstract)

**Internal evidence.** Table I compares 14.6e3 or 9.5e3 µm/V (10 K) with 0.75e-3 µm/V (20 K): ratios 1.9e7 and 1.3e7, that is seven orders. With the like-for-like yxx channel at 10 K (2.3e3) the ratio is 3e6.

**Literature.** He et al. measured a sheet nonlinear conductivity of 2.9e-12 A V^-2 m and σ = 2.5e-3 S at 10 K in a 20 QL film [C-001], giving E2/E1² = 1.2e-3 µm/V (calculation), consistent with the order of Table I. That is a transverse, surface-state response in a Hall bar.

**Alternatives.** The ratio compares a perimeter-contact voltage ratio, scaled by a simulated current ratio, with a local Hall-bar quantity.

**Standard practice.** Same definition, geometry and temperature (P-10).

**Strongest reading.** The apparent values are millions of times the film value; as a statement about material enhancement the comparison is not like-for-like.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; C-001
- **Would settle it:** A film and a slab measured in the same Hall-bar geometry.
- **Summary:** Numbers give 6.5 to 7 orders, but the quantities and geometries compared differ.

### D-03: Higher than any previous nonlinear Hall material

**Check.** Table I entries are all below 4.5e3 µm/V, so the apparent value exceeds the listed ones. A universal statement cannot be checked; a web search found nothing larger in this unit. Several Table I entries were not opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table I
- **Would settle it:** A systematic survey with one definition of responsivity.
- **Summary:** Exceeds the listed values; "any previously reported" cannot be verified.

### D-04: Maximum Uyyy of 14e3 at 10 K

**Check.** Fig. 2h agrees (14.6e3). The 10 K voltages are in Supplementary Fig. 12, not supplied, and L_y is unstated, so the value cannot be recomputed (P-11).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2h
- **Would settle it:** 10 K raw data and contact spacing.
- **Summary:** Plotted value matches the text; inputs are unavailable.

### D-05: Vanishing at 250 K

**Claim (verbatim).** "As the temperature increases, the responsivity decreases, eventually vanishing at about 250 K." (p. 5)

**Internal evidence.** Fig. 2h at 250 K: E_yyy ≈ 1.4e3 and E_xxx ≈ 1.4e3 µm/V, not zero; E_xxx rises from 10 to 50 K rather than decreasing. Only the transverse values become small (0.2 to 0.4e3).

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Uncertainties at high temperature (P-3).

**Strongest reading.** Responsivities mostly fall with temperature; longitudinal values remain about 1.4e3 µm/V at 250 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2h
- **Would settle it:** Values with error bars at 250 to 300 K.
- **Summary:** Longitudinal values are about 1.4e3 µm/V at 250 K, not vanishing.

### D-06: Current-density scaling factors

**Claim (verbatim).** "we extracted the local electrical current densities between the corresponding contact pairs [Supplementary Fig. 10] and utilized them as scaling factors to calculate the true nonlinear responsivities" (p. 4)

**Internal evidence.** Methods give E_ijj/E_jj² = U_ijj L_i²/((δU_jj)² L_j), δ = 0.268 (x), 0.528 (y). Reconstruction (calculation): longitudinal values in Fig. 2h and raw voltages give L_y = 7.5e-3 × (0.93e-3)²/2.4e-6 = 2.7 mm, L_x = 3.3e-3 × (0.298e-3)²/0.17e-6 = 1.7 mm. The plotted transverse values at 30 K (6.5e3, 1.1e3) are reproduced by δ² U_ijj L_j²/(U_jj² L_i): 7.0e3 (7 % high) and 1.1e3 (with U_xx = 0.319 mV, scaled to the 60 mA of U_yxx). The printed formula gives 2.3e4 and 8.2e5. So the figure follows the prose (driving field underestimated, E_jj = U_jj/(δ L_j)) and the printed equation has δ and the lengths misplaced. δ² changes the transverse values by 3.6 and 13.9 times and rests on an unavailable simulation.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Correct equations, L_i, and an uncertainty on δ (P-2, P-3, P-11).

**Strongest reading.** The plotted transverse values include a factor δ² from a simulation; "true" local values are not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods equations; Fig. 2e-h
- **Would settle it:** Corrected equations, contact spacings, δ with uncertainty and Supplementary Fig. 10.
- **Summary:** The printed equations do not reproduce the plotted values; δ enters squared.

### D-07: Longitudinal needs no scaling

**Claim (verbatim).** "because the longitudinal linear and nonlinear voltages are obtained from the same pair of electrical contacts, no additional scaling is required to determine the longitudinal responsivity." (p. 4)

**Internal evidence.** Sharing contacts does not cancel geometry. U1 integrates the linear field along a path; U2 is the response of the whole sample to distributed or localised nonlinear sources, and E2/E1² = U2 L/U1² still needs a uniform field over a known L. The paper itself finds the current strongly non-uniform (δ = 0.27 to 0.53).

**Literature.** None.

**Alternatives.** A nonlinear source at one contact appears in U2 without any relation to the field between the sense contacts.

**Standard practice.** A forward model of the 2ω potential, or a bar geometry (P-6).

**Strongest reading.** The longitudinal ratio is an apparent device quantity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 4, 9
- **Would settle it:** Nonlinear simulation of the contact geometry, or four-probe bars.
- **Summary:** Same contacts do not make a non-uniform-field ratio a local responsivity; the headline value rests on this.

### D-08: Table I row for this work

**Claim (verbatim).** "Bi2Se3 slab (this work) 200 9.5 × 10³ @ 10 K 14.6 × 10³ @ 10 K" (Table I)

**Internal evidence.** The columns are headed E_yxx/E_xx² and E_xxx/E_xx². In Fig. 2h at 10 K, E_yxx = 2.3e3 and E_xxx = 2.7e3; 9.5e3 is E_xyy and 14.6e3 is E_yyy. Also, T_max is 200 K while Fig. 2h and the text run to 250 K.

**Literature.** None.

**Alternatives.** A relabelling of x and y for the table would explain it but is not stated.

**Standard practice.** Consistent component labels (P-10).

**Strongest reading.** The two numbers are the y-drive transverse and longitudinal values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2h
- **Would settle it:** Corrected column assignment.
- **Summary:** Table values belong to the y-drive channels, not the components named in the headers.

## Group D summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-07
- Registry changes made in this phase: none
