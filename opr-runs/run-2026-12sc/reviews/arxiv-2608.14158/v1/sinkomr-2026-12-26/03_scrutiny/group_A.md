# Group A

### A-01: fewer steps and tools

**Claim (verbatim).** "we introduce SiNx nanomembrane (NMB) circuits realized through a simplified top-down strategy that reduces fabrication complexity, processing steps and specialized tools required by our previous bottom-up approach." (Abstract, p. 1)

**Internal evidence.** Fig. 2 lists DRIE, ALD, XeF2, CPD and PECVD for the bottom-up flow and none of them for the top-down flow. The top-down flow adds two timed KOH etches. No process time, cost or step count is given.

**Literature.** The earlier process (C-001) uses ALD Al2O3, PECVD SiNx, DRIE, XeF2, TMAH and critical-point drying, which matches the description.

**Alternatives.** A commercial pre-coated wafer moves SiNx deposition outside the lab; the paper says so.

**Standard practice.** A numbered step list for both flows would quantify "reduced" (P-2). Optional.

**Strongest reading.** The top-down flow needs fewer specialised tools than the flow of ref. 34.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-001
- **Summary:** The tool list is clearly shorter than that of the earlier process.

### A-02: pre-existing SiNx layer

**Check.** The wafer is bought with 400 nm SiNx on both sides, so in-house SiNx deposition is not needed; ref. 34 deposited it by PECVD (C-001).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the starting wafer.

### A-03: backside etch geometry

**Check.** 1500 - 2 x (290 to 296 µm)/tan 54.7° = 1080 to 1090 µm, which agrees with the stated ~1100 µm (P-4). Fig. 1 labels 1520 µm, which gives ~1105 µm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Geometry recomputes from the stated values.

### A-04: via metallisation

**Check.** Fig. 4b shows a resistance that falls to zero through these leads, so several top-to-bottom connections are continuous. No continuity test, via count or yield is given, so "robust" (p. 4) is not quantified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A working device shows that the interconnects conduct.

### A-05: role of the middle Cr layer

**Claim (verbatim).** "The intermediate Cr layer enhances mechanical rigidity within the vias [43, 44], preventing deformation of the metal" (Sec. II.A, p. 3)

**Internal evidence.** No measurement compares stacks with and without the 15 nm Cr layer.

**Literature.** Ref. 44 (C-006, abstract) studies cavities formed when Au on Cr is etched in iodine solution; it says nothing on mechanical rigidity. Ref. 43 (C-008), the other cited work, could not be opened; its title concerns the mechanical properties of layered Au-Cr contact films, so it may support the stiffening.

**Alternatives.** Via shape could be held by the 160 nm of Au and the sidewall angle alone.

**Standard practice.** A control stack would be needed (P-7).

**Strongest reading.** The middle layer may stiffen the stack, as ref. 43 may report; the paper shows no test in its own vias.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3; C-006; C-008 (not opened)
- **Would settle it:** Profiles of vias with and without the middle Cr layer.
- **Summary:** One cited work concerns etch undercut; the other could not be opened.

### A-06: tethers set the fracture site

**Check.** No image of broken tethers, number of transfers or success rate is given (P-10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The number of membranes picked up and where each tether broke.
- **Summary:** Reproducibility is asserted with no data.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
