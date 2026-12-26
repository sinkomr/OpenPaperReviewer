# Phase 3: Scrutiny, group C (adhesion energy and shear strength)

### C-01: TID adhesion energies

**Claim (verbatim).** "Adhesion energies were calculated as Γ0nm = 13.4 ± 3.1 J/m2 , Γ1nm = 18.4 ± 3.1 J/m2 , and Γ25nm" (Results, p. 13)

**Internal evidence.** Fig. S2 boxes give 12.7±2.28, 18.6±3.10, 36.7±4.31 and 32.9±3.47 J/m²; Table 2 gives 13.4±3.1, 18.4±3.1, 36.7±3.3, 32.9±3.5. The SI text says α = 6.5e-4 (native) and 9.0e-4 (artificial) were used; the figure legends give 7.0e-4, 1.2e-3, 1.7e-3 and 1.45e-3. Evaluating Eq. 2 with the legend α and the reviewer's h (nominal Al plus ALD) and Voigt E′ gives about 12, 20, 32 and 32 J/m²; with the SI-text α it gives about 11, 15, 17 and 20 J/m². So the legend α roughly reproduce the reported values and the SI-text α do not. The envelope is set within 10 % of the lowest data points, with the fitted subset chosen by the analyst.

**Strongest reading.** Lower-envelope TID estimates with the Fig. S2 α rank 0 < 1 < 10 ≈ 25 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S2; paper: SI Sec. 3; paper: Table 2
- **Would settle it:** A stated, automatic envelope rule with bootstrap intervals, and one consistent set of α, h, E′ and Γ.
- **Summary:** Model estimates from hand-set envelopes; text, figure and SI give different values or α.

### C-02: 2.7-fold adhesion energy

**Claim (verbatim).** "for the 10 nm interlayer, a 2.7-fold higher adhesion energy" (Abstract)

**Internal evidence.** 36.7/13.4 = 2.74; with Fig. S2 values 36.7/12.7 = 2.89. The quoted spreads at their extremes give about 2.0–3.9. **Alternatives.** At 10 nm fracture runs inside polyimide (Fig. 6) with visible substrate curvature, so the number reflects a different failure path plus inelasticity, evaluated with a different h and E′ against an elastic model. The SI-text α values would give about 1.6.

**Strongest reading.** The TID-model parameter for 10 nm is several times that of the reference under the Fig. S2 analysis, and its buckles are smaller.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Fig. S2; paper: Fig. 6
- **Would settle it:** An independent adhesion test (peel or stressed overlayer) on 0 and 10 nm, and one resolved set of α values.
- **Summary:** A TID-model ratio of about 2.7–2.9 is obtained, but it is not established as a ratio of Al–polyimide interface adhesion energies.

### C-03: Γ is a lower bound

**Claim (verbatim).** "This value is a lower bound, as the TID model does not account for plastic substrate deformation." (Conclusion, item 4)

Plastic work does add to the energy needed to fracture, but Γ here is inferred from residual buckle height and width, not from an energy balance. In Eq. 1 a larger δ at given b gives a larger α and Γ. Permanent substrate curvature under the buckle (Fig. 6 A i), if it enters the AFM-measured δ, would bias Γ upward. No model or measurement separates the two effects.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6A; paper: Eq. 1
- **Would settle it:** Finite-element simulation of the elastoplastic buckle, or δ compared with the true delamination opening from cross-sections.
- **Summary:** The sign of the bias is not established; substrate uplift and residual plasticity can raise δ and so inflate Γ.

### C-04: Γ increases with thickness

**Claim (verbatim).** "Where Γ can be determined, the calculated adhesion energies (Table 2) increase with interlayer thickness" (Discussion, p. 28)

The sequence 13.4, 18.4, 36.7, 32.9 rises up to 10 nm; 25 nm is nominally lower, with overlapping quoted spreads. The paper itself calls 10 nm the highest and discusses the 25 nm offset on the same and next page.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2
- **Would settle it:** Reword as rising to 10 nm and level thereafter.
- **Summary:** Rises to 10 nm; 25 nm (32.9) is not above 10 nm (36.7), as the paper notes itself.

### C-05: reference matches literature

**Claim (verbatim).** "The 0 nm reference system is comparable to literature 35 (13.4 ± 3.1 J/m2 vs. 12 ± 3 J/m2 )" (Discussion, p. 28)

