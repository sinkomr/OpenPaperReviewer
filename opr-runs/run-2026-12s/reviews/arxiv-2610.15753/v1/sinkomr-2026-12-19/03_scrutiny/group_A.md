# Group A: Network framework (established background and theory)

### A-01: No established route to an irrational quantized response

**Check.** The statement summarises standard quantum Hall physics: integer values from edge channels and Chern numbers, rational values from many-body (composite fermion) states (refs 1-4, 11-17). It says "no obvious route", which is a judgement of the field and not testable by itself; it is consistent with the textbook picture. Not contradicted by anything opened in this run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard background on integer and rational quantization; the "no obvious route" is a fair judgement of the field.

### A-02: The integral can be irrational with rational local parameters

**Check.** The Brillouin-zone integral of a rational function of cos k can be irrational. The paper's own Eq. S6 gives 2/π for the square lattice, and a numerical check of Eq. S11 reproduces closed forms with √3. This is mathematics, and the cited method (ref 20, C-002) supports it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Mathematically correct and illustrated by Eqs. S6 and S11.

### A-03: Square-lattice resistances have the form (a + b/π)R0

**Check.** Ref. C-004 (Cserti 2000, full text opened) gives R(1,0) = R/2 and R(1,1) = 2R/π, and recurrence formulas that produce the resistance between arbitrary nodes from these two values, so every value is a rational combination of 1 and 1/π. Eq. S6 of the paper reproduces 2/π. The caption cites no source for the statement; ref. 20 (the 2011 follow-up) covers the method, ref. C-004 the square-lattice values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established result for the square lattice; confirmed in the opened source C-004.

### A-04: Quantized resistances as circuit elements with rational values

**Claim (verbatim).** "The corresponding quantized resistances provide experimentally accessible circuit elements with precisely defined rational values when expressed in appropriate resistance units" (p. 3)

**Internal evidence.** Asserted, with refs 1 and 4 for the values and Eq. 2 for the Landauer picture. The device realisation (Fig. 3a legend: ohmic contacts joined by ballistic links) is claim C-01.

**Literature.** Networks of interconnected multi-terminal quantum Hall devices are an established subject in electrical metrology and give rational multiples or fractions of the Hall resistance (C-001: "Electrical networks composed of interconnected multiterminal quantum Hall effect devices are of great interest for electrical metrology", introduction of C-001). The same source states that precise values need connection schemes that reject contact and wiring resistance ("Multiple-series and multiple-parallel connections … rejecting the effect of contact and wiring resistances"). The paper cites neither this literature nor such schemes. Refs 9 and 10 (Landauer; Büttiker et al.) were checked only at the record level (C-005, C-006).

**Alternatives.** Ordinary alternative: a two-terminal quantum Hall bar has a resistance set by contacts as well as by the edge channels; not excluded by anything in the paper here, but addressed later (D-02).

**Standard practice.** Metrology networks use four-terminal multiple connections (P-24); the paper does not describe its terminal configuration.

**Strongest reading.** In the regime of well-developed plateaus, quantum Hall bars joined through ideal ohmic contacts act as resistors of h/(νe²) with exactly rational network values; "precisely defined" holds only to the extent contact resistance is controlled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard idea (quantum Hall element networks), with contact resistance as the caveat that matters, addressed under D-02.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
