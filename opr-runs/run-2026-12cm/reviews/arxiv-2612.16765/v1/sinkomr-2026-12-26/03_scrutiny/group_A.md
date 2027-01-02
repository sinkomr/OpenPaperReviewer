# Group A: Definitions and background

### A-01: Need for an ion-free reference

**Check.** The quantity is defined as a difference against an ion-free device, so some estimate of that reference is needed by construction. [3] uses the same definition [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 1; C-002
- **Summary:** Follows from the definition of ionic loss.

### A-02: V_IF differs from V_BI

**Check.** Fig. 2b (vector values) gives V_IF from 0.98 to 0.66 V at a fixed V_BI of 1.0 V as the band offset grows, so V_IF is not V_BI.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Summary:** Simulations show V_IF moves at fixed V_BI.

### A-03: V_IF differs from V_OC

**Check.** In the reference stack V_IF (mean 0.84 V, Fig. 3e) is about 0.2 V below the pulsed V_oc of about 1.04 V (Fig. 4a), so the two are not interchangeable there. The cited usage was not checked in full: only the abstract of [4] was read, and [3] states the practice [C-001, C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3e, 4a; C-002
- **Summary:** V_IF and V_OC differ by about 0.2 V in the reference stack.

### A-04: Prior method from the slope at V_OC

**Check.** Hart et al. (preprint version) analyse the gradient around V_oc against pre-bias and take the inflection point as V_flat, citing Hill et al. [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003
- **Summary:** Matches the method section of Hart et al.

### A-05: Prior method may depend on device architecture

**Check.** The signal in the prior method is a recombination-controlled slope, so weak interface recombination would weaken it; the statement is hedged with 'may'. Not tested in this paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Summary:** A hedged and physically sound caveat.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-04
- Registry changes made in this phase: none
