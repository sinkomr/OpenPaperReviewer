# Group C: XMCD and micromagnetics

### C-01: Parallel alignment below compensation

**Check.** Fig. 5 (x = 0.19): the Tb loop is inverted, as expected when Co sets the TbCo net moment, and the Sm loop carries a switching step with the sense of Co. Sm sits only in the bottom layer, so part of the SmCo moment switches with the TbCo net moment. With Co-Co coupling and Co dominance on both sides this means parallel net moments. The signal is layer-averaged, so "at the interface" relies on that coupling picture.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Element-specific switching signs at x = 0.19 fit parallel net moments.

### C-02: Antiparallel alignment above compensation

**Claim (verbatim).** "Above the TbCo compensation point, this alignment becomes antiparallel, due to the dominating Co-Co exchange interaction across the interface." (Abstract)

**Internal evidence.** Fig. 6, x = 0.25, D = 20 nm: the Tb loop is positive, the Co loop has a large switching step of the opposite sense on the SmCo slope, and the Sm loop steps downward at +0.85 T. Sm is present only in the bottom layer, so part of the SmCo moment reverses against the Tb-dominated TbCo net moment. This is direct element-specific evidence.

**Literature.** Co-Co dominated exchange in amorphous SmCo and its action across interfaces is reported in [C-008]; Alebrand et al. place x above 22% on the Tb-dominated side at room temperature [C-005].

**Alternatives.** Dipolar coupling cannot give this ordering in extended uniform layers (C-06). A common artefact such as a field-dependent background gives a smooth slope, not a switching step.

**Standard practice.** P-7: the sign at the Sm edge is the key control and it is present.

**Strongest reading.** As written, for the composition and thickness measured (x = 0.25).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6; C-005; C-008
- **Summary:** The Sm-edge step reverses sense above compensation, as Co-Co coupling requires.

### C-03: What the simulations "reveal" about the coupling

**Claim (verbatim).** "the simulations reveal that the key difference between bilayers with x < xcomp and x > xcomp is that above the compensation point, Co-Co exchange interactions dominate at the SmCo-TbCo interface" (Sec. IV)

**Internal evidence.** Page 13: the interlayer exchange "was rescaled by a factor of -1 for x = 0.25", because TbCo is modelled as a ferromagnet. The antiparallel coupling is an input. The simulations show that the data need it, within this model. Co-Co exchange dominates in both composition ranges; what changes above compensation is which sublattice sets the net moment.

**Literature.** [C-008] supports Co-Co dominance.

**Alternatives.** Not applicable.

**Standard practice.** P-20.

**Strongest reading.** With the XMCD signs, the data require antiparallel net moments above compensation, and the model reproduces them only with a negative interlayer coupling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13; Sec. IV
- **Would settle it:** Wording that credits the XMCD data and states the sign as imposed; or a two-sublattice model that produces it.
- **Summary:** The sign was put into the model, so the simulation tests it only by the need for it.

### C-04: Simulations as a credible model of switching

**Claim (verbatim).** "Micromagnetic simulations reproduce the key features in selected experimental element-specific M (H) loops, and thus provide a credible model of the remanent magnetization structure and magnetic switching behavior within the bilayers." (Sec. IV)

**Internal evidence.** Reproduced: polarity of loops, loss of hysteresis at D = 5 nm, growth of Hc with D, a switching step in Sm. Not reproduced, x = 0.25: the Tb coercivity is about 0.49, 0.57 and 0.63 T in the simulation at D = 8, 9, 10 nm against about 0.2 T or less, 0.13 and 0.22 T measured (±0.05 T), a factor of roughly 2.5–5; the measured Co loops at 9 and 10 nm are butterfly-shaped, reaching full scale near zero field, and the simulated loops are sheared open loops with jumps near ±0.6 T. The paper acknowledges differences in saturation field, coercivity and tilt, but not the Co loop shape. Parameters are hand-adjusted until a qualitative match, with a different set for each x (the nominally identical SmCo layer has Ku 0.5 and 1 ×10^4 J/m^3) and an imposed 4 nm low-anisotropy region. XMCD coercivities also differ from PMOKE: about 0.27 T (MgO, x = 0.19, 20 nm, Fig. 5) against about 0.65 T (Si, same nominal x and D, Fig. 3).

**Authors' reply.** The claim speaks of "key features" in "selected" loops, and p. 13 itself reports the perpendicular coercivity discrepancy. That covers part of the gap. It does not cover the second half of the sentence, a credible model of "magnetic switching behavior", for loops whose Co shape is not reproduced and not discussed.

**Literature.** The simulation code is [C-012]. Cain and Kryder propose a depth-varying TbCo anisotropy in a related bilayer [C-007].

**Alternatives.** Other parameter sets or depth profiles may fit as well; no sensitivity study is shown. Lateral domain nucleation, omitted here, plausibly controls the 8–12 nm loops, so the remanent state there may be a domain state and not the uniform spiral of Fig. 7.

**Standard practice.** P-18, P-19, P-20: a stated fit criterion, parameter sensitivity, measured Ku, and domain-capable simulation size.

**Strongest reading.** A macrospin-chain-like model with adjusted parameters reproduces the polarities and thickness trend, and gives a plausible depth profile for the thickest (20 nm) bilayers.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 6; p. 13
- **Would settle it:** Simulations with domains and two sublattices, or depth-resolved measurement (polarized neutron reflectometry or resonant x-ray reflectivity) of the 20 nm and 9 nm bilayers.
- **Summary:** Agreement holds for polarities and thick films; it fails in coercivity and Co loop shape at 8–10 nm for x = 0.25.

### C-05: Simulated rotation depth against Dc

