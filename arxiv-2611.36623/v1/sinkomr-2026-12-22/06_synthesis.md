# Review of "A common control and data layer for automated electron microscopy"

| | |
|---|---|
| Paper | arXiv:2611.36623v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The paper's code and data deposits could not be reached from the review's network and were not opened, so claims about how the software behaves are mostly not evaluated.

## 1. Summary

The paper presents NIMBUS, software that drives JEOL and Thermo Fisher microscopes through one interface and writes NXem records. It does show data from a JEOL JEM-F200 and a Thermo Fisher ThemIS, and a JEM-F200 record that lists what the instrument could not report. The abstract is broader than the demonstrations: only the JEM-F200 data were written directly to NXem, the tomography series was taken with the earlier NIMBUS v1, the two "same code" runs differ in how they were driven and recorded, and the guardrails are described but not tested. The most important reason for these limits is that the body of the paper itself states that the ThemIS archives and the tomography archive were built afterwards.

**In plain language.** The software can collect images and spectra on two makes of electron microscope. The paper's summary suggests that everything was recorded automatically as it happened, but its own details show this was true for one of the two. The safety features are explained but their testing is not shown. The pictures in one main figure are also stretched sideways.

## 2. What the paper establishes

- One programming interface has acquired data on one JEOL and one Thermo Fisher column (B-01).
- A JEM-F200 record carries an explicit list of unavailable quantities, each acquisition event holding its optics and stage state (F-02); declared composition is kept apart from measured evidence (F-11).
- The four JEM-F200 products over one region of a Si/Ge standard, with Si and Ge lines and five resolved Ge-bearing layers, and markers that agree with the recorded pixel (D-02, D-04, D-05, D-06).
- The paper states how the ThemIS archives were made and which values the operator supplied (D-03), and how many projections were used (E-02, E-03).
- Converters of vendor files may need hand-supplied values (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Acquisition-time recording is shown for the JEM-F200 only (F-01, G-01)

The abstract says each acquisition is written directly to NXem. §3.1 says the ThemIS archives were assembled after the session, with high tension, camera length, convergence angle, probe current, imaging mode, scan rotation and defocus supplied by the operator; §3.2 says the tilt series was converted afterwards. The closing statement that every measurement leaves an interpretable record therefore rests on one instrument, and agentic use is, as §5 says, not evaluated. Resolution: scope the statements, or re-acquire with acquisition-time recording.

#### I-2: The tomography demonstration used the earlier release (E-01)

The abstract says "the same code" drives an unattended tomography acquisition. §3.2 says the series was acquired with NIMBUS v1, which did not write NeXus, and §1 says v1.0.0 lacked the vendor-independent control language and data layer. Resolution: one series with v2.0.0.

#### I-3: One unchanged workflow on both vendors is not shown (D-01)

Both instruments produced the four signal types through the NIMBUS API. The ThemIS run was notebook-driven and took convergent-beam rather than selected-area diffraction; no script or diff is shown (the after-the-fact recording is counted in I-1). The deposited notebook outputs might settle this; they were not opened. Resolution: publish the single script with both configurations.

#### I-4: The protective performance of the guardrails is not measured (C-01)

§2.2 describes sensible rules, and the conclusion rightly says they do not replace vendor interlocks. No test, violation log, unattended duration or failure count is reported. A run without incident would also follow from interlocks and supervision. Resolution: a fault-injection table.

## 4. Minor and cosmetic points

- Fig. 3 image and diffraction panels are stretched horizontally by about 14 % (D-07). As drawn, Fig. 3d shows 78° between the shortest reflections and Fig. 3h 63–65°; dividing x by 1.145 gives 71° and 70–72°, against 70.5° for Si along <110>. Scale bars hold horizontally only. This should be fixed, although no conclusion depends on it.
- Instrument location is listed as unavailable in the example record, against §4.1; the sample identifier gives fkf as preparer of a standard described as from Technoorg Linda (F-04).
- NXem, in the version shipped with pynxtools 0.17.1, has no dedicated imaging/diffraction-mode field for the column, but its free-text operation_mode could hold it; the paper's "no field" is too flat (F-05) [C-005].
- Beam unblanking before an acquisition is an exception to "no hidden state change", though restored (C-02).
- HDF5 is excluded only for SWMR with per-event groups (F-06).
- "Each implementation" built around one manufacturer is too broad (A-02); open-weight lag is given as about a year by reference [29] (A-03); the characterization bottleneck is asserted without rates, and reference [7] has an author correction (A-01).
- Tomographic reconstruction and segmentation are not validated (E-04); claims about other packages have no evidence (E-06).
- Not evaluated for want of code, data or results: B-02, B-03, B-04, B-05, B-06, C-03, C-04, D-08, E-05, F-03, F-07, F-08, F-09, F-10, G-02, A-05.
- Accelerating voltage, probe current and dwell or live times are not stated.
- Cosmetic: "Borch et al." for a reference listing Spurgeon first (A-05); "complaint" for "compliant", "Proprietory", "aquisition", "Paramters" in Fig. 1; template text "Journal Name, [year], [vol.]".

## 6. References

[34] supports its use; [44] supports the stated capability of its method (abstract). [29] supports its statement only in part. The cited NXem definition, read from a software package, bears out "no field" for the column mode only in the sense of no dedicated field. [25] and [7] could not be judged from abstracts. The code and data references (41, 47, v2.0.0) could not be read. Reference [22], cited with [23,24] for the risk of giving language models microscope control, is by its abstract about retrieval-augmented generation on private documents and supports only the hallucination part [C-007].

## 7. Methods

Sound: explicit marking of unavailable values, separation of declared and measured composition, a two-container design with a stated rationale, and deposited data with a simulator (as described). Gaps: no test results for safeguards, a differing and after-the-fact ThemIS record, unequal axis scaling in Fig. 3, unvalidated reconstruction, and missing acquisition parameters.

## 8. What would settle the open questions

1. One v2.0.0 script run on the ThemIS and JEM-F200 with acquisition-time NXem records (I-1, I-3).
2. A tilt series acquired with v2.0.0 (I-2).
3. A fault-injection table for the guardrails (I-4).
4. Fig. 3 replotted with equal axis scaling.
5. Reader inspection of the Zenodo code and NOMAD archives, which this review could not do.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: one API for JEOL and Thermo Fisher | established |
| B-02: capability check before experiments | not established (not evaluated: code not opened) |
| C-01: guardrails protect the microscope | established in part |
| D-01: same code runs the workflow on two vendors | established in part |
| E-01: the same code drives unattended tomography | established in part |
| F-01: each acquisition written directly to NXem | established in part |
| F-02: records list what was not reported | established |
| G-01: common foundation, every measurement interpretable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | characterization bottleneck | 1 | Unsupported | Minor | Medium |
| A-02 | one manufacturer per implementation | 2 | Partially Supported | Minor | Medium |
| A-03 | open models trail by a few months | 1 | Partially Supported | Minor | Medium |
| A-04 | post-hoc converters need ELN input | 1 | Supported | none | Medium |
| A-05 | description of ADAM | 1 | Cannot Evaluate | Cosmetic | Medium |
| B-01 | single API for two vendors | 2 | Supported | none | Medium |
| B-02 | capability check before experiments | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | extension without changing workflows | 2 | Cannot Evaluate | Minor | Medium |
| B-04 | gun-type check refuses mislabelled model | 1 | Cannot Evaluate | Minor | Low |
| B-05 | Talos X-EDS zero counts through TIA | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | deployed on four microscopes | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | guardrails protect the microscope | 2 | Partially Supported | Major | Medium |
| C-02 | no hidden column-state changes | 1 | Partially Supported | Minor | High |
| C-03 | single-client control | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | cleanup on failure | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | same code on two vendors | 2 | Partially Supported | Major | Medium |
| D-02 | four JEM-F200 archives | 1 | Supported | none | Medium |
| D-03 | ThemIS archives assembled afterwards | 1 | Supported | none | High |
| D-04 | X-ray line assignments | 1 | Supported | none | High |
| D-05 | maps resolve Ge layers | 1 | Supported | none | High |
| D-06 | markers from recorded coordinates | 1 | Supported | none | Medium |
| D-07 | map field and figure geometry | 1 | Partially Supported | Minor | High |
| D-08 | diffraction at spectrum positions | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | unattended tomography by the same code | 2 | Partially Supported | Major | High |
| E-02 | 29 projections without intervention | 1 | Supported | none | Medium |
| E-03 | usable range and projection count | 1 | Supported | none | High |
| E-04 | reconstruction compensates missing wedge | 2 | Partially Supported | Minor | Medium |
| E-05 | Bayesian autofocus implemented | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | existing tomography packages cannot be modified | 1 | Unsupported | Minor | Medium |
| F-01 | each acquisition written directly to NXem | 2 | Partially Supported | Major | High |
| F-02 | records list unavailable quantities | 1 | Supported | none | Medium |
| F-03 | state queried before each signal | 2 | Cannot Evaluate | Minor | Medium |
| F-04 | institute and location in every archive | 1 | Contradicted | Minor | High |
| F-05 | NXem has no imaging-mode field | 1 | Partially Supported | Minor | Medium |
| F-06 | HDF5 ruled out as live container | 1 | Partially Supported | Minor | Medium |
| F-07 | interrupted write affects one chunk | 1 | Cannot Evaluate | Minor | Medium |
| F-08 | packaging is repeatable | 1 | Cannot Evaluate | Minor | Medium |
| F-09 | archives identical across three sites | 1 | Cannot Evaluate | Minor | Medium |
| F-10 | interrupted runs can resume | 1 | Cannot Evaluate | Minor | Medium |
| F-11 | declared and measured composition kept apart | 1 | Supported | none | High |
| G-01 | common foundation with interpretable records | 2 | Partially Supported | Major | Medium |
| G-02 | excluding risky operations can create failures | 1 | Cannot Evaluate | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Instamatic, Python Package Index project page | full_text | confirmed |
| C-002 | Bengio et al., International AI Safety Report 2026 | full_text | confirmed |
| C-003 | pynxtools-em 0.2, Python Package Index page | full_text | confirmed |
| C-004 | h5py 3.16.0 documentation, docs/swmr.rst | full_text | confirmed |
| C-005 | pynxtools 0.17.1, bundled NeXus definition NXem.nxdl.xml (nexus v2026.01) | full_text | confirmed |
| C-006 | Spurgeon et al., Balancing Autonomy and Oversight in Language-Agent-Guided Physical Experimentation, Research Square (2026) | abstract | confirmed |
| C-007 | Li, Yuan and Zhang, Enhancing LLM Factual Accuracy with RAG to Counter Hallucinations (2024) | abstract | confirmed |
| C-008 | Szymanski et al., An autonomous laboratory for the accelerated synthesis of inorganic materials, Nature (2023) | abstract | confirmed |
| C-009 | Author Correction: An autonomous laboratory for the accelerated synthesis of inorganic materials, Nature (2026) | abstract | confirmed |
| C-010 | Lim et al., Missing Wedge Inpainting and Joint Alignment in Electron Tomography through Implicit Neural Representations, arXiv (2025) | abstract | confirmed |
| C-011 | NIMBUS v2.0.0 source archive, Zenodo | none | unverified |
| C-012 | Mishra, NIMBUS demonstration NXem data, NOMAD | none | unverified |
| C-013 | Emberson and Edwards, Epoch AI data insight on the open-model lag | none | unverified |
| C-014 | Crowther, DeRosier and Klug, Proc. R. Soc. A 317, 319 (1970) | none | unverified |
| C-015 | Slautin et al., Hierarchical automation of scanning probe microscopy through agentic orchestration and algorithmic control, arXiv (2026) | abstract | confirmed |
| C-016 | Wall et al., TEM Agent, npj Computational Materials (2026) | abstract | confirmed |
| C-017 | MacLeod et al., Self-driving laboratory for accelerated discovery of thin-film materials, Science Advances (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Zenodo (code v1.0.0 and v2.0.0) and NOMAD (data) were refused by the review's network; the GitHub repository is outside the session's permitted repositories. No code was run or read and no archive opened.
- The NeXus and FAIRmat web pages, Research Square, the HDF Group pages and Epoch AI were unreachable.
- Figure measurements were made on the rasters embedded in the PDF.
- Most background references were checked for record only, or not at all.
- The X-ray line energies, Si geometry and Crowther estimate rest on textbook knowledge not opened in this run.
