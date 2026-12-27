# Group F: Comparisons, novelty and significance

### F-01: Critical current density against the GaAs/MCA/Pt structure

**Claim (verbatim).** "Compared with the GaAs/MCA/Pt structure, the critical switching current density in Fe/MCA/Pt is reduced by more than one order of magnitude [42]." (p. 7)

**Internal evidence.** The present values are 3.09×10^6 (small) and 4.13×10^6 A/cm² (large) (B-03). The abstract of [42] gives a critical current density "as low as 4 × 10^7 A/cm²" (C-002). Ratios: 4×10^7 / 4.13×10^6 = 9.7; 4×10^7 / 3.09×10^6 = 12.9. Against the larger present threshold, the reduction is just under one order of magnitude; against the smaller, about 13 times. "More than one order of magnitude" holds only for the smaller threshold. The [42] figure is its best ("as low as") value. The conditions of the two measurements (applied field, pulse width, how J is computed, which layers carry current) are not compared: here the current density has an undisclosed geometry (B-03) and a 5 nm Fe layer in parallel with the MCA/Pt layers shunts the current; in [42] the conditions are not in the abstract.

**Literature.** [42] (abstract, C-002): see `04_references/ref_42.md`. Supports in part.

**Alternatives.** The lower value may reflect the Fe layer's assistance, or the different definition of J, or a different pulse width; nothing here separates them.

**Standard practice.** A comparison of Jc needs the same definition and conditions (P-15, P-25).

**Strongest reading.** The thresholds are about one order of magnitude (10 to 13 times) below the best value of [42], under conditions not shown to be comparable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-002
- **Would settle it:** the measurement conditions and J definition of [42] and the device geometry here.
- **Summary:** the reduction is 9.7 to 12.9 times against the best value of [42], so "more than one order" holds for one threshold only.

### F-02: Earlier work on IMA-layer-induced asymmetric switching

**Claim (verbatim).** "previous studies have shown that an IMA layer can generate a noncollinear in-plane effective field, leading to asymmetric switching characterized by different critical currents under opposite current polarities [37,38]" (p. 3)

**Internal evidence.** Asserted, with citations. Both records match; neither source could be read in this run (C-003, C-004). The title of [38] concerns asymmetric SOT switching with a noncollinear in-plane field, which fits in part: an applied field is not an IMA layer. [37] concerns the even-symmetric Hall signal in the same type of multilayer by its title.

**Literature.** Not read. See `04_references/ref_38.md` and `04_references/ref_37.md`.

**Alternatives.** Not applicable.

**Standard practice.** A statement about earlier work needs the sources (P-14).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-003; C-004
- **Would settle it:** the full text of [37] and [38].
- **Summary:** the two cited sources were not readable in this run; their titles fit in part.

### F-03: Logic from asymmetric switching

**Check.** [39] was read in full for its logic section (C-001): it shows five basic gates (AND, OR, NOT, NOR, NAND) in a single device from asymmetric switching, so the sentence is supported. [40] could be checked only at record level (C-009); its title, "Implementing versatile programmable logic functions using two magnetization switching types in a single device", fits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-009
- **Summary:** [39] reports Boolean logic from asymmetric switching in one device; [40] was not read.

### F-04: Contrast with earlier field-free schemes

**Claim (verbatim).** "In contrast to previously reported field-free schemes relying on structural asymmetry, exchange bias, or lateral gradients, the present approach allows reversible control of both switching polarity and bias through manipulation of the Fe layer magnetization." (p. 14)

**Internal evidence.** Reversible control of polarity and bias by the Fe preset is shown (B-04). The named schemes ([32], [35] and others) were not read, and the paper compares none of them. The nearest prior work, [39], is not in the list; it changes the gate type by reversing an applied bias field and needs that field during operation (C-001). What is new here is that the Fe layer holds the bias after the preset field is removed. [39] itself proposes, without demonstrating it, that "an on-chip in-plane nanomagnet switchable by the SOT" could provide the constant field so that the device needs no external field (C-001, read in Phase 7). The preset itself is by a field of 500 Oe.

**Literature.** [39] (C-001); [32], [35] not read.

**Alternatives.** Not applicable.

**Standard practice.** A claim of contrast names the compared properties (P-14).

