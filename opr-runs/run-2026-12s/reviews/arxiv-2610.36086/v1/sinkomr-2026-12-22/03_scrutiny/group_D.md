# Group D: Prior work and significance

### D-01: Largest integrated dataset

**Claim (verbatim).** "To our knowledge, this is the largest openly available dataset that integrates experimental STEM, EDS and EELS data across a broad distribution of samples and sessions." (Abstract; Sec. 1.1; Sec. 4)

**Internal evidence.** Table 1 lists four sets, none with STEM, EDS and EELS together. The claim is hedged by "To our knowledge". Even counted as about 7,000 spectroscopy acquisitions rather than 12,703 cubes (A-04), it stays far above those listed.

**Literature.** Ede [C-001] and Channing [C-002] report images only; Sytwu [C-003] HRTEM; EELSDB [C-004] single reference spectra. Two web searches in this run surfaced no larger integrated set, which does not prove none exists.

**Alternatives.** Unindexed institutional deposits.

**Standard practice.** A stated search; optional for a hedged claim.

**Strongest reading.** As written, on condition that the deposit is open as stated (A-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001; C-002; C-003; C-004
- **Summary:** The compared sets lack combined modalities and a search here found no larger one; openness itself was not checked.

### D-02: Few multi-year datasets

**Check.** Ivanova et al. [C-006] found over 90% of one facility's images unpublished, which supports scarcity of released data in general. The time span of published datasets is not surveyed anywhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Sec. 1
- **Would settle it:** A survey of published EM datasets with their collection periods.
- **Summary:** A cited study shows most microscope images go unpublished; it does not count multi-year datasets.

### D-03: Prior sets lack spectra

**Check.** Ede [C-001] describes STEM, TEM and exit-wave sets; Channing [C-002] HAADF-STEM images with metadata; Sytwu [C-003] HRTEM images and segmentations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three source papers describe image data only.

### D-04: Counts not comparable

**Check.** The arXiv v2 of Channing et al. [C-002] states "more than 130 material samples". Session and trajectory counts were not found there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Citing the reported sample count in Table 1.
- **Summary:** Channing et al. report more than 130 material samples, so a sample count does exist for one set.

### D-05: Against public spectrum databases

**Claim (verbatim).** "For EDS and EELS the number of spectrum images and unique samples exceeds that of current public databases but has a narrower elemental coverage" (Sec. 3, p.4)

**Internal evidence.** Thousands of spectrum images exceed the hundreds of spectra in EELSDB [C-004]. The paper gives no count of unique samples with EDS or EELS. Element coverage in Fig. A.2 comes from sample names, not recorded edges, so it cannot be compared with a spectral database. No EDS database is cited.

**Literature.** EELSDB originally held more than 200 spectra over 35 elements [C-004].

**Alternatives.** Not applicable.

**Standard practice.** Compare like quantities (P-10).

**Strongest reading.** Far more EELS spectra than EELSDB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004; paper: Sec. 3; Fig. A.2
- **Would settle it:** Elements with a recorded edge or peak, and unique samples per modality.
- **Summary:** Spectrum numbers exceed EELSDB; unique samples per modality and spectral element coverage are not reported, and no EDS database is cited.

### D-06: Prior automation

**Check.** TEM Agent [C-005] (preprint of the cited article) drives the microscope through tools without training, and reports that returning full images to the model "produced mixed results". It supports limited vision use, not a survey of all automation efforts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Wording that matches the cited work, with a survey citation for the general statement.
- **Summary:** The cited TEM Agent is an instrument-controlling LLM framework that did try image input, so 'text-only assistants' describes it poorly.

### D-07: Data-sharing commentaries

**Check.** The Ivanova abstract [C-006] supports the statement. The Kalinin 2026 abstract [C-007] does not itself mention it, and the full text was not read.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ivanova et al.'s abstract reports just over 2% of images published.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
