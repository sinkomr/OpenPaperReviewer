# Group A: Device design and fabrication

### A-01: 50 junctions, about 15 nH

**Check.** A design value: 0.3 nH per junction, and with C ≈ 90 fF it gives 4.33 GHz, matching the stated ≈4 GHz. How L was obtained (resistance, fit or simulation) is not said, and the bosonic devices sit at 3.4-3.6 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the quoted frequency; the origin of L is not stated.

### A-02: compact dimensions

**Claim (verbatim).** "Josephson junction arrays (JJAs) fabricated using the Manhattan technique offer an approach that combines relatively compact dimensions" (Abstract)

**Internal evidence.** A four-junction unit cell is about 5.6 µm long (Fig. 4, App. B), so 50 junctions span about 12.5 × 5.6 = 70 µm; scale bars in Fig. 1 agree in order of magnitude.

**Literature.** The paper compares with geometric inductors needing millimetres of wire for about 10 nH and grAl needing about 200 µm for 8 nH; 15 nH in about 70 µm is shorter than both [C-009].

**Alternatives.** None relevant to a geometric statement.

**Standard practice.** A footprint figure would be useful; "relatively" keeps the claim modest.

**Strongest reading.** As written: the array is compact compared with geometric inductors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4, App. B
- **Summary:** About 70 µm of array gives 15 nH.

### A-03: robust fabrication process

**Claim (verbatim).** "with a robust fabrication process." (Abstract)

**Internal evidence.** The process needs no suspended bridge (A-04) and produced working 50-junction arrays: five resonators in Fig. 6 and three bosonic devices in Table I. No yield, junction-resistance spread, number of arrays fabricated or tested, or comparison with a Dolan-bridge process is reported. App. B states "high fabrication yield" without a number. Sec. I says only "potentially offering more robust and reproducible fabrication"; the abstract drops that hedge, and Sec. IV does not repeat the robustness claim.

**Literature.** Bridge-free double-angle fabrication has been used for junction-array superinductors before [C-003]. That supports feasibility, not a measured robustness of this process.

**Alternatives.** Eight working devices could be all of those made or a selection; the paper does not say.

**Standard practice.** A robustness claim normally rests on yield and room-temperature resistance statistics over many arrays (P-12, P-20).

**Strongest reading.** A bridge-free process that produced working 50-junction arrays.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. B; Table I; Fig. 6
- **Would settle it:** yield and normal-state resistance spread for a stated number of arrays.
- **Summary:** Bridge-free and demonstrably workable; robustness itself has no data.

### A-04: no suspended bridges

**Check.** This is the defining property of the Manhattan geometry, consistent with Fig. 4 and App. B and with the bridge-free arrays of [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Property of the process as described.

### A-05: how JJA inductors are usually made

**Check.** The survey names Dolan-bridge and stacked junctions only. The paper's own reference [15] made junction-array superinductors with a bridge-free double-angle technique [C-003], so an existing route without suspended bridges is left out. That the Dolan bridge is typical is not contested here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** mention the earlier bridge-free arrays and say what is new relative to them.
- **Summary:** Omits earlier bridge-free junction-array superinductors.

### A-06: achievable junction density

**Check.** The built unit cell is about 5.6 µm per four junctions; 4 µm is asserted as possible with no device or image.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. B
- **Would settle it:** an image and measurement of an array at that density.
- **Summary:** No array at the quoted density is shown.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
