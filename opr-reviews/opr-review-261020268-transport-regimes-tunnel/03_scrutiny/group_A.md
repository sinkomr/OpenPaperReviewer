# Group A: Samples, fabrication and measurement

Re-read: Sec. II (p.3), Sec. III first paragraph (p.3), Table I (p.4).

### A-01: three sets of SIsFS junctions

**Check.** Sec. II describes a standard sputtered Nb/AlOx/Nb and Al/AlOx/Al trilayer process with anodization, SiO2 insulation, Ar milling and Py lift-off, with the stacks of Samples A–C given explicitly and process details deferred to [33, 54]. Table I lists one device for each configuration; how many devices per set were measured is not stated (P-15, P-27), which matters for later claims, not for this one.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-02: reference SIsS junctions on the same wafer

**Claim (verbatim).** "Reference SIsS junctions were fabricated on the same wafer by excluding the ferromagnetic-layer deposition step." (Sec. II, p.3)

**Internal evidence.** Table I lists one Al reference and one Nb reference. The Al reference and Sample A have identical jc, IcRN, RNA and 2Δ/e, as same-wafer devices should. For Nb there are two SIsFS samples with different interlayer thicknesses (30 and 10 nm) but only one SIsS reference, and the paper does not say which interlayer thickness the reference has or which wafer it shares. The tunnel barrier is formed before the Py step, so a reference on Sample B's wafer would be expected to have Sample B's barrier. In fact RNA differs: Sample B has 3.6 kΩ µm² and the Nb reference 1.0 kΩ µm², a factor 3.6, and jc is 30 against 160 A/cm². The Py layer adds negligible series resistance (ρPy = 84 µΩ cm × 3 nm ≈ 0.003 Ω µm², from Suppl. V). Sample C's RNA, 1.3 kΩ µm², is close to the reference's. Geometry also differs: Sample B is a 10 µm square (100 µm²), the reference 13 µm².

**Literature.** Not applicable.

**Alternatives.** Barrier resistance can vary across one wafer, so a factor 3.6 does not rule out a shared wafer. But it does show that Sample B and its reference do not have the same barrier.

**Standard practice.** A control should match the device in everything except the variable under test (P-6, P-28). Here that means the same barrier, area and interlayer thickness. The paper should state which reference goes with which sample.

**Strongest reading.** The Al reference matches Sample A in barrier properties. The Nb reference shares fabrication steps with the Nb samples, but its barrier (RNA) and geometry differ from Sample B's, and its interlayer thickness is not stated.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I; Sec. II; Fig. 2 caption
- **Would settle it:** a statement of the wafer and interlayer thickness of each reference, plus a Nb SIsS reference with Sample B's barrier and geometry

### A-03: measurement set-up

**Check.** This is a standard dilution-refrigerator set-up with current-ramp bias and a battery-powered differential amplifier, with filtering referenced to [55]. The paper does not say whether the measurement is four-terminal or how Ic, Ir and RN were defined (P-12, P-30), and gives no thermometry details (P-25). Those gaps are dealt with in Phase 5. The claim itself describes what was done.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: series-connection picture for ds ≫ dsc

**Check.** [46] (C-001, full text) states that for ds > dsc = (π/2)ξS(T) the s-film keeps its intrinsic superconductivity ("mode (1)"), and that the structure "can be considered as a pair of SIs and sFS junctions connected in series". The paper's paraphrase is accurate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: IcRN can reach the SIS maximum

**Check.** [46] (C-001) states that if ds ≫ ξS and JCSIs ≪ JCsFS, "characteristic voltage of an SIsFS device is determined by its SIs part and may reach its maximum corresponding to a standard SIS junction". [45] (C-002) makes the same point. The paper cites the result correctly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02 (C-02, D-01), A-04 and A-05 (B, E, F)
- Registry changes made in this phase: none
