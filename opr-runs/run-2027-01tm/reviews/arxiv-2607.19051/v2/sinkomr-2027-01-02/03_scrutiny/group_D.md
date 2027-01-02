# Group D: Microscopic devices

### D-01: Near-quantized resistance from -10 to +7 V

**Claim (verbatim).** "The resistance in the gap remains quantized to the expected value for a large range of VBG = -10 V to +7 V." (Sec. III, p. 10; abstract; Fig. 4)

Fig. 4 shows R03,12 at 0.96 ± 0.02 of h/2e² and R01,32 at 0.97 ± 0.02 of h/6e², flat from -10 to +7 V. At the precision usual for quantum spin Hall devices this is a near-quantized plateau, and it is the paper's strongest result.

Two qualifications. The local value is consistently about 4 % below h/2e², while the SM argues (p. 24) that a value below h/2e² requires added edge or bulk conduction; no measurement uncertainty or calibration is given to say whether 4 % is instrumental. And this is one device; the second (Fig. S8) deviates by more (E-01). Neither removes the observation for the device shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Both configurations stay within about 5 % of the quantized values and flat over the range.

### D-02: Transport by helical edges, no parasitics

**Claim (verbatim).** "This quantized plateau in both configurations confirms that transport is governed by topologically protected helical edge channels, with negligible parasitic bulk or edge contributions." (Sec. III, p. 10)

**Internal evidence.** Local and nonlocal values near h/2e² and h/6e² (D-01). There is one geometry, no length series, no magnetic-field data and no gate setting where the device should be trivial.

**Literature.** Ref. [21], by an overlapping group on the same nominal structure, reports length-independent values for 1-3 µm segments and λ ≈ 4.7 µm, with gate training needed for some devices [C-001]. That supports the reading. Against reading quantized-looking values alone: trivial InAs/GaSb edges with resistance proportional to length, 10.4 kΩ/µm, gave values near the helical predictions in micrometre devices [C-004].

**Alternatives (calculation).** A uniform resistive edge with no ballistic channel, using Fig. 4 lengths (3.5, 3, 3.5 µm per edge, as in [21]): R03,12 = ρ·3 µm/2 and R01,32 = ρ·(3.5×3.5/20) µm. With ρ = 9 kΩ/µm these are 1.05 h/2e² and 1.28 h/6e²; with 7 kΩ/µm, 0.81 and 1.00. Matching the local 0.96 needs ρ = 8.3 kΩ/µm and predicts nonlocal 1.18 against 0.97 measured. So the nonlocal ratio disfavours a strictly uniform edge by about 20 %, but this hinges on the end segments: at 3.0 µm instead of 3.5 µm a resistive edge gives the ratio 1/3 exactly. The local plateau by itself is not diagnostic.

**Standard practice.** Length independence (P-9) is the usual test and is absent here.

**Defence.** The authors can point to the two-configuration agreement, the insulating bulk and the length-independent quantization on the same nominal structure (p. 10 [21]). The first two are weighed above; the third is other devices, so it raises plausibility without replacing a length series here.

**Strongest reading.** The micro-device data are consistent with helical edge transport, which earlier work on this material supports; they do not on their own confirm it or bound parasitic conduction below several per cent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3b; C-001; C-004
- **Would settle it:** Resistance versus edge length (about 1 to 20 µm) on the same chip and cool-down, at several VBG.
- **Summary:** Values fit the helical-edge picture, but one geometry near λ cannot confirm it.

### D-03: Intrinsic resilience to electric fields

**Claim (verbatim).** "the edge resistance remains robust and quantized across a broad field range, revealing the intrinsic resilience of helical edge channels to electric-field perturbations." (Abstract; p. 10; conclusion)

**Internal evidence.** Fig. 4 is flat over 17.5 V of VBG. Fig. S8 varies between 0.94 and 1.12 before falling (E-01). Bar 1 shows ρedge changing above +2 V. The perpendicular field at the well is not given for any VBG, and VBG moves with VTG along the resistance ridge.

