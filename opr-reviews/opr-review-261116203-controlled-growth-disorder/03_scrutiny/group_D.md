# Group D: Interpretation and significance

Re-read before this group: abstract, introduction (pp. 3–4), p. 13, Summary (pp. 15–16), and the Group A–C files.

### D-01: Sb reduces the core-shell mismatch

**Check.** Follows from Vegard's law with the stated compositions (B-05): 6.8% → 5.6% → 4.2% in the paper's convention. A reduction from about 7% to 4% is fairly called substantial. The shell's actual strain state is not measured, but the claim concerns the nominal mismatch.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: Crystal quality and device performance improved significantly compared with GaAs-InAs

**Claim (verbatim).** "Accordingly, both the nanowire crystal quality and device performance improved significantly." (Abstract, following "Compared with the well-studied GaAs-InAs system …")

**Internal evidence.** In the paper's own data the improvement is between x = 0.15 and x = 0.35: stacking-fault density halves (A-06, A-07), mobility rises by about 25% on two devices per composition (B-03, B-04), threshold moves toward zero (B-09). No GaAs-core (x = 0) wire was grown, imaged or measured, so the comparison the sentence makes with "the well-studied GaAs-InAs system" rests on Ref. 21 for transport (B-06, B-07) and on no source at all for crystal quality. "Significantly" is not backed by a statistical test; with two devices per composition the down-sweep difference is not resolved (B-04).

**Literature.** C-001 not accessible.

**Alternatives.** Laboratory-to-laboratory differences in growth and device processing would produce differences relative to literature GaAs/InAs values without any Sb effect (P-37).

**Standard practice.** An x = 0 control from the same growth system and process (P-6); this is the comparison the headline names, so it is needed, not optional.

**Strongest reading.** Between x = 0.15 and x = 0.35 the counted stacking-fault density halves and the mean field-effect mobility of two devices rises by about 25%; improvement relative to GaAs/InAs is not shown in this work.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06, B-07
- **Basis:** paper: Figs. 2c, 4e–f, Table S1; C-001
- **Would settle it:** x = 0 GaAs/InAs wires grown and processed identically, characterised by the same TEM counting and transport.

### D-03: Fewer defects and misfit dislocations than shells on GaAs cores

**Claim (verbatim).** "Consequently, high-quality InAs shells can be realized with fewer crystalline defects and misfit dislocations than shells grown on GaAs cores." (Summary, p. 15)

**Internal evidence.** No shell on a GaAs core is characterised in this work, and misfit dislocations are not imaged, counted or measured for any composition (no geometric phase analysis, no dislocation count at the interface). The cross-sectional HRTEM (Figs. 3b–d, S7, S8) is qualitative. The claim is a comparison with an unmeasured control on an unmeasured quantity.

**Literature.** No source is cited for it.

**Alternatives.** Not applicable; the evidence is absent.

**Standard practice.** Interface dislocation density from cross-sectional HRTEM or strain mapping, for x = 0 and x > 0 (P-6, P-29).

**Strongest reading.** Shells on x = 0.35 cores have fewer counted stacking faults than shells on x = 0.15 cores; nothing is shown about misfit dislocations or GaAs cores.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Summary p. 15; Figs. 2, 3, S7, S8 (no GaAs-core sample, no dislocation analysis)
- **Would settle it:** misfit-dislocation densities at the core-shell interface for x = 0, 0.15 and 0.35 from cross-sectional HRTEM or strain mapping.

### D-04: Mobility enhancement attributed to reduced mismatch

**Claim (verbatim).** "We attribute this enhancement to the higher Sb content (𝑥), which reduces the lattice mismatch between the core and the shell." (p. 13)

**Internal evidence.** The data show that the two x = 0.35 devices have higher mobility than the two x = 0.15 devices (B-04) and that x = 0.35 shells have fewer counted stacking faults (A-06). The causal chain Sb → lower mismatch → fewer defects → higher mobility is not tested at any link: defects are not shown to be mismatch-driven (A-08), mobility is not correlated with defect density device by device (no device has a defect count), and other differences between the samples are not controlled. The cores of the x = 0.35 population are about 40% wider (A-13); core/shell band alignment changes with x (B-10); shell thickness of B, C and D is not reported; each composition comes from one growth run; and x = 0.30 devices, which would test monotonicity, are not reported although one was cross-sectioned (A-14). The first half of the sentence (attribution to higher x) is a correlation in four devices; the second half (via mismatch) is not isolated.

