# Review of "STEM-Bank-26: An Open Dataset of Analytical Scanning Transmission Electron Microscopy Images and Spectra"

| | |
|---|---|
| Paper | arXiv:2610.36086v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper releases five years of analytical STEM data from one microscope and reports about 37,900 images, about 12,700 EDS and EELS spectrum images, 1,095 samples and 1,499 sessions. The image count and spectroscopy coverage are consistent with the paper's own figures and tables, and several limits are stated plainly. The main gaps are that the sample count is an unaudited inference and that the conclusion says the trajectories hold the context for spectroscopy choices, which is not shown. The deposit itself could not be opened in this review.

**In plain language.** The authors are sharing a large collection of electron-microscope pictures and measurements. It looks useful and large. The number of different materials is a computer's guess from file names, and one table does not quite match the totals. We could not open the collection to check.

## 2. What the paper establishes

- The image and spectrum-image totals are consistent with the figures, counting data cubes and excluding survey images (A-01, A-04).
- Spectroscopy data accompany 65.5% of the 1,499 sessions, by Table 3 (A-03).
- Sessions and trajectories are defined by stated rules, with thresholds called arbitrary and adjustable (B-01, B-02).
- Element labels taken from names agree with a manual audit at about 93% F1 on labelled samples (B-03).
- Session lengths are broad, with a median of 13 images (B-06, B-07, C-05).
- The limits of saved-file trajectories and missing lens data are stated (C-01, C-02).
- Among the sets compared, none combines images with EDS and EELS, and no larger one surfaced here (D-01, D-03).
- The instrument and period are identified, and published data sharing is shown to be limited (A-13, D-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Sample count is an unaudited inference (A-02)

1,095 comes from names and paths; Sec. 3 says it is inferred and Fig. A.3 gives rules for generic names. Still, the one example entry uses a group folder, "Vohs group", as the sample part of its session key, with a generic file name. Element labels were audited; sample identity was not. Resolution: audit sample assignment and give an error range.

#### I-2: Trajectories are claimed to hold decision context (C-03)

The paper calls the trajectories partial and lists missing live search, operator inputs and lens parameters, but Sec. 4 says they contain the context for choosing where to acquire an SI. No test shows that preceding frames predict that choice. What is established: the saved images before each SI, with whatever settings were stored. Resolution: a baseline test, or narrower wording.

## 4. Minor and cosmetic points

- A-05, A-06: URLs, licence and a code repository are given, but no DOI or record identifier. The hosts were blocked and the repository was not opened, so presence and contents are unchecked. This is mainly a limit of this review.
- B-05: Table 2's mean of 27.85 images per session implies 41,747 images against 37,921 (mean 25.30), and Fig. 2b allows at most about 38,900. Survey images, excluded from the total (Sec. 3), may explain it.
- A-04 (supported, caveat): Table 2 and Figs. 2c, 2d indicate about 7,000 acquisitions against 12,703 spectrum images; say how cubes map to acquisitions.
- A-08: the 40 "randomly sampled ADF-STEM images" include a frequency-domain pattern, a blank frame, a mostly black aborted scan and a white-field image. Add file-type and quality tags.
- A-07: listed metadata fields are empty in the only example.
- A-09: size shares have no figure; 9 of 40 random images are 512x512 against a stated 6.1%.
- A-10: 63.9% reproduces from about 7,070 entries, not 12,703.
- A-11, A-12: survey-image pairing and 45-minute build time are unverified.
- B-04: sample-level F1 (89.7%) is below both precision and recall; define it.
- B-08: trajectory node total is about 0.4% above images plus acquisitions.
- B-09: no count by application class.
- C-04: "only feasible way" is not argued against prospective logging.
- C-06: Fig. 1 shows no oxidation-state analysis; the orbital panel is an illustration.
- D-02: scarcity of multi-year datasets is not surveyed.
- D-04: Channing et al. report more than 130 samples, so one comparison count exists.
- D-05: unique samples per modality and spectral element coverage are not reported.
- D-06: the cited agent is not a text-only assistant.
- Table 3 prints 34.48% for 517/1,499 = 34.49% (A-03, cosmetic).
- File paths carry group names; the paper does not discuss permission from sample owners (observation, not a claim).

## 6. References

Ede 2020 supports its image counts; Channing 2026, Sytwu 2023 and EELSDB support the image-only or spectrum-only character in full or in part. The sizes in Table 1 (429, 128, 33.7 GB, 7.82 MB) and the 290 EELS spectra were not confirmed; Sytwu's 407 is confirmed only through Channing 2026. Wall 2026 supports D-06 only in part. Ivanova 2025 supports the data-loss statement; Kalinin 2026 could not be judged from its abstract.

## 7. Methods

Counting units and populations should be stated (topic 1). Sample and session inference lacks an audit, while element labels have one (topic 2). Random examples are shown, which helps, and they reveal unfiltered frames (topic 3). Lens limits are stated; angles, dispersion and calibration are not (topic 4). The trajectory rule is clear but untested for sensitivity (topic 5). The release lacks a persistent identifier (topic 6).

## 8. What would settle the open questions

1. A sample-identity audit (I-1).
2. A next-action or SI-location baseline, or narrower wording (I-2).
3. A file and acquisition count table generated from the released database, with file-type and quality tags.
4. A DOI-bearing deposit with a manifest and tagged code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 929 GB, 37,921 STEM images | established |
| A-02: 1,095 samples, 1,499 sessions | established in part |
| A-03: spectroscopy for 65.5% of sessions | established |
| A-04: 4,996 EDS and 7,707 EELS spectrum images | established |
| A-05: full dataset and code available, CC BY 4.0 | not established |
| A-06: tools provided | not established |
| B-02: trajectories extracted from metadata | established |
| D-01: largest integrated open dataset, to the authors' knowledge | established |

"Not established" for A-05 and A-06 means they could not be checked here (Cannot Evaluate). D-01 is conditional on A-05. "Established" for A-01 and A-04 rests on the paper's internal consistency, not on the files.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Size and image count | 2 | Supported | none | Medium |
| A-02 | Samples and sessions | 2 | Partially Supported | Major | Medium |
| A-03 | Spectroscopy coverage | 1 | Supported | none | High |
| A-04 | Spectrum image counts | 2 | Supported | none | Medium |
| A-05 | Availability and licence | 1 | Cannot Evaluate | Minor | Low |
| A-06 | Dataset-building tools | 1 | Cannot Evaluate | Minor | Low |
| A-07 | Metadata retained | 1 | Partially Supported | Minor | Medium |
| A-08 | Appendix sample images | 1 | Contradicted | Minor | High |
| A-09 | Image dimensions | 1 | Cannot Evaluate | Minor | Low |
| A-10 | Spectrum image sizes | 1 | Partially Supported | Minor | Medium |
| A-11 | Survey images | 1 | Cannot Evaluate | Minor | Low |
| A-12 | Build time | 1 | Cannot Evaluate | Minor | Low |
| A-13 | Instrument and period | 1 | Supported | none | Medium |
| B-01 | Session definition | 1 | Supported | none | High |
| B-02 | Trajectory extraction | 1 | Supported | none | Medium |
| B-03 | Element label audit | 1 | Supported | none | Medium |
| B-04 | Sample-level metrics | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Images per session | 1 | Contradicted | Minor | Medium |
| B-06 | Session length shares | 1 | Supported | none | Medium |
| B-07 | SI-only sessions | 1 | Supported | none | Medium |
| B-08 | Trajectory statistics | 1 | Cannot Evaluate | Minor | Medium |
| B-09 | Sample mix | 1 | Partially Supported | Minor | Medium |
| C-01 | Snapshot limitation | 1 | Supported | none | High |
| C-02 | Lens parameters absent | 1 | Supported | none | Medium |
| C-03 | Context for choosing SI | 2 | Partially Supported | Major | Medium |
| C-04 | Only feasible route | 2 | Unsupported | Minor | Medium |
| C-05 | Coverage conclusion | 1 | Supported | none | Medium |
| C-06 | Figure 1 analysis example | 1 | Partially Supported | Minor | Medium |
| D-01 | Largest integrated dataset | 2 | Supported | none | Medium |
| D-02 | Few multi-year datasets | 1 | Partially Supported | Minor | Medium |
| D-03 | Prior sets lack spectra | 1 | Supported | none | High |
| D-04 | Counts not comparable | 1 | Partially Supported | Minor | Medium |
| D-05 | Against public spectrum databases | 2 | Partially Supported | Minor | Medium |
| D-06 | Prior automation | 1 | Partially Supported | Minor | Medium |
| D-07 | Data-sharing commentaries | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ede 2020 | full_text | confirmed |
| C-002 | Channing et al. 2026 | full_text | confirmed |
| C-003 | Sytwu et al. 2023 | full_text | confirmed |
| C-004 | Ewels et al. 2016 | full_text | confirmed |
| C-005 | Wall et al. 2026 | full_text | confirmed |
| C-006 | Ivanova et al. 2025 | abstract | confirmed |
| C-007 | Kalinin et al. 2026 | abstract | unverified |
| C-010 | Gebru et al., Datasheets for Datasets | full_text | confirmed |
| C-011 | Wilkinson et al. 2016, FAIR | full_text | confirmed |

## Appendix C: Limits of this review

- The dataset (Hugging Face, Materials Data Facility) was not reachable; nothing was verified against the files.
- The code repository was not opened: attaching it was denied by the session's permission classifier.
- EELSDB, Dryad and some publisher pages were unreachable; preprints or abstracts were used.
- Values from Fig. 2 were measured from the embedded image; bar sums carry about 1% or larger uncertainty and log-bin limits wider ones.
- The judgement that Fig. A.1 panels are not ADF micrographs is visual.
- Instrument-practice items without a source (P-14, trajectory sensitivity) are unverified judgement.
