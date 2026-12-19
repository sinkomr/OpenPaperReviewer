# Group E: Loop shift and exchange bias

### E-01: Loop shifts at 175 K of +50, −55, <10 and <10 Oe

**Check.** Table 1 and Fig. 11 give +48 (4 nm), −55 (2 nm), +7 (6 nm), −10 (10 nm) Oe, and the loops in Fig. 6a show the blue (4 nm) loop displaced to positive field. The values are from one loop per stack at one temperature below the blocking range, with no repeat and no stated uncertainty. The magnet offset the paper later invokes (about 20 Oe, E-02) is of the same order as the smaller values, and its sign need not be the same for loops taken after different histories.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The values agree between text, Table 1, Fig. 11 and Fig. 6a; no repeat or uncertainty.

### E-02: Shifts up to 380 K are the magnet's remanent field

**Check.** Fig. 11 shows 9–18 Oe at 380 K for 2 and 4 nm. Attributing them to a remanent field of a superconducting magnet after sweeping to 6 kOe is ordinary and plausible. But the offset was not measured (no reference sample of known zero shift), and the paper uses it at once as the "field offset" that makes the 6 and 10 nm shifts insignificant, while treating the 48 and −55 Oe shifts at 175 K as real. A 2 to 3 times larger shift than the offset, with the 2 nm and 4 nm shifts of opposite sign, is not the same thing as an offset-free measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** Plausible, but the offset that decides which shifts count is not measured.

### E-03: The loop shifts arise from exchange coupling to the antiferromagnetic surface oxide

**Claim (verbatim).** "The loop shifts arise from exchange coupling between the metallic top Co and the antiferromagnetic surface oxide" (Sec. 3.2.3, p. 9)

**Internal evidence.** The evidence is the presence of an oxide on the 10 nm stack (A-05), the disappearance of the shift between 175 and 250 K, the largest positive shift in the stack with the thinnest remaining top Co, and the standard exchange-bias picture. Against it: the stacks were zero-field cooled, so no bias direction was set (the paper suggests the remanent magnetization does it); the 2 nm stack shifts the other way by a larger amount and the paper leaves that open (E-07); the shift is measured once per stack, 48 Oe against an unmeasured offset of order 20 Oe; no field-cooled loop, training, cooling-field dependence or capped control is shown; the loop at 175 K is taken at one temperature and the disappearance is bracketed by 175 and 250 K only; the oxide's chemical state is a Co²⁺ component without O 1s (A-05) and is taken to be antiferromagnetic CoO; and C-03 shows that the layer moments and loop shape do not fit a top-layer-only origin of the coercivity. The paper's last sentence concedes that field-cooled loops "would also establish the sign of the bias and the oxide pinning", but Sec. 3.2.3 and the Conclusion state the attribution as fact.

**Literature.** [59, 60, 67–74] are cited for the mechanism (records; not opened). Ambrose and Chien [75] (abstract, C-002) concern the Néel temperature of CoO in CoO/SiO2 multilayers, not pinning of Co.

**Alternatives.** Magnet remanent-field offset; a loop displaced by the sequential switching of two layers of different moment and coercivity after an uncontrolled history; interfacial exchange at buried Co/Ir or Si/Co interfaces; magnetostatic effects.

**Standard practice.** Field-cooled loops from above the blocking temperature in both field directions, with the shift above the instrument offset and its reproducibility (P-28).

**Strongest reading.** The 4 nm stack shows a loop shift of +48 Oe at 175 K that is not present at 250 K and is larger than the offset the paper attributes to the magnet. An exchange-bias origin is a reasonable hypothesis; it is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Sec. 3.2.3, p. 9–10; Fig. 11; Table 1; Fig. 6a
- **Would settle it:** Field-cooled loops in both field polarities, with and without the oxide (a capped or etched stack), on at least two samples per thickness.
- **Summary:** One zero-field-cooled loop per stack; opposite-sign shift in the 2 nm stack; no field-cooled loop or oxide-free control.

### E-04: The oxide's blocking temperature lies below the bulk Néel temperature as expected for a ~2 nm oxide

**Check.** The paper brackets the blocking range by two temperatures, 175 and 250 K. Ambrose and Chien [75] (abstract, C-002) report a finite-size reduction of the Néel temperature of CoO layers in CoO/SiO2 multilayers (shift exponent 1.55). This supports the direction of the argument. It concerns the Néel temperature of isolated layers, not the blocking temperature of an oxide exchange-coupled to Co, which depends also on grain size and anisotropy.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The cited work supports a lower ordering temperature for thin CoO; the 175–250 K blocking range rests on two temperatures.

### E-05: Pinning is strongest at 4 nm, where 2.2 nm of magnetic Co remains

**Check.** If pinning scales as 1/ttop, the 2 nm stack (ttop = 0.2 nm in Table 1) should carry the largest shift, 11 times the 4 nm value; the observed −55 Oe is about equal in magnitude and opposite in sign, and the paper leaves it open (E-07). The "strongest for 4 nm" statement therefore holds for positive shifts only, and the 1/t scaling is applied with ttop values of ±0.4 nm or more uncertainty (A-07, B-07). The 1/t dependence is the ordinary result for ferromagnetic thickness [59, 76] (records only; C-010, C-016).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-08
- **Summary:** The 4 nm stack has the largest positive shift; the thinnest top layer does not follow the 1/t trend.