**Strongest reading.** The Fe preset gives reversible control of polarity and bias without a field during operation; whether the listed schemes lack such control was not checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e); p. 15; C-001
- **Would settle it:** a table of the field-free schemes against this one.
- **Summary:** control by the Fe preset is shown; the contrast with the named schemes is unchecked and the closest precedent [39] is not named.

### F-05: Clarifying the physical origin

**Claim (verbatim).** "These results clarify the physical origin of asymmetric magnetization switching" (Abstract)

**Internal evidence.** What the paper establishes is that, in one Fe/MCA/Pt stack, the loop asymmetry behaves as an effective in-plane field along y that follows the Fe magnetization and of order 10 to 15 Oe cancels (C-01, C-06). The statement is general ("asymmetric magnetization switching"). The microscopic source of the effective field is not identified: exchange coupling, dipolar fields, or other (C-04). The one named alternative, DMI-type fields, is excluded without a test (C-08), and [39] shows that the same phenomenology has been attributed to DMI in another system (C-001). The supporting simulation is not tied to the measured parameters (D-01, D-02).

**Literature.** [39], read in full for this purpose (C-001), gives a different origin for similar logic-capable asymmetry.

**Alternatives.** See C-01, C-04, C-08.

**Standard practice.** Clarifying an origin means isolating the source by a measurement that separates the candidates (P-8, P-13).

**Strongest reading.** In this stack, the asymmetry is controlled by an effective y-field of order 10 Oe set by the Fe magnetization; the source of that field and the generality are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S6; Fig. 4; p. 14; C-001
- **Would settle it:** a measurement that separates coupling mechanisms (spacer-thickness series or a minor loop of MCA) and the same test on a second stack.
- **Summary:** shown: an effective y-field of about 10 Oe controls the offset in one stack; its source and generality are open.

### F-06: An approach for reconfigurable spin logic

**Check.** The paper shows one approach on one device: field preset of the Fe layer, a reset pulse, a summed-current input, and Hall readout (E-01). "An approach" is what it demonstrates. The limits are disclosed (p. 15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** one approach is demonstrated on one device (E-01); the claim is not worded as more.

### F-07: Pathway toward efficient spin-based CIM

**Claim (verbatim).** "These results establish that spintronic devices enable reconfigurable logic at the device level, offering a viable pathway toward efficient spin-based CIM." (p. 15)

**Internal evidence.** The paper offers no energy, speed, endurance, error-rate, scaling or cascading data. Calculation from the paper's own numbers, with R(I) read from Fig. S5 (443 Ω at 0 mA, 496 Ω at 40 mA, so R ≈ 443 + 0.033·I² with I in mA): at 30 mA, P = (0.030 A)² × 473 Ω = 0.43 W and E = P × 50 μs = 2.1×10^-5 J; at 40 mA, P = 0.79 W and E = 4.0×10^-5 J. That is of order 20 to 40 μJ per pulse, and each evaluation needs a reset pulse and one or more input pulses. Assumption: the resistance during the pulse equals the S5 resistance. A 12% error in R changes E by 12%, against the orders of magnitude involved. Per-bit switching energies of CMOS gates and of memory devices are many orders of magnitude lower (recalled, not opened in this run; treat as speculation). Other gaps: the two inputs are applied as one summed current; the output is a resistance read 5 s after the pulse, so a gate output cannot drive the next gate's input; the Fe preset needs an external field. "Establish that spintronic devices enable" generalizes from one device of one stack. The abstract's opening ("ultralow-power") is also a general statement of motivation. The paper does hedge the same idea in its Discussion (p. 14-15: "this approach could enable SOT-MRAM architectures", "highlighting the potential of this structure for CIM"; the programming step "currently requires an external magnetic field, which may limit device scalability"), but the Conclusions drop the hedges and say "establish" and "viable pathway toward efficient"; the passages answer the objection only for the Discussion, not for the Conclusions.

**Literature.** [39] (C-001) operates at 1.5 mA inputs, a factor of 10 below the 15 mA inputs here.

**Alternatives.** Not applicable.

**Standard practice.** An efficiency claim needs a figure of merit (P-29).

**Strongest reading.** One device shows threshold-based gate behaviour of a summed current pulse; no efficiency or viability for computing-in-memory is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: pp. 11-15 (no energy or cascading data); Fig. S5; C-001
- **Would settle it:** energy per operation, speed, an endurance run and a demonstration of one gate driving another.
- **Summary:** no efficiency, cascading or scaling data are given; the paper's numbers give about 20 to 40 μJ per pulse.

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