**Literature.** In InAs/GaInSb bilayers the characteristic length was tuned by the back gate from about 6 to 11 µm [C-005], so helical-edge scattering can depend on gate fields.

**Alternatives.** A plateau in a segment shorter than λ hides changes of λ as long as λ stays longer than the segment; gate independence then says little about how sensitive the scattering is.

**Strongest reading.** In the Fig. 4 device the near-quantized resistance does not depend on back-gate voltage between -10 and +7 V. 'Intrinsic' and a general property of helical channels go beyond this.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. S8; Fig. 3b; C-005
- **Would settle it:** λ(VBG) from long bars of several lengths, together with the computed field at each VBG.
- **Summary:** A gate-independent plateau is shown in one device; an intrinsic property of helical channels is not.

### D-04: Edges shorter than coherence length

**Claim (verbatim).** "In microscopic devices with edge lengths below the phase coherence lengths" (Abstract; p. 10 ("below or close to") [21,59])

λ is never measured on the microscopic devices. The paper's own value from bar 1 is about 3 µm (C-04), equal to the shortest segment; the cited works give about 5 µm [C-006] and 4.7 µm [C-001] from other devices. The abstract says 'below'; the text says 'below or close to'. If backscattering adds to contact resistance, R = (h/e²)(1 + L/λ), a 3 µm segment with λ = 2.9 µm would read about twice the quantized value (calculation), which is not seen; so either λ is much longer in these devices than in bar 1, or the crossover is not additive. The paper does not discuss this. The text itself says 'below or close to' the coherence length (Sec. III, p. 10, citing [21,59], which give 4.7-5 µm on other devices), and that narrower statement holds. The abstract's 'below' needs the same qualification. What the missing λ means for the helical-edge conclusion is judged under D-02; this sentence adds only the caveat the text already states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 9; p. 10; C-001; C-006
- **Would settle it:** λ measured on the same chip as the microscopic bars.
- **Summary:** Lengths are below or close to λ, as p. 10 says; the abstract's 'below' is not measured.

### D-05: Added conduction is at the edge

**Claim (verbatim).** "the ratio R01,32/R03,12 remains close to 1/3 even beyond this threshold, whereas an increasing bulk contribution would strongly suppress the nonlocal resistance relative to the local resistance." (Sec. III, p. 10; Fig. 4)

The normalized values at +10 V are 0.74 (local) and 0.815 (nonlocal), a ratio of 0.37 against 0.33. A stronger argument than the ratio (calculation): lowering R03,12 from 0.96 to 0.74 h/2e² needs about 25 µS of extra conductance; for a 3 µm by 1 µm strip that is a sheet resistance near 13 kΩ, some 50 times below the macroscopic ρbulk. This assumes the small bar's bulk resembles the large bar's.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; Fig. 3b
- **Summary:** The ratio stays near 1/3 and the bulk is far too resistive to cause the drop.

### D-06: General feature of QSH systems

**Claim (verbatim).** "suggesting that this behavior may be a general feature of quantum spin Hall systems." (Sec. III, p. 10; conclusion)

The wording is hedged, but no evidence from another system is offered, and gate-tunable edge scattering has been reported in a related one [C-005]. It would stand as an outlook, not as a result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4; C-005
- **Would settle it:** Comparable data in other quantum spin Hall materials.
- **Summary:** Only one heterostructure was measured; the statement is a conjecture.

### D-07: Gradual onset above +7 V

**Claim (verbatim).** "For VBG > +7 V, Rmax starts to gradually decrease in both configurations" (Fig. 4 caption)

The local trace drops by about 0.09 h/2e² near +7.6 V between neighbouring points and only then declines gradually. The step is not discussed; a charge jump or hysteresis would be worth excluding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Would settle it:** Repeated sweeps in both directions through +7 to +8 V.
- **Summary:** R03,12 steps from 0.96 to 0.87 between adjacent points before falling gradually.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
