# Extraction

## 1. Bibliographic header
- Title: First Cobotic-Assisted String Assembly of PIP-II SSR2 Cavities at Fermilab
- Authors as printed: M. Parise, T. Aiazzi, C. Narug
- Venue: arXiv:2609.17733v1 (15 Sep 2026), physics.acc-ph; listing comment "33rd Linear Accelerator Conference - LINAC 2026"; FERMILAB-CONF-26-0614-PIP2-TD. 5 pages. Publicly available.
- Notices: none found on https://arxiv.org/abs/2609.17733v1 (no withdrawal, no comment of correction, no ancillary files).

## 2. Abstract (verbatim, from the PDF; the listing text is the same apart from line-break hyphenation)
"Achieving robotic-assisted string assembly has been a longstanding objective in superconducting cavity production to improve precision, repeatability, and throughput while reducing operator-dependent variability. At Fermilab, robotic systems have been successfully deployed for the installation of individual components on SSR2 cavities inside a cleanroom environment. The single-cavity installations validated the feasibility of robotic techniques and provided confidence to extend automation to the assembly of a full prototype cavity string. Leveraging lessons learned from earlier operations, the robotic system was adapted for the string assembly. This work describes the robotic-assisted assembly process in detail, including alignment strategies for coupler flanges, torque control for bellows connections, and mitigation of particulate generation in cleanroom conditions. Performance metrics of the cryomodule are presented, together with an analysis of improvements needed for robotic assembly. The effort also represents a broader R&D initiative at Fermilab to the long-term goal of scalable SRF cryomodule production."

## 3. Figures and tables
- Fig. 1 (p.1): photo, manual tooling-assisted installation.
- Table 1 (p.2): UR16e: 6 axes, 16 kg, 900 mm, load cell, force ±5.5 N, torque ±0.5 N m, ISO class 5 at ≤40% speed, PolyScope 5.
- Fig. 2 (p.2): photo, first cobotic coupler installation, Dec 2023.
- Table 2 (p.2): ppSSR2 string: 5 jacketed cavities, 3 magnets and BPMs, 9 interconnecting bellows, 2 gate valves (sum 19). Couplers not listed.
- Fig. 3 (p.2): photo, cobot with a bellows between cavities.
- Fig. 4 (p.3): photo, completed string, Oct 2025.
- Fig. 5 (p.3): photo, automated-assembly setup (cart, coupler, cameras).
- Fig. 6 (p.3): screenshot, Isaac Sim, 54 calibration poses.
- Fig. 7 (p.4): one annotated flange image; 16 hole positions on a fitted circle.
- Fig. 8 (p.4): photo captioned "Fully automated coupler installation on a PIP-II HB650 cavity".
- Fig. 9 (p.4): photo, automated cleaning prototype with particle counter.
- No numbered equations. No plot, no cavity test data, no particle counts, no torque values.
- Text values: ~5 min camera calibration, 54 poses (p.3); ~5 min coupler calibration (p.3); 15–16 of 16 holes, reprojection ~1 px (p.4); force setpoint 20–100 N, 0.5 mm steps, up to 10 mm past plane (p.4); ~1 min main assembly (p.4); HB650 gap ~0.4 mm, 12 holes (p.4).

## 4. Methods
- Samples: PIP-II SSR2 single cavities (first coupler Dec 2023; "Three more couplers and several beamline bellows", p.2). ppSSR2 string (Table 2); cobot: "nine interconnecting bellows ... as well as of three vacuum-end couplers" (p.2). Automated: "an SSR1 cavity" (p.3) and an HB650 cavity (p.4). Conclusion: "the pre-production SSR2 string" (p.5). No cavity serial numbers. No figure carries quantitative data for any sample.
- Instruments: UR16e (plus a second UR16e and a UR5e); Intel RealSense D435i; Basler a2A4508 with 16 mm lens; robot force sensing.
- Procedures: single-cavity coupler steps (p.2); camera calibration, coupler calibration (AX = YB), OWLv2 + SAM 2 detection, ellipse fit, PnP, multi-view quaternion fusion, approach and force seating (pp.3–4).
- Unstated: number of automated installations and their outcomes; measured pose/alignment accuracy; contamination measurements (particle counts, leak check, RF test before/after); string-assembly step sequence and alignment method; bellows torque procedure; flange dimensions for SSR1/HB650; cryomodule test results.

## 5. Supplementary material
None supplied; none referred to; no arXiv ancillary files.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. B-04 single-cavity installations validated feasibility (abstract), tier 1.
2. C-01 ppSSR2 string assembled Sep–Oct 2025 (body, conclusion), tier 1.
3. C-03 cobot installed/aligned nine bellows and three couplers, tier 2.
4. C-04 first cobotic-assisted assembly of a complete SRF string (title, conclusion), tier 2.
5. D-01 markerless system eliminates cavity targets (conclusion), tier 2.
6. D-02 markerless alignment and assembly system developed (conclusion), tier 2.
7. E-02 process described in detail (abstract), tier 1.
8. E-04 cryomodule performance metrics presented (abstract), tier 1.

## 8. Open questions
- Q-1 Where are the cryomodule performance metrics the abstract announces? (p.1)
- Q-2 Where is the bellows torque control the abstract announces? (p.1)
- Q-3 What data show the single-cavity installations left field emission unchanged? (p.2)
- Q-4 What does "most of the components" count, given Table 2 and 12 cobot installations? (p.2)
- Q-5 How does "first" relate to earlier cobot use on cavity strings elsewhere? (title, p.5)
- Q-6 What pose accuracy and success rate does the automated pipeline reach, over how many trials? (pp.3–4)
- Q-7 Is one camera or two used? (p.3 "dual-camera mode" vs p.4 "one camera is sufficient")
- Q-8 Was any particle or RF measurement made on the ppSSR2 string? (pp.2–3)
