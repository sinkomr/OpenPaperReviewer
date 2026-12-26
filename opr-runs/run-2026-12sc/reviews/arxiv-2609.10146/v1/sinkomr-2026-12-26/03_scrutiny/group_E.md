# Group E

### E-01: Tight packing can add scatter

**Claim (verbatim).** "We find that the tight packing of the pixels can add significant frequency scatter as well." (Abstract)

**Internal evidence.** Fig. 6: 4.4e-3 (dense) against 1.1e-3 (sparse), with spatial structure in the dense chip only; reproduced from deposited data.

**Literature.** Spatially dependent frequency shifts in dense arrays are plausible; no source needed for the hedged statement.

**Alternatives.** Chip-to-chip variation could give part of the ratio (D-03); the radial and edge structure tied to the array geometry argues against it being all.

**Standard practice.** One chip pair (P-3).

**Strongest reading.** As written: packing "can add" scatter.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** A dense chip shows structured excess scatter over its sparse copy.

### E-02: Pitch effect is static and correctable

**Check.** The patterns mapped before trimming were used (through measured frequencies) to set the cuts and are absent after the second cooldown (Fig. 5f), so they persisted across one processing and thermal cycle on device A.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown across one cycle on one array.

### E-03: Easily scalable

**Check.** No larger array, write-time, mapping-time or accuracy-versus-size analysis is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV
- **Would settle it:** An error and process-time budget at a larger pixel count.
- **Summary:** Scalability is not examined.

### E-04: Data and code on Zenodo

**Check.** The record exists with code and raw data [C-007]; mapping files reproduce the yield and scatter. It also contains noise data under an unexplained device label (C-11). Scripts were read, not run.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The package exists and reproduces the headline numbers checked.

## Group E summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
