# Group G: Significance and generality

### G-01: A route to determining which materials and interfaces host fluctuators

**Claim (verbatim).** "This approach provides a route to determining which materials and interfaces host active charge fluctuators in semiconductor spin qubit devices." (Abstract s6)

**Internal evidence.** The paper shows the approach applied to one TLF in one device and to five synthetic ones. It names its own requirements: "Additional measurements in devices with higher gate densities, or experiments involving deliberately positioned defects, could provide further validation of the inferred locations." It needs a TLF measured in the time domain at five gates plus a sensor shift, a detailed device model, and a heating model for the lever arms (C-01). The exact interface planes were excluded from the candidate set (p.2), though points 1 nm either side were searched, so an interface host would appear as a cluster abutting the plane; the paper does not say how that would be told from a nearby bulk position at the 1 nm resolution.

**Literature.** [3] (C-003) notes absolute localization remains elusive without justified assumptions; [14] (C-004) shows the value of an independent check. No cited work validates the approach.

**Alternatives.** The approach may locate TLFs only for the favourable case (vertical, near a strongly coupled gate), as the paper's own synthetic results show (E-04).

**Standard practice.** A route to materials identification would normally have been shown to give the right answer for a defect of known location, and its error budget stated (P-12, P-23).

**Strongest reading.** The approach can in principle place TLFs that have measured detuning lever arms at several gates, within a given electrostatic model, and may rule out parts of a device. It has been applied once and not validated, and the paper does not show that interface hosts could be told from nearby bulk positions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Conclusion p.5, p.2, Fig. 3, Fig. 7; C-003; C-004
- **Would settle it:** application to a second TLF, ideally in a device where an independent measure of position exists, with a synthetic TLF placed on an interface to show how it is recovered.
- **Summary:** A plausible route demonstrated once and unvalidated; interface hosts are not shown to be distinguishable.

### G-02: A framework for quantum dots as local probes

**Check.** The statement generalises from the single application. The framework (simulate, then compare with detuning lever arms and a sensor shift) is described clearly, which is what "framework" can carry; "establish" is more than one application and five synthetic cases show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion p.5, Figs. 2, 3, 7
- **Would settle it:** the same procedure applied to further TLFs or devices.
- **Summary:** A framework is described; "establish" overstates one application.

## Group G summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
