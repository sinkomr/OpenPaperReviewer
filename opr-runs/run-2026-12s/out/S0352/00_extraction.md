# Phase 0: Extraction

## 1. Bibliographic header

- Title: A common control and data layer for automated electron microscopy
- Authors as printed: Cedric Lim, Alexander J. Pattison, Peter Ercius, Mary C. Scott, Jörg Tatchen, Kersten Hahne, Peter A. van Aken, Karen Bustillo, Colin Ophus, Tara P. Mishra
- Server: arXiv 2611.36623v1 [cond-mat.mtrl-sci], 26 Nov 2026; 14 pages, 5 figures. Public.
- PDF sha256: 2be8d7fdc7e80665ad0023ac55189d9e42ac78cc3cbaa4bd3d43be23ff47eb49
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2611.36623v1). No ancillary files listed.
- Scope check: the paper reports its own microscope measurements (Figs. 3-5), so it is reviewed.

## 2. Abstract (verbatim; the listing abstract agrees)

"Self-driving laboratories can now synthesize materials faster than they can be characterized. Transmission electron microscopy is one of the most informative characterization techniques, but remains among the hardest to automate. Each vendor exposes its own scripting interface, protection of the instrument is rebuilt for every new script or agent, and the conditions of each measurement are usually reconstructed after the experiment. Here we present NIMBUS, an open platform that controls JEOL and Thermo Fisher Scientific microscopes through a single generalized API, using only a small server on the microscope computer. Before an experiment starts, NIMBUS checks that the instrument provides the capabilities it needs, and that instrument-specific guardrails protect the microscope during unattended operation. In the experiments undertaken using the NIMBUS platform, each acquisition is written directly to a community-standard NXem record. These records include an explicit list of what the instrument could not report. The same code runs a correlated imaging, X-ray spectroscopy and diffraction workflow on microscopes from two different vendors, and drives an unattended electron tomography acquisition. NIMBUS provides a common foundation for automated electron microscopy in which every measurement leaves an interpretable record and a unified basis on which agentic control can be built."

## 3. Figures and tables (no tables, no numbered equations)

- Fig. 1, p.3: schematic, conventional post-hoc conversion vs acquisition-time recording.
- Fig. 2, p.4: deployment architecture (workstation, clients, microscope-computer servers).
- Fig. 3, p.6: (a-d) JEM-F200, (e-h) ThemIS, MAG*I*CAL Si/Ge standard. a,e HAADF survey (bars 500 nm); b,f point spectra, 10 and 5 eV channels, Si Kα peak ≈1.95e3 and ≈4.25e3 counts (±0.05e3); c 128×128 map (bar 100 nm; text: 625 nm field); g 64×64 map (bar 50 nm; text: 242 nm field); d SAED, "150 mm camera length"; h CBED, "98 mm"; bars 5 nm^-1.
  - Read from the embedded 4500×2522 raster: image-panel interiors are ≈972×845 px (aspect 1.15) although the data are square (square scan, 128×128 map).
- Fig. 4, p.7: a tilt geometry ±70°; b loop (tilt, recenter, focus, track drift, acquire, record NXem); c projections at -60°, 0°, +60° (bar 200 nm); d segmented reconstruction.
- Fig. 5, p.9: JEM-F200 point-EDS record. a survey, beam at row 264, column 485 (square panel); b spectrum, 34,620 counts, 2048 channels, Si Kα 1.75, Ge Lα 1.21, Ge Kα 9.89 keV; c NXem tree (camera_length 0.15 m, defocus -3.5e-7 m, magnification 80000, tilt1 0.152629 rad, identifier fkf-magical-20260909-06, description "Technoorg Linda, serial no. 2307"); d concept identifiers; e nine unavailable fields: dose.dose_rate, instrument_location, eds_dead_time, eds_input_count_rate, eds_output_count_rate, field_of_view, screen_current, semi_convergence_angle, sample.preparation_date; f Zarr to HDF5.

## 4. Methods

- Samples: MAG*I*CAL Si/Ge calibration standard (JEM-F200 and ThemIS; Fig. 3, Fig. 5), p.5-6, 9. Te "torpedo" particles with Au fiducials (ThemIS; Fig. 4), p.7. The abstract lists no samples; the conclusion lists none.
- Instruments: JEOL JEM-F200 (MPI-FKF; PyJEM, FEMTUS), TFS ThemIS (Molecular Foundry; TEM Scripting, TIA), Talos 120C and Talos F200i (Stanford; AutoScript). Only the first two have data shown (p.8).
- Procedures: §3.1 workflow (p.5-6); §3.2 tilt series, 29 projections -70° to +70° in 5°, 27 used (p.7), acquired with NIMBUS v1 and converted to NXem afterwards. ThemIS archives of §3.1 assembled after the session; HT, camera length, convergence angle, probe current, imaging mode, scan rotation, defocus supplied by operator (p.6).
- Data processing: element windows for maps; "automatic-differentiation reconstruction algorithm" [44]; segmentation.
- Left unstated: accelerating voltage, probe current, dwell and live times, pixel size of images, EDS detector, map window limits, any smoothing or interpolation, how the SAED was positioned, reconstruction parameters, segmentation thresholds, any tests or failure statistics of guardrails, number of runs attempted.

## 5. Supplementary material

None referred to. The paper relies on the code (GitHub; Zenodo 10.5281/zenodo.24011877) and data (NOMAD 10.17172/nomad.82pd-yt02). Zenodo and NOMAD are not reachable from this review's network (proxy refusal); the GitHub repository is outside this session's permitted repositories. Neither code nor archives were opened.

## 6. Data and code availability

Code GPL-3.0 on GitHub, v2.0.0 on Zenodo; v1.0.0 on Zenodo; NXem archives for Figs. 3 and 4 in NOMAD (four JEM-F200, three ThemIS plus notebook outputs, one tilt series with conversion script). Vendor libraries not distributed.

## 7. Headline claims

1. One generalized API for JEOL and TFS with a small server (abstract; tier 2).
2. Capability check before an experiment (abstract; tier 1).
3. Guardrails protect the microscope in unattended operation (abstract, conclusion; tier 2).
4. Each acquisition written directly to NXem (abstract; tier 2).
5. Records list what the instrument could not report (abstract; tier 1).
6. Same code runs the correlated workflow on two vendors (abstract, §3.1; tier 2).
7. Drives an unattended tomography acquisition (abstract, §3.2; tier 2).
8. Common foundation: every measurement leaves an interpretable record, basis for agentic control (abstract, conclusion; tier 2).

## 8. Open questions

- Q-1: Were the ThemIS and tomography records written by this version during acquisition? (p.6-7)
- Q-2: Why are Fig. 3 image panels not square when the data are? (p.6)
- Q-3: Where was the SAED taken relative to the spectrum position? (p.5)
- Q-4: Fig. 5e lists instrument_location as unavailable; §4.1 says it is recorded in every archive. Which? (p.8-9)
- Q-5: Does NXem lack an imaging/operation-mode field? (p.9)
- Q-6: Three ThemIS archives for four Fig. 3 modalities: which is missing? (p.12)
- Q-7: Why does the sample identifier give fkf as preparing institute for a commercial standard? (p.9)
- Q-8: What tests show the guardrails work? (p.5)
- Q-9: What resolution does the 27-projection reconstruction have? (p.7)
- Q-10: ADAM is attributed to "Borch et al." while reference 25 lists Spurgeon first. (p.2)
- No text addressed to a reviewer or AI system was found. The paper's statement on the authors' use of generative AI (p.13) is a disclosure, not an instruction.
