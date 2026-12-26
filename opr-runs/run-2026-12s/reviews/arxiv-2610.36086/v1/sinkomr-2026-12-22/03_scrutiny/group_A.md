# Group A: Dataset content and release

### A-01: Size and image count

**Claim (verbatim).** "We introduce STEM-Bank-26, a 929 GB open dataset of 37,921 STEM images" (Abstract; Table 1)

**Internal evidence.** The count is the same in the abstract, Sec. 3 and Table 1. Fig. 2b implies roughly 31,800 to 38,900 images, which contains 37,921. Sec. 3 says the survey images saved with each spectrum image are not included in this count. Table 2's mean (27.85 x 1,499 = 41,747) does not match; that is judged under B-05. Fig. 2a sums to about 44,500 entries, near images plus one survey image per acquisition (speculation). The 929 GB figure is only stated.

**Literature.** Not applicable.

**Alternatives.** The count may include files that are not micrographs. Fig. A.1, described as random images, shows one frequency-domain pattern (1 of 40; 95% interval about 0.4-13%). Its blank and aborted frames are still STEM scans, and the white-field frame may be a STEM image from another detector.

**Standard practice.** A datasheet would state exclusion rules and the share of unusable frames (P-6, P-12).

**Strongest reading.** As written, as a count of image files; it is not a count of usable ADF micrographs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3; Table 1; Fig. 2b
- **Summary:** The count agrees across text, Table 1 and Fig. 2b; size is stated only, and some files may not be micrographs.

### A-02: Samples and sessions

**Claim (verbatim).** "spans 1,095 material samples across 1,499 sessions" (Abstract; Sec. 3)

**Internal evidence.** Sec. 3 says the samples are inferred from filenames and metadata. Fig. A.3 gives the rules. The only example (A.4) has session_key "2019-01-16/Vohs group" and path "Vohs group/JEOL image 1 0014.dm3": the sample part of the key is a group folder and the file name is generic. The audit (Table A.1) tests element labels, not sample identity.

**Literature.** Not applicable.

**Alternatives.** One physical sample under different names on different days, or several samples under one folder, would move the count either way.

**Standard practice.** An audit of sample assignment with an error estimate (P-3, P-5).

**Strongest reading.** The pipeline yields 1,499 date-and-name sessions and 1,095 distinct inferred sample names. How many physical materials that is remains unmeasured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: A.3; A.4; Sec. 3
- **Would settle it:** A manual audit of sample assignment on a random set of sessions, giving an error range on 1,095.
- **Summary:** The counts are pipeline output from file and folder names; sample identity is never audited and the example shows a group folder as sample.

### A-03: Spectroscopy coverage

**Claim (verbatim).** "includes energy-dispersive spectroscopy (EDS) or electron-energy loss spectroscopy (EELS) data for 65.5% of sessions" (Abstract; Table 3)

**Internal evidence.** (341 + 161 + 480) / 1,499 = 982 / 1,499 = 65.51%, and 517 + 982 = 1,499. The "None" share is 34.49%, printed as 34.48%, a rounding slip.

**Literature.** Not applicable.

**Alternatives.** The share depends on the session definition, which is stated.