**Literature.** Ref. 25 [C-005] states that low-temperature field-effect mobility in III-V wires is limited mainly by stacking faults and surface effects, which makes the proposed chain plausible but does not test it here.

**Alternatives.** Batch-to-batch variation between growth runs; band-alignment-dependent electron density at the same gate voltage changing the screening of scatterers; different interface charge; Sb in the shell (A-12). None excluded (P-8, P-36).

**Standard practice.** Several growths per composition, devices with per-device structural data, and an intermediate composition to show a trend (P-36).

**Strongest reading.** In this sample set, devices from the higher-Sb growth have about 25% higher field-effect mobility and come from wires with fewer counted stacking faults; lattice mismatch is one possible cause among several not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13, Table S1, Fig. 2c, Figs. S1–S3, S8; C-005
- **Would settle it:** mobility measured on devices from several growth runs at x = 0, 0.15, 0.30 and 0.35, each with its own cross-section and defect count.

### D-05: Lattice mismatch identified as a critical disorder source

**Claim (verbatim).** "Our results identify lattice mismatch as a critical disorder source in core-shell nanowires" (Abstract; also "establish lattice mismatch as a key source of disorder", p. 4; "highlighting the critical role of lattice mismatch", Summary)

**Internal evidence.** The evidence is three compositions for structure (one growth each) and two for transport (two devices each). Mismatch changes from 6.8% to 4.2%, but core diameter, core-shell band alignment and possibly core defect density change with it, and none of these is held fixed or measured as a covariate. The defect trend is not tied to mismatch by any mechanism or measurement (A-04, A-08); the mobility trend is a 25% difference in four devices (B-04, D-04); the threshold shift has an electrostatic alternative (B-10). The x = 0 point, which would anchor "critical" by spanning the full mismatch range, is absent from the paper's data (B-06, D-02). The claim generalises to "core-shell nanowires" from one material system.

**Literature.** C-005 makes stacking faults a plausible mobility limiter; C-007 shows how band alignment in Sb-containing core/InAs shell wires changes transport; C-001 (the x = 0 benchmark) could not be opened.

**Alternatives.** Composition-dependent core quality; composition-dependent electrostatics; growth-run variation; diameter differences. None excluded.

**Standard practice.** A design that varies mismatch independently of core composition, or at least includes the x = 0 control and replicate growths (P-6, P-8, P-12, P-36).

**Strongest reading.** Raising the Sb content of the core from 0.15 to 0.35, which lowers the nominal mismatch, goes with fewer counted stacking faults, about 25% higher mobility and less negative threshold voltage in this sample set; this is consistent with mismatch being a disorder source but does not identify it as the cause or rank its importance.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2c, 4e–f, Table S1, Figs. S1–S3; C-005; C-007
- **Would settle it:** an x = 0 control plus a sample with similar mismatch but different core chemistry (or bare-core defect counts at each x), measured by the same TEM and transport protocol.

### D-06: A practical route toward low-disorder core-shell quantum devices

**Claim (verbatim).** "provide a practical route toward low-disorder core-shell quantum devices." (Abstract; p. 4; Summary)

**Internal evidence.** The paper shows that GaAs1-xSbx/InAs core-shell wires can be grown, pinched off with a back gate, reach field-effect mobilities of 3200–4900 cm²/Vs at 15 mK, and show AB-like oscillations. Whether this is "low-disorder" relative to other platforms is not quantified; Ref. 25 [C-005] lists best InAs-based wire mobilities of 1.6–2.5 × 10⁴ cm²/Vs, several times higher. No hybrid or superconducting device is made, so the link to Majorana research (Summary) is prospective. As an implication it is stated with "may support" in the summary, more cautiously than in the abstract.

**Literature.** C-005.

**Alternatives.** Not applicable.

**Standard practice.** A significance claim matched to the result (P-14): "a route to lower disorder than at x = 0.15" is shown; "low-disorder" would need a benchmark.

**Strongest reading.** Increasing core Sb content is a plausible growth lever for reducing stacking faults and improving gateability in InAs core-shell wires.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Figs. 2, 4, 5; C-005
- **Would settle it:** mobility and disorder metrics benchmarked against x = 0 core-shell and bare InAs wires, and a demonstration in a hybrid device.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