**Claim (verbatim).** "This is in line with the experimental critical thickness values of 6.6 nm and 7.2 nm for bilayers with x = 0.19 and x = 0.24" (Sec. III B, p. 14)

**Internal evidence.** The simulated rotation spans 6–8 nm. It depends on the imposed 4 nm low-anisotropy region and on A and Ku chosen to match the loops, so it is not an independent prediction. The second comparison is x = 0.25 (model) against x = 0.24 (data), whose plotted fit gives 7.7 nm (A-05). Dc was measured on Si; the parameters were tuned to loops from MgO whose coercivities differ.

**Literature.** No source needed.

**Alternatives.** Agreement can follow from the tuning.

**Standard practice.** P-20.

**Strongest reading.** The two lengths are of the same size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 14; Fig. 7; Table I
- **Would settle it:** A prediction of Dc from parameters measured independently.
- **Summary:** Same order of length, but not an independent check.

### C-06: Dipolar coupling favours parallel moments

**Claim (verbatim).** "Dipolar interactions between net moments, mTbCo and mSmCo , favor parallel alignment at the interface." (Sec. III B, p. 15)

**Internal evidence.** Asserted. For laterally extended uniform layers the demagnetising field of a layer is −Mz inside it and zero outside, and in-plane magnetisation makes no stray field. The energy µ0/2 ∫Mz² dz does not depend on the relative sign of the two layers, so uniform extended layers have no interlayer dipolar coupling. Coupling needs lateral structure (domains, edges, roughness), and its sign depends on that structure.

**Literature.** Textbook magnetostatics; not checked against a source.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Stray fields of domains or roughness can couple the layers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 15
- **Would settle it:** State the geometry (domains, roughness) that gives the coupling, with an estimate of its energy per area.
- **Summary:** Uniform extended layers have no interlayer dipolar term.

### C-07: Ku values near the literature value

**Check.** From Table II: Ku2 = 1.8 and 2.0 ×10^5 J/m^3 are 4.5 and 5 times 4 ×10^4; Ku1 = 4 and 2.5 ×10^4 are comparable. The quoted reference value [C-007] could not be checked beyond the abstract.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratios are within the stated bounds.

### C-08: Only one literature Ku value

**Claim (verbatim).** "only one literature value could be found, for a single x value" (Sec. III B, p. 13)

**Internal evidence.** Asserted.

**Literature.** Ref. 13 of the paper plots anisotropy field and Ms against TbCo composition, and states an anisotropy constant of 3 ×10^6 erg/cm^3 (3 ×10^5 J/m^3) for x = 0.23, where the field reaches 6 T [C-005]. So a second literature value exists, and others follow from the plotted fields and magnetizations. The stated value is of the same order as the Ku2 used, which helps the paper.

**Alternatives.** Those films differ in growth conditions and thickness, which may be why they were not used.

**Standard practice.** Not applicable.

**Strongest reading.** Few directly comparable values exist.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005
- **Would settle it:** Compare Table II with the values in ref. 13.
- **Summary:** A cited paper gives another Ku value and anisotropy fields against composition.

### C-09: Ferromagnet approximation away from Tcomp

**Check.** Alebrand et al. give Tcomp below room temperature for x < 22% and above it for 22–30% [C-005]. The limits 250 K and 350 K are attributed to ref. 5, of which only the abstract was read [C-006]. The approximation does not capture unequal sublattice responses, which C-03 and C-04 address.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Both compositions are on known sides of compensation.

### C-10: Simulated saturation field set by KuSmCo

**Claim (verbatim).** "The saturation field H s , determined primarily by the SmCo anisotropy constant KuSmCo , is obviously lower for the simulated curves." (Sec. III B, p. 13)

**Internal evidence.** The simulated curves do saturate lower. But with Table II the perpendicular hard-axis field of the SmCo layer is µ0Ms + 2Ku/Ms: µ0Ms = 4π×10^-7 × 5.2×10^5 = 0.653 T and 2Ku/Ms = 0.019 T (x = 0.19) or 0.038 T (x = 0.25). Shape anisotropy sets more than 90% of it; Ku does not. In the bilayer the coupling to TbCo also moves the saturation field (the simulated x = 0.25 loops, with antiparallel coupling, are still curving above 0.69 T in Fig. 6), but the Ku contribution stays 0.02–0.04 T. Reaching 1.9 T, where the data are still not saturated, would need Ku ≥ (1.9 − 0.653) × 5.2×10^5 / 2 = 3.2×10^5 J/m^3, 30–65 times the values used (an estimate for an isolated SmCo layer).

**Literature.** No source needed.

**Authors' reply.** Ms was measured, so KuSmCo is the only SmCo parameter left to adjust. That explains why it was varied, not that it determines Hs: a change within the range used moves Hs by about 0.02 T.

**Alternatives.** The unsaturated slope in the data may partly be a field-dependent background of the substrate luminescence signal (hypothesis), or Ms or the effective anisotropy of SmCo differ from the values used.

**Standard practice.** P-18.

**Strongest reading.** The simulated saturation field is lower than the experimental one.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II; p. 13
- **Would settle it:** XMCD loops of a bare SmCo film on MgO to 1.9 T; VSM hard-axis saturation field of SmCo.
- **Summary:** At the stated parameters KuSmCo contributes at most 0.04 T to the saturation field, so it does not set it.

### C-11: Loop tilt attributed to domains

**Check.** A hedged explanation whose supporting images are in the unsupplied supplement; no domain simulation was run.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 13
- **Would settle it:** Field-dependent Kerr images of the tilted-loop samples.
- **Summary:** Evidence not available.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02, C-04
- Registry changes made in this phase: none