**Standard practice.** Met (P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 3
- **Summary:** Table 3 recomputes: (341+161+480)/1499 = 65.5%.

### A-04: Spectrum image counts

**Claim (verbatim).** "The dataset is comprised of 37,921 STEM images, 4,996 EDS spectrum images and 7,707 EELS spectrum images" (Sec. 3; Table 1)

**Internal evidence.** Sec. 2 defines a spectrum image as a cube of two spatial and one spectral dimension, and says EDS and EELS can be collected simultaneously. Table 2 counts a different unit, "SI acquisitions": 4.63 per session x 1,499 = 6,940 (Fig. 2c: 6,600 to 7,040). One acquisition can then give an EDS cube and one or more EELS cubes, so 12,703 cubes from about 6,940 acquisitions is consistent. Fig. 2f holds about 7,600 entries, close to 7,707.

**Literature.** Not applicable.

**Alternatives.** Several EELS cubes per acquisition, for example low-loss and core-loss recorded together, would explain 7,707 (speculation; the 0-250 eV bar in Fig. 2f, about 1,390, is compatible). The paper does not say how cubes map to acquisitions.

**Standard practice.** Report both cubes and independent scan areas (P-10). This is missing and is a clarification: 12,703 should not be read as 12,703 separate areas.

**Strongest reading.** As written, counting data cubes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; Table 1; Table 2; Fig. 2f
- **Summary:** Consistent if cubes are counted; Table 2's roughly 6,940 acquisitions are a different unit, and the mapping is not stated.

### A-05: Availability and licence

**Claim (verbatim).** "The full dataset and codebase is available at https://huggingface.co/buckets/ghollyer/STEM-Bank-26 and at the Materials Data Facility" (Sec. 5)

**Internal evidence.** Two URLs and a CC BY 4.0 statement. The Materials Data Facility link is the site's front page, with no record identifier or DOI.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** A persistent identifier for the exact version described (P-1, P-13) [C-011].

**Strongest reading.** The authors state where the data are. Presence, completeness, size and licence were not checked: the hosts were blocked in this run.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 5
- **Would settle it:** Opening the deposit and checking its file counts and size against the paper; a DOI for that version.
- **Summary:** Neither host nor the code repository could be opened; no DOI or record identifier is given.

### A-06: Dataset-building tools

**Claim (verbatim).** "provide tools for building similar datasets from archival data" (Abstract; Sec. 1; Sec. 3)

**Internal evidence.** Sec. 3 and 5 say scripts are provided. Fig. A.3 describes sample and session assignment. No version or commit is cited.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Released, versioned code (P-2).

**Strongest reading.** Scripts are stated to exist. Whether they run on other archives is untested in the paper and unchecked here.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 5; A.3
- **Would settle it:** Running the released scripts on a DigitalMicrograph archive from another instrument.
- **Summary:** The scripts were not opened; the paper gives a flow chart for sessions but no code-level description of trajectory building.

### A-07: Metadata retained

**Claim (verbatim).** "Files retain the metadata available at time of acquisition including stage position, timestamp, magnification, dwell time, camera length, calibrated intensity and spectroscopy parameters." (Sec. 2)

**Internal evidence.** In A.4 dwell_time, camera_length, beam_energy and magnification_text are empty, and probe current and size are 0.0; magnification (3Mx) and voltage (80kV) appear in formatted fields. Sec. 3 states that some fields are missing. The files may hold tags that the database did not extract.

**Literature.** Not applicable.

**Alternatives.** Missing extraction rather than missing data.

**Standard practice.** A fill-rate for each field (P-6, P-14).

**Strongest reading.** Files carry what the software saved, which does not always include the listed fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: A.4; Sec. 3
- **Would settle it:** A table of the fraction of files with each field filled.
- **Summary:** The only example entry, an ADF image, has empty dwell time and camera length; magnification appears only as formatted text.

### A-08: Appendix sample images

**Claim (verbatim).** "40 randomly sampled ADF-STEM images" (Fig. A.1 caption, p.8)

**Internal evidence.** Row 1 has a bright central peak with axial streaks on black (5Mx, 2019-09-26), the form of a Fourier transform or diffraction-type pattern, and a scan about three quarters black (1.2Mx, 2019-11-04). Row 3 has an essentially blank frame (2Mx, 2024-04-12). Row 8 has a dark object on a white field (100kx), the contrast expected in bright field and not in ADF, though a display inversion or saturation could also produce it.

**Literature.** Not applicable.

**Alternatives.** The frequency pattern could be a live FFT saved as an image; it is still not an ADF image. The blank and aborted frames may be real ADF scans, but of no specimen.

**Standard practice.** Frame-type labels or a quality filter (P-6, P-12).

**Strongest reading.** Forty images drawn from the dataset, mostly ADF micrographs, including several unusable or non-ADF frames. The error is in a caption; no conclusion claims the release is curated (Sec. 2: files are free of post-session processing), so a caveat or file tags would fix it. This also bears on the use of the count in A-01.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. A.1
- **Would settle it:** Detector and data-type tags for each of the 40 files.
- **Summary:** The panel contains a frequency-domain pattern, a blank frame and an aborted scan, which are not ADF-STEM images of a specimen.

### A-09: Image dimensions

**Claim (verbatim).** "STEM images are predominantly of dimension 1024x1024 (90.8%) with 512x512 (6.1%) and 2048x2048 (0.97%)" (Sec. 3, p.4)

**Internal evidence.** No figure or table. In Fig. A.1, 9 of 40 are 512x512. For a true share of 6.1% and independent uniform draws, the chance of 9 or more is about 6 x 10^-4.

**Literature.** Not applicable.

**Alternatives.** The 40 may have been stratified or drawn from a different file list; or the percentages count another population. The data were not accessible.

**Standard practice.** A count per size, and the sampling rule for examples (P-9, P-11).

**Strongest reading.** 1024x1024 is the most common size.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. A.1
- **Would settle it:** A count of files by dimension from the released database.
- **Summary:** No distribution is shown, and the 40 random images have 22.5% at 512x512.

### A-10: Spectrum image sizes

**Check.** Bins between about 10^3 and 10^4 in Fig. 2d hold about 4,510 of 7,070 (63.8%, bin edges approximate), matching 63.9%. The match depends on excluding the bin that straddles 10^3 (about 615 entries; with it the share is about 72%). The figure appears to count something like acquisitions, not the 12,703 cubes of Sec. 3. The percentage holds for that population.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Stating the unit plotted in Fig. 2d.
- **Summary:** The share reproduces from Fig. 2d, but its population is about 7,070, not the 12,703 spectrum images.

### A-11: Survey images

**Check.** No count of linked survey images is given, and the deposit could not be opened.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3
- **Would settle it:** A count of spectrum images with a linked survey image.
- **Summary:** Stated without a count; the files were not accessible.

### A-12: Build time

**Check.** No hardware, storage type or code version is given, and the code was not run. Nothing else depends on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3
- **Would settle it:** Hardware and storage description with a repeat run.
- **Summary:** Run time with no hardware description; code not run.

### A-13: Instrument and period

**Check.** Sec. 2 names a JEOL NEOARM with data from 2019 to 2024; Fig. A.1 dates run from 2019-08 to 2024-04 and A.4 shows 2019-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sec. 2 names one NEOARM; example dates run from 2019 to 2024.

## Group A summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 5 Cannot Evaluate
- Claims that other groups depend on: A-01, A-04, A-05
- Registry changes made in this phase: none