### E-06: Shifts of 14 and 7 Oe expected for 6 and 10 nm

**Claim (verbatim).** "so the same coupling would shift their loops by only about 14 and 7 Oe" (Sec. 3.2.3, p. 9–10)

**Internal evidence.** The sentence before it says the top layers of the 6 and 10 nm stacks are "3.5 and 7 times thicker than that of the 3 nm stack". The series has no 3 nm stack. With Table 1's ttop values (2.2, 4.2, 8.2 nm) the ratios to the 4 nm stack are 4.2/2.2 = 1.9 and 8.2/2.2 = 3.7. Scaling 48 Oe gives 48/1.9 = 25 Oe and 48/3.7 = 13 Oe, not 14 and 7. The paper's ratios of 3.5 and 7 would follow from a top layer of about 1.2 nm, which is a tCo = 3 nm stack (3 − 0.75 − 1.1 = 1.15 nm). The corrected predictions of 25 and 13 Oe compare with observed +7 and −10 Oe, differences of 18 and 23 Oe, near the 20 Oe offset the paper quotes; the dilution argument holds roughly but not with the numbers given.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; Sec. 3.2.3, p. 9–10
- **Summary:** Table 1 gives ratios of 1.9 and 3.7 (predicted shifts 25 and 13 Oe), not 3.5 and 7 (14 and 7 Oe).

### E-07: The origin of the −55 Oe shift of the 2 nm stack is left open

**Check.** The paper states plainly that clusters embedded in the oxide may be biased, that the sign "also depends on the uncontrolled remanent state", and that cooling from positive and negative saturation "would decide it". This is a stated limitation and it is accurate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The limitation is stated correctly and consistently with the data.

### E-08: The oxide pins the metallic Co strongly in the 4 nm stack, giving coercivity above 1 kOe and shifts of about 50 Oe

**Claim (verbatim).** "the antiferromagnetic oxide pins the metallic Co beneath it strongly when 1–2 nm remain (4 nm stack), giving coercivity above 1 kOe and loop shifts of about 50 Oe" (Abstract; Sec. 3.2.2–3.2.3; Conclusion p. 10)

**Internal evidence.** The observations are in the figures: HC = 1134 Oe at 175 K and ΔHEB = +48 Oe in the 4 nm stack, both gone by 250 K (Figs. 6a, 8, 11; C-01, E-01). The causal word "pins" is the issue. In the body the HC attribution is "tentative" (C-03) and the loop-shift attribution is not shown (E-03). The paper's own layer moments and loop shape do not fit a top-layer-only origin of the coercivity (C-03). A grain-size contribution through the random-anisotropy model is not excluded (C-02, C-003). The 4 nm stack is also the one with the largest XRR thickness excess (A-03) and with excess inactive Co (B-06), so it may differ from its neighbours in more ways than the oxide. One sample per thickness, no field-cooled loops, a 20 Oe offset, and two loop temperatures bracket the effect.

**Literature.** [59, 60] and [75] (records and abstract only; C-010, C-012, C-002).

**Alternatives.** Grain-size effects; interface roughness; a deposition-run difference of the 4 nm stack; an offset-induced shift; coupled reversal of the two layers.

**Standard practice.** Exchange bias by field-cooled loops in both polarities, with an oxide-free control for comparison (P-6, P-28).

**Strongest reading.** The 4 nm stack shows a coercivity of 1.13 kOe and a loop shift of +48 Oe at 175 K, both vanishing by 250 K. Oxide pinning is a candidate cause; the attribution is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, E-03
- **Basis:** paper: Figs. 6a, 8, 11; Sec. 3.2.2, p. 7–8; Sec. 3.2.3, p. 9–10; C-003
- **Would settle it:** Capped and uncapped 4 nm stacks, field-cooled loops in both polarities and a repeat deposition.
- **Summary:** The 1.13 kOe and 48 Oe are observed; "the oxide pins" is a hypothesis the paper itself calls tentative.

### E-09: The coercivity enhancement vanishes in the same temperature range as the shift

**Check.** Table 1 and Figs. 8 and 11: the 4 nm stack's HC falls from 1134 to 127 Oe and ΔHEB from +48 to +2 Oe between 175 and 250 K. The "same range" is two temperatures wide, so the temperature profiles of the two quantities are not compared.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both quantities are gone by 250 K, as stated; no intermediate temperatures.

### E-10: Loss of coercivity enhancement and loop shift together is characteristic of exchange bias near the blocking temperature

**Check.** This is a standard feature of ferromagnet–antiferromagnet systems and is cited to the usual reviews [59, 60] (records only, C-010, C-012). Recorded as established background; this run did not open the sources.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Established background that this run did not verify.

## Group E summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-08 (F-01, F-02)
- Registry changes made in this phase: none
