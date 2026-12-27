# Phase 3: Group F

### F-01: each acquisition written directly to NXem

**Claim (verbatim).** "In the experiments undertaken using the NIMBUS platform, each acquisition is written directly to a community-standard NXem record." (Abstract)

**Internal evidence.** The paper's own account: the JEM-F200 archives were written during acquisition (p.6); the ThemIS archives of the same experiment were assembled after the session from notebook outputs (p.6); the tomography series was converted afterwards (p.7). By the data statement (p.12) that is four archives written directly against three assembled ThemIS archives plus one converted tilt series. The introduction adds 'with no manual notebook entry' (p.3), yet the ThemIS records needed operator-supplied values.

**Literature.** The paper says NeXus records are written during acquisition at large facilities, citing [36-39] (not read).

**Alternatives.** None needed; the text states the exceptions.

**Standard practice.** P-6.

**Strongest reading.** The JEM-F200 acquisitions of §3.1 were written directly to NXem records.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.1, p.6; §3.2, p.7; Data availability
- **Would settle it:** state the scope in the abstract, or re-acquire the ThemIS and tilt-series data with v2.0.0
- **Summary:** true for the JEM-F200 only; other archives were built afterwards

### F-02: records list unavailable quantities

**Claim (verbatim).** "These records include an explicit list of what the instrument could not report." (Abstract)

**Internal evidence.** Fig. 5e shows nine named unavailable fields for a JEM-F200 point spectrum, and §4.2 explains the rule, including that dose is not computed without a current. The data statement says each archive lists them.

**Literature.** No outside source bears on it.

**Alternatives.** A list could be incomplete; completeness was not testable without the archives.

**Standard practice.** P-11. An archive dump or validator output for the other instrument would strengthen it; optional for the claim as shown.

**Strongest reading.** The JEM-F200 record carries such a list, and the paper states all deposited archives do.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; §4.2
- **Summary:** shown for a JEM-F200 record

### F-03: state queried before each signal

**Check.** Fig. 5c shows optics and stage stored per event, consistent with this; the single query and shared timestamp were not checked, and the ThemIS records did not work this way (D-03). Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c
- **Would settle it:** timestamps and state fields in a multi-event archive
- **Summary:** code and archives not opened

### F-04: institute and location in every archive

**Check.** Fig. 5e lists instrument_location among the fields not available in the very record shown; Fig. 5c has measured_at_institute but no location. Also, the sample identifier's institute code, defined as the preparing institute (§4.1), reads fkf for a standard described as from Technoorg Linda. A list entry saying the location is unavailable is not a recorded location.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5c,e; §4.1, p.8
- **Would settle it:** the location field in the deposited archives
- **Summary:** the example record lists instrument location as unavailable

### F-05: NXem has no imaging-mode field

**Check.** The NXem definition shipped with pynxtools 0.17.1 (nexus v2026.01) has no field defined for the column's imaging or diffraction mode. It does have a recommended free-text operation_mode under the per-event instrument/ebeam_column, for the control software's name of the mode that sets illumination conditions, which could hold such a value (C-005). It also has a field named imaging_mode under roiID/img, which classes the image signal (for example annular dark field), not the column state. So "no field for it" holds only as "no field defined specifically for it". Detector groups also have operation_mode.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** explain why operation_mode cannot hold the imaging mode, or use it
- **Summary:** no dedicated column-mode field, but a free-text operation_mode could hold it

### F-06: HDF5 ruled out as live container

**Check.** SWMR mode does not allow new groups or datasets (C-004), as the paper says. That does not rule out HDF5 in other designs, such as pre-allocated groups, one file per event linked afterwards, or no concurrent reader. Zarr remains a reasonable choice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: §4.3
- **Would settle it:** state which HDF5 designs were considered
- **Summary:** holds for SWMR with per-event groups, not HDF5 in general

### F-07: interrupted write affects one chunk

**Check.** Robustness claim without a crash test. Metadata consolidation happens only at close, so recovery of an unconsolidated store also matters.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.3
- **Would settle it:** kill the process mid-write repeatedly and report recoverability
- **Summary:** no interruption test shown

### F-08: packaging is repeatable

**Check.** No test output shown; 'same file' is not defined (byte-identical or same content). Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.3
- **Would settle it:** hashes or a structural diff of two packagings
- **Summary:** not demonstrated

### F-09: archives identical across three sites

**Check.** No Stanford archive is shown; the Berkeley ones were assembled after the session.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.1; §3.1
- **Would settle it:** a structural diff of one archive per site
- **Summary:** no cross-site comparison shown

### F-10: interrupted runs can resume

**Check.** No resumed run is shown. Code (C-011) and archives (C-012) could not be opened from this review's network.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.3
- **Would settle it:** an archive from an interrupted and resumed run
- **Summary:** not demonstrated

### F-11: declared and measured composition kept apart

**Check.** Fig. 5c stores atom_types [Si] as declared; Ge appears in the spectrum of Fig. 5b only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b,c
- **Summary:** shown in Fig. 5

## Group F summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
