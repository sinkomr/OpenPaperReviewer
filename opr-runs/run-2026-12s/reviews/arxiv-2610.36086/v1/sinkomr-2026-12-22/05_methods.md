# Methods deep-dive

## Topic 1: What is counted

**What the paper does.** Counts STEM images, EDS and EELS spectrum images, sessions, samples and trajectories (Sec. 3, Tables 1-3, Fig. 2).

**What standard practice requires.** A stated number of instances of each type [C-010], with one defined unit per count and the same population in text, tables and figures (reviewer judgement).

**Assessment.** Partial gap. Table 3 and the session-length shares recompute exactly. Table 2's image mean gives 41,747 against 37,921; survey images, which Sec. 3 excludes from the total, may account for it. About 7,000 SI acquisitions against 12,703 spectrum images is consistent with several cubes per acquisition, but the mapping is not stated. Fig. 2a plots about 44,500 entries, population unnamed.

**Claims affected.** A-01, A-04, A-10, B-05, B-08.

**What would close it.** A count table by file type and acquisition event, regenerated from the released database by a published script.

## Topic 2: Inference of sessions and samples

**What the paper does.** Derives sample-day sessions and sample names from paths and filenames (Sec. 2, Fig. A.3); audits element labels (Table A.1).

**What standard practice requires.** A statement of whether and how data were validated [C-010]; for inferred quantities, a test against an independent truth with an error estimate (reviewer judgement).

**Assessment.** Gap for sample identity and session assignment, which are not audited. Sound in part for element labels: an audit with precision and recall is reported, though drawn only from labelled samples and with no stated ground truth.

**Claims affected.** A-02, B-03, B-04, B-09.

**What would close it.** A manual audit of random sessions and files for sample identity, drawn from all of them.

## Topic 3: Content and quality of the image files

**What the paper does.** Releases raw .dm3/.dm4 files "free of post-session processing"; shows 40 random images (Fig. A.1).

**What standard practice requires.** A statement of composition, known noise, errors and redundancy [C-010].

**Assessment.** Showing random images is good practice and lets a reader see the gap: a frequency-domain pattern, a blank frame, an aborted scan and a white-field image are among them. No filter or label is described.

**Claims affected.** A-01, A-08, A-09.

**What would close it.** Per-file type tags and quality flags.

## Topic 4: Acquisition metadata and calibration

**What the paper does.** Extracts stored tags into SQLite and states limits: lens parameters absent, some fields missing or duplicated (Sec. 3, A.4).

**What standard practice requires.** For quantitative reuse of EELS and EDS: accelerating voltage, convergence and collection angles, energy dispersion, dwell time and calibration state for each spectrum (unverified judgement, P-14).

**Assessment.** The limits on lens data are stated. Angles, ADF range, dispersion and any calibration of pixel size or energy scale are not discussed; fill rates are not given.

**Claims affected.** A-07, C-02, C-03, D-05.

**What would close it.** A per-field fill-rate table and a calibration statement.

## Topic 5: Trajectories

**What the paper does.** Links consecutive images and SI within 1 hour or 50 microns, calling the thresholds arbitrary (Sec. 2).

**What standard practice requires.** A sensitivity check for arbitrary thresholds, and a test for any claim that the sequence carries decision information (unverified judgement).

**Assessment.** The rule and its missing information are stated plainly. No sensitivity table and no predictive test.

**Claims affected.** B-02, B-08, C-03, C-04.

**What would close it.** Trajectory counts for several thresholds; a next-action baseline.

## Topic 6: Availability

**What the paper does.** Gives two data hosts, a code repository and CC BY 4.0 (Sec. 5).

**What standard practice requires.** A persistent identifier and rich metadata for a findable, reusable release [C-011].

**Assessment.** Gap in identification: no DOI or record id. Contents could not be checked in this run.

**Claims affected.** A-05, A-06, A-11, A-12, D-01.

**What would close it.** A DOI for the version described, with a manifest.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data location and identifier | departs | A-05; Topic 6 |
| P-2 | Code available or described | not enough detail to tell | A-06; Topic 6 |
| P-3 | Uncertainty on inferred counts | departs | A-02; Topic 2 |
| P-4 | Instrument calibrations described | departs | Topic 4 |
| P-5 | Inference tested against truth | departs | A-02, C-03; Topic 2 |
| P-6 | Processing and exclusions described | departs | A-08; Topic 3 |
| P-7 | Sensitivity to thresholds | departs | B-02; Topic 5 |
| P-8 | Conclusions match results | departs | C-03 |
| P-9 | Counts agree and recompute | departs | B-05, A-04; Topic 1 |
| P-10 | Unit of counting defined | departs | A-04; Topic 1 |
| P-11 | Selection and audit disclosed | not enough detail to tell | B-03, A-09 |
| P-12 | Datasheet-style account | departs | Topic 3 |
| P-13 | Persistent identifier and metadata | departs | A-05; Topic 6 |
| P-14 | Spectroscopy conditions available | not enough detail to tell | Topic 4 |

## Effect on verdicts

No verdict changed.
