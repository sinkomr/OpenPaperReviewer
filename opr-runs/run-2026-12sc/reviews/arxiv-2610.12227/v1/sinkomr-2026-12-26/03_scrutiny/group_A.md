# Group A: Device design and imported premises

### A-01: gap-difference estimate

**Check.** With ∆ = ∆bulk + A/t and A = 900 µeV·nm [C-001], δ∆ = 900(1/18 − 1/100) = 41 µeV = 9.9 GHz. It is an estimate from target thicknesses; neither the thicknesses nor the gaps were measured, and ion milling is mentioned.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic follows from the cited model for the target thicknesses.

### A-02: form of the gap model

**Check.** Ref. [30] gives ∆ = ∆bulk + A/t with ∆bulk = 180 µeV [C-001]. A gap proportional to 1/t would give 50 µeV at 18 nm, below the bulk value. The bulk term cancels in δ∆, so A-01 is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-001; paper: App. A
- **Would settle it:** Write ∆(t) = ∆bulk + A/t.
- **Summary:** The cited model has an additive bulk gap that the paper omits.

### A-03: gap exceeds qubit frequency

**Check.** 9.9 GHz exceeds 5.39 and 4.40 GHz (margins 4.5 and 5.5 GHz). It inherits the estimate of A-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the estimated gap and measured frequencies.

### A-04: Nb and Al quasiparticle times

**Check.** The Al millisecond lifetime is in Ref. [37] [C-008]. Refs. [35, 36] were not opened; the nanosecond figure for Nb is consistent with recollection of the field only, and Nb and Al values come from different temperatures and films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Al half checked in the source; Nb half not opened.

### A-05: subgap states in Au on Nb

**Check.** Ref. [38] reports sub-gap features in Nb–Au bilayers including 10 nm Au [C-009]. It does not measure quasiparticle trapping, which the paper offers only as a possibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source reports the features.

### A-06: bandage gap

**Check.** 900(1/100 − 1/300) = 6 µeV below the 100 nm lead and 47 µeV below the 18 nm lead. True under the model; the first step is small (see G-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the thickness model.

### A-07: reference device design

**Check.** Ref. [30] uses 15 nm / 100 nm leads (about 12 GHz) at 7–7.3 GHz maximum frequency [C-001]; this device uses 18 / 100 nm (about 10 GHz) near 5.4 GHz. The paper states its 18 nm limit. It follows the approach, not the device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p.2, Table I
- **Would settle it:** State the differences from Ref. [30] where the reproduction is claimed.
- **Summary:** Same approach, but thinner-lead thickness and gap difference differ.

### A-08: phase errors survive junction gap engineering

**Check.** Ref. [32] reports impact-induced frequency shifts and correlated phase errors in a gap-engineered array [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source reports this.

## Group A summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-06
- Registry changes made in this phase: none
