# Phase 3: Group B

### B-01: single API for two vendors

**Claim (verbatim).** "an open platform that controls JEOL and Thermo Fisher Scientific microscopes through a single generalized API, using only a small server on the microscope computer" (Abstract; §2.1)

**Internal evidence.** Fig. 3 shows four signal types from a JEM-F200 and from a ThemIS, which the text says were acquired through the NIMBUS API (p.6). Fig. 2 and §2.1 describe the server and vendor drivers. Vendor libraries and a Python environment are still required on the microscope computer; with AutoScript no server is needed (p.4), which is consistent with 'only'.

**Literature.** The server-client design is credited to earlier work [40], which was not read.

**Alternatives.** Separate vendor scripts presented as one API: the text says experiments call only the generalized API (p.3). Code was not opened, so this rests on the description.

**Standard practice.** P-1, P-5. The data from both vendors are the needed demonstration; the code listing would be the direct check.

**Strongest reading.** One API has been used to acquire data on one JEOL and one Thermo Fisher column.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2.1; Fig. 2; Fig. 3
- **Summary:** data from both vendors and a described architecture; code not inspected

### B-02: capability check before experiments

**Check.** The abstract claim rests on the description in §2.1 and Fig. 2. No refused run is shown. It is a statement about released code, which would settle it. Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.1; Fig. 2
- **Would settle it:** inspect v2.0.0 and its tests, or show a log of a refused experiment
- **Summary:** behaviour of the released code, which could not be opened

### B-03: extension without changing workflows

**Check.** Design argument. Only two instruments are demonstrated, and §3.1 runs with instrument-specific settings and different diffraction modes. Extension to a new instrument without workflow changes is not shown. Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.1; §3.1
- **Would settle it:** add one instrument and report the diff of the workflow code
- **Summary:** no third instrument shown and code not opened

### B-04: gun-type check refuses mislabelled model

**Check.** Described behaviour; Code (C-011) and archives (C-012) could not be opened from this review's network. A limit worth stating: a gun-type comparison can only catch mislabels between models whose guns differ. It is the reviewer's unverified understanding that both JEM-F200 and ARM200F are sold with more than one gun type, in which case some mislabels would pass.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §2.1, p.4
- **Would settle it:** the gun strings accepted per model and a test with a wrong declaration
- **Summary:** code not opened; the check may not discriminate the two supported models

### B-05: Talos X-EDS zero counts through TIA

**Check.** An operational observation with no data shown. The workaround is described.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2.1, p.4
- **Would settle it:** the two spectra from the same detector via TIA and AutoScript
- **Summary:** asserted without data

### B-06: deployed on four microscopes

**Check.** Only JEM-F200 and ThemIS data are shown; no archive or log from either Talos is presented or listed in the data statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.1; Data availability
- **Would settle it:** one archive from each Talos
- **Summary:** no evidence from the two Stanford microscopes

## Group B summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