The abstract of ref. 35 concerns thermal stability and states no adhesion energy [C-006]. The full text could not be opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-006
- **Would settle it:** Give the location of the value in ref. 35.
- **Summary:** The full text of ref. 35 was not reached and its abstract gives no adhesion energy.

### C-06: 35 percent higher shear strength

**Claim (verbatim).** "substantially improves adhesive characteristics of the system (≥35% higher interfacial shear strength" (Abstract)

**Internal evidence.** Table 2 itself gives +36 % (5 nm) and +45 % (10 nm). Eq. 3 with λ, σmax and nominal h = 140 nm gives 42.0 (0 nm), 51.2, 48.2, 55.1, 55.9, 42.5 MPa against printed 42, 54, 47, 57, 61, 43. For 5 and 10 nm the gain is +31 and +33 % at nominal h, +33 and +38 % with Table S1 Al thickness, and +38 and +47 % if h includes the interlayer. h is not stated, and none of these three choices reproduces the whole column, so whether "≥35 %" holds depends on an unreported input. The values are 42±14, 57±21, 61±18: differences under one combined spread. The meaning of ± and N are not given; if SD, standard errors would be smaller.

**Alternatives.** Spacing of partial-depth features (ductile systems) is not comparable with through-thickness spacing (C-07).

**Strongest reading.** Central τ estimates for 5 and 10 nm are roughly 30–45 % above the reference; the difference is not shown to be resolved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Eq. 3; paper: Table S1
- **Would settle it:** Per-condition spacing lists with N, the h used, and a confidence interval on the ratio from the three samples.
- **Summary:** The gain is 31–47 % depending on the unstated h, and the quoted spreads are as large as the effect.

### C-07: shear strength for all systems

**Claim (verbatim).** "τIF SS can be evaluated for the full thickness series — making it the more inclusive descriptor of interface quality in this work." (Discussion, p. 27)

**Internal evidence.** The text defines τ from the average saturation spacing of through-thickness cracks, yet reports λ_def for 0.14, 5 and 10 nm, a set that includes shallow features below the 15 % depth criterion (light blue arrows, Fig. 7). Saturation is assumed from a single strain of 40 %. When failure is cohesive in polyimide, τ reflects the substrate, not the Al/interlayer interface.

**Strongest reading.** A crack-and-deformation spacing descriptor exists for all six.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results; paper: Discussion, p. 27; paper: Fig. 7
- **Would settle it:** Spacing against strain to show saturation, with λ from through-thickness cracks only, for all six.
- **Summary:** A number can be computed for all six, but for the ductile ones it uses spacing of partial-depth deformations, not saturated through-thickness cracks.

### C-08: shear strength near polyimide yield

**Claim (verbatim).** "All measured τIF SS values are in the order of" (Discussion, p. 32)

The statement is only one of order of magnitude. The 40 MPa estimate was not checked against ref. 84 beyond its abstract; hardening at large strain would raise the polymer flow stress.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Discussion
- **Summary:** An order-of-magnitude comparison, 42–61 MPa against about 40 MPa, is fair.

### C-09: ALD layer improves adhesion

**Claim (verbatim).** "introduction of an ALD wetting layer with controllable morphology at the Al-PI interface substantially improves adhesive characteristics" (Abstract)

**Internal evidence.** Every ALD condition has a later electrical onset than the reference. But τ is 47±14 (1 nm) and 43±15 MPa (25 nm) against 42±14, and both buckle like the reference in Fig. 10A. The reference was deposited under conditions the paper calls non-ideal, and Fig. 11 shows literature Al/PI with buckles as small as the best ALD cases.

**Best reply.** Every ALD thickness has later crack onset, far lower R/R0 than the reference, and higher Γ where measured (25 nm: 32.9 against 13.4 J/m²). This is why the claim survives in part.

**Strongest reading.** Against this room-temperature reference, one-cycle, 5 nm and 10 nm interlayers give later electrical failure and smaller buckles.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 2; paper: Fig. 8; paper: Fig. 11
- **Would settle it:** The same comparison against an optimized Al/PI reference made in the same tool.
- **Summary:** Clear at 0.14, 5 and 10 nm against a non-ideal reference; 1 and 25 nm stay brittle with little τ gain, though electrical response and Γ improve.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
