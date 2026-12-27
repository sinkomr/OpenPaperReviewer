# Group A: Dataset, fabrication and curation

### A-01: Scale of the database

**Claim (verbatim).** "The database links 6,190 memristor devices across TiN/HfOx Ny /TiN, Pt/TiOx /AlOy /Pt, and Pt/TiOx /Pt stacks to 161,006 validated experiments and over 169 million electrical point records." (Abstract, p. 1)

**Internal evidence.** 169,270,462 rows are given on p. 7; exclusion stages recompute (192,176 - 3,070 - 10,564 - 17,536 = 161,006). Table S2 counts 132,131 CurveTracer experiments, within the total. The database itself was not seen.

**Literature.** No outside support needed.

**Alternatives.** None that bears on a count.

**Standard practice.** Counts per stack and wafer would normally be tabulated (P-10); they are not.

**Strongest reading.** The paper reports these totals consistently.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Abstract; Technical Validation, p. 7
- **Summary:** Totals are internally consistent; the files were not inspected.

### A-02: Public release

**Claim (verbatim).** "Released as a normalized and indexed SQLite database with schema documentation, graphical user interfaces, and examples of empirical modeling" (Abstract, p. 1)

**Internal evidence.** Data Availability (p. 10) says: "The Zenodo record is currently under restricted access and will be made publicly available before publication". The DOI is "reserved". On 2026-12-22 the DOI handle service returned not found [C-005].

**Literature.** Not applicable.

**Alternatives.** The wording may anticipate publication; the version reviewed is the public one.

**Standard practice.** A data descriptor is judged on data a reader can open (P-1). The code repository was not opened in this run.

**Strongest reading.** A database has been prepared and a DOI reserved; public release is promised.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Data Availability, p. 10; C-005
- **Would settle it:** A registered, open Zenodo record with the database and documentation files.
- **Summary:** Deposited under restricted access by the paper's own account; not yet released.

### A-03: Scope of integration

**Claim (verbatim).** "It integrates fabrication, wafer mapping, electrical characterization, and modeling to describe electroforming, current-voltage non-linearity, memory windows (Roff /Ron ), switching dynamics, and short-term volatility." (Abstract, p. 1)

**Internal evidence.** Figs. 1, 3, 5 and 6 show the schema groups and linked metadata; Table S3 lists feature columns for all five groups.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** The schema files are described but not available to inspect.

**Strongest reading.** The database design covers the four stages and five feature groups.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3, 5, 6; Table S3
- **Summary:** Schema, GUI views and feature tables show the stated coverage.

### A-04: ALD process

**Claim (verbatim).** "HfOx Ny is deposited using a super-cycled atomic layer deposition (ALD) process with alternating H2 O, N2 , Ar, and tetrakis(dimethylamino)hafnium (TDMAHf) precursor pulses." (Methods, p. 2)

**Internal evidence.** Table S1 (p. 12) gives "Method: thermal". The recipe file attached in Fig. S2 (p. 15) is named "... TDMAHf + H2O + N2 plasma.txt". Molecular N2 in a thermal process at 250 C would not be expected to nitride the film (recollection, unverified).

**Literature.** None opened.

**Alternatives.** Fig. S2 may show a different or test recipe; nothing says so.

**Standard practice.** Provenance records must agree on the process (P-3).

**Strongest reading.** HfOxNy was grown by ALD with TDMAHf and water; whether plasma was used is unclear.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1; Fig. S2
- **Would settle it:** State which recipe made the devices and correct Table S1 or the attachment.
- **Summary:** Thermal in Table S1, N2 plasma in the attached recipe name.

### A-05: Common mask design

**Check.** A routine description consistent with the common die layout on p. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Summary:** Plain fabrication statement.

### A-06: Complete set per device

**Check.** 6,190 x 20 = 123,800, below the 161,006 retained, so the count allows it (P-4). No per-device completeness table is given, and validation removed 31,170 records.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: p. 3
- **Summary:** Arithmetically possible; not tabulated.

### A-07: Pulse timing of forming sweeps

**Claim (verbatim).** "Pulses are 100 µs in duration with 10 ms intervals." (Fig. S5 caption, p. 20)

**Internal evidence.** S3.1 (p. 19) gives fixed CurveTracer settings including "step width ms=50" for both sweep blocks. A 100 us pulse with 10 ms interval does not obviously match a 50 ms step.

**Literature.** Instrument guide not reachable.

**Alternatives.** "Step width" may be a different software setting from pulse duration; the paper does not say.

**Standard practice.** Forming depends on pulse duration, so timing must be unambiguous (P-8).

**Strongest reading.** The example sweep used pulsed staircases; the effective duration per step is ambiguous.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S3.1; Fig. S5
- **Would settle it:** The actual pulse duration and interval per step as stored in the database.
- **Summary:** Two timing statements are not reconciled.

### A-08: Effect of validation filtering

**Check.** (171,134,064 - 169,270,462)/171,134,064 = 1.089%. 31,170 experiments (16.2%) carried 1.86 million rows, about 60 each against about 1,050 retained (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Recomputes from the stated counts.

### A-09: Exclusion rules

**Claim (verbatim).** "physically invalid resistance or voltage-amplitude values were present" (Technical Validation, p. 6)

**Internal evidence.** The criterion is listed with no numerical limits, and the number removed by each of the four electrical criteria is not given.

**Literature.** Not applicable.

**Alternatives.** Thresholds may be in the code, not opened here.

**Standard practice.** Limits and per-criterion counts (P-11).

**Strongest reading.** A validity filter was applied.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** The numeric limits and counts per criterion.
- **Summary:** The filter cannot be repeated from the text.

## Group A summary

- Verdicts: 5 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none