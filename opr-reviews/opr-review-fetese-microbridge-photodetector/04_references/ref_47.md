# Reference [47]: Wang et al., Appl. Phys. Lett. 127, 212601 (2025)

**Why it is on the reading list.** High priority in Phase 1: it is the basis of the τ30 = ln(10/3) Leff/(Rc + Rload) expression and of the statement that contact resistance favours latching, and it carries a correction notice.

## 1. Record

Record check: matches (doi:10.1063/5.0297362; first author, title, venue, volume, article number and year agree).
Notices on the source: correction. Erratum, Appl. Phys. Lett. 129, 199901 (2026), doi:10.1063/5.0364088, dated 2026-11-09 in Crossref. The erratum's text could not be read: the publisher page refused access (HTTP 403) and Crossref carries no abstract for it. What it corrects is therefore unknown.

## 2. Access

Level reached: full text of the arXiv preprint (arXiv:2508.11832v2), which may differ from the published version and does not include the erratum. Read at: https://arxiv.org/abs/2508.11832v2. Published abstract read via Crossref (https://api.crossref.org/works/10.1063/5.0297362).

## 3. What the source reports

- System: NbN SNSPDs (Lk ≈ 750 nH in the simulation) with a cryogenic, voltage-tunable series resistor in the readout.
- Method: electrothermal circuit simulation and measurement of output pulse width and of detection-efficiency recovery.
- Conditions: ns-scale recovery; the lumped model ignores line delays, valid when recovery is longer than "a few nanoseconds".
- Main results: output-pulse fall time τ2 ≈ Lk/(Z0 + Rs); adding series resistance shortens recovery but can cause latching; recovery time defined by recovery of ≥50% internal efficiency (τrec,exp = 7.1 ns at optimum).
- Limitations stated: discrepancies between derived and measured recovery attributed to parameter estimation and noise.

Supporting quotation: "the current flows back to the SNSPD with the time constant τ2 ≈ Lk /(Z0 + Rs ), corresponding to the falling edge of the output signal." (preprint, p. 3)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 5: "the reset time becomes τ30 = ln(10/3) Leff /(Rc + Rload ) (47)" | Series resistance in the current-return loop shortens the L/R time | B-04, B-06 |
| p. 8: "the contact resistance shortens the electrical current-return time, which ordinarily favors latching (47)" | Series resistance speeds return and favours latching | E-01 |

## 5. Alignment

- Same system? No: a deliberately added cryogenic resistor in a NbN meander, not contact resistance in a short Fe(Te,Se) bridge. The paper's assumption that contacts act as a frequency-independent series resistor is its own.
- Same regime? No: ns recovery with Lk ≈ 750 nH, versus sub-ns with Lk ≈ 0.37 nH; the source notes its lumped model needs recovery longer than line delays.
- Same quantity? Partly: the source's τ2 is a 1/e time; the ln(10/3) conversion to a 30% time is the paper's (correct for an exponential).
- Experiment or theory: both; used appropriately as a circuit argument.
- Opposite or null result? No.

## 6. Citation verdict

Supports in part: the source supports the form τ ≈ L/(Rload + Rseries) and that series resistance favours latching, for a regime (ns, lumped circuit) different from the one the paper applies it to; the erratum's content is unknown.

## 7. Consequence

None. B-04 is already Partially Supported for reasons in the paper itself; the alignment note is recorded in B-04's literature check.

Citation id in the citations table: C-001 (erratum: C-021)
