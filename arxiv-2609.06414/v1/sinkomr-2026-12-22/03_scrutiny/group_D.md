# Group D: Breakdown and field

### D-01: 6.6 kV breakdown

**Claim (verbatim).** "demonstrated a breakdown voltage that increased with gate-drain spacing, reaching 6.6 kV for a device with LGD = 28 μm" (Abstract, third sentence)

**Internal evidence.** Fig. 4a traces end at labelled voltages rising with LGD; the 28 µm trace rises from the noise floor (~1e-4 mA/mm) to ~1e-2 mA/mm and then jumps at 6585 V.

**Literature.** Above the 1.37 kV of [34] [C-002].

**Alternatives.** Ambient or surface flashover is suppressed by Fluorinert; a compliance artefact is unlikely since the jump voltage scales with LGD.

**Standard practice.** Criterion, gate current and device count are not given (P-16, P-20). These limit what failed and how reproducible it is, not that the event occurred. (Checklist P-10, P-16, P-20.)

**Strongest reading.** One device per spacing sustained these voltages in Fluorinert up to an abrupt current rise.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b
- **Summary:** Fig. 4 shows monotonic increase to a 6585 V event.

### D-02: Average lateral field

**Claim (verbatim).** "The corresponding average lateral electric field approached 2.4 MV/cm" (Abstract, fourth sentence)

**Internal evidence.** 6585 V / 28e-4 cm = 2.35 MV/cm; 3070/13 = 2.36; 4207/18 = 2.34. Smaller spacings give 1.8–2.0.

**Literature.** No outside source is needed beyond those named in the basis.

**Alternatives.** No ordinary alternative changes the reading.

**Standard practice.** Adequate for the claim as written.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** VBR/LGD is 2.34–2.36 MV/cm for LGD of 13 µm and above.

### D-03: Field crowding at the gate edge

**Check.** Fig. 5a; gate-edge crowding without field plates is expected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** The map shows the maximum at the gate corner.

### D-04: Simulated peak field

**Claim (verbatim).** "with a peak electric field of ~12 MV/cm in the β-(Al0.19Ga0.81)2O3 cap layer" (Sec. III, p.2)

**Internal evidence.** By colour scale, the (AlGa)2O3 under the corner is about 12 MV/cm while the Al2O3 and SiNx at the corner reach about 17–22 MV/cm (reading uncertainty about ±3). Solver, permittivities, interface charges and mesh are not given; a corner peak depends on the assumed 10 nm radius.

**Literature.** The paper quotes ~8 MV/cm for Ga2O3; it does not compare the simulated values with it.

**Alternatives.** Leakage or breakdown of the dielectrics would redistribute the field, so an electrostatic solution at breakdown overstates the corner peak (hypothesis).

**Standard practice.** State inputs, mesh convergence and peak per material. (Checklist P-11, P-21.)

**Strongest reading.** An idealised electrostatic model puts about 12 MV/cm in the (AlGa)2O3 at 3 kV, with larger values above it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Publish inputs and per-material peak fields against radius and mesh.
- **Summary:** 12 MV/cm fits the (AlGa)2O3, but higher fields appear in the dielectrics and are not discussed.

### D-05: Cap layer in the structure

**Claim (verbatim).** "an 80-nm recess etch was performed to remove the β-Ga2O3 cap and β-(Al0.19Ga0.81)2O3 barrier layers" (Sec. II, p.2)

**Internal evidence.** Growth ends with the ~20 nm barrier; Fig. 1b shows Al2O3 directly on the barrier.

**Literature.** None needed.

**Alternatives.** Text carried over from another structure (hypothesis).

**Standard practice.** One layer stack. (Checklist P-12.)

**Strongest reading.** The recess removed the barrier and reached the channel.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 1b
- **Would settle it:** State the as-grown stack.
- **Summary:** No Ga2O3 cap appears in the growth sequence or schematic.

### D-06: Room for field management

**Check.** Stated as a suggestion; consistent with the simulated crowding.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b, 5a
- **Summary:** Gate-edge crowding with no field plate leaves a usual route to improvement.

## Group D summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
