# Phase 3: Group F: Context and significance

### F-01: Scalable

**Claim (verbatim).** "one can imagine a thermometer next to every qubit on the chip, adding the much needed information of local temperature." (IV, p. 6; abstract 'scalable')

**Internal evidence.** Three bridges with 200 µm pads sit in one column at the chip edge. Each needs its own bias and SQUID channel as described, and the paper plans larger pads.

**Literature.** Not needed.

**Alternatives.** Wiring count may limit scaling before fabrication does.

**Standard practice.** A scaling estimate (P-19).

**Strongest reading.** A few bridges can be added to a qubit chip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1b; p. 3
- **Would settle it:** Area, wiring and readout budget for many bridges, or a multiplexed demonstration
- **Summary:** Three bridges co-fabricated at the chip edge are shown; wiring, readout channels and pad area for many are not addressed.

### F-02: Less hardware than qubit measurements

**Check.** p. 3 lists a 66 dB input chain, filters, isolators and a HEMT for qubits, against a filtered twisted pair and a SQUID series array for the bridge. The comparison is qualitative and reasonable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A biased twisted pair and a SQUID array replace attenuated microwave input, filtered output and HEMT amplifier.

### F-03: Coulomb blockade thermometry citations

**Claim (verbatim).** "including Coulomb blockade thermometry (CBT), provide primary temperature measurements through the conductance characteristics of tunnel junction arrays and have demonstrated high accuracy in the millikelvin regime [11–13]." (I, p. 1)

**Internal evidence.** Citation only.

**Literature.** The abstract of [13] concerns Monte Carlo simulation of photoemission from GaAs [C-005]. [11] and [12] were checked as records only.

**Alternatives.** Likely a reference-manager slip.

**Standard practice.** Correct the reference.

**Strongest reading.** The statement about CBT is established practice; one of its three citations is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Replace or remove [13]
- **Summary:** [13] is a study of GaAs photocathodes, unrelated to Coulomb blockade thermometry.

### F-04: Larger pads in earlier work

**Claim (verbatim).** "in most of the previous DB thermometry works these pads were much larger, and therefore allowed better thermalization of the electrons in the metal to the substrate" (III, p. 4)

**Internal evidence.** No numbers are given.

**Literature.** Zgirski et al. describe "large area contact pads serving as energy reservoirs" for an Al wire with a bridge [C-004]; they give no comparison of thermalisation with pad size.

**Alternatives.** Saturation also occurs for reasons unrelated to pads (C-02).

**Standard practice.** Cite the works and sizes.

**Strongest reading.** At least one earlier design used large pads.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** Pad areas and base-temperature saturation of the cited devices
- **Summary:** No sizes or references are given; [18] mentions large pads but no dimension.

### F-05: Direct mK thermometry is challenging

**Check.** Background statement, consistent with the specialised methods reviewed in the introduction and with the difficulty the paper itself meets below 50 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with the need for dedicated thermometers and qubit protocols.

### F-06: Pulsed readout would reduce self-heating

**Check.** Zgirski et al. demonstrate pulsed switching thermometry on an Al Dayem bridge with nanosecond-scale resolution [C-004]. Whether it removes the saturation here is untested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Pulsed switching thermometry with low dissipation and nanosecond resolution is reported by Zgirski et al.

## Group F summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: splits or merges, or none: none
