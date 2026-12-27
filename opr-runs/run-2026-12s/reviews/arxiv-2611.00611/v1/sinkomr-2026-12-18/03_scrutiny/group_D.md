# Group D: Full-series results

### D-01: Peak counts and the 90%

**Claim (verbatim).** "Across the full series, 17 143 peaks were fitted, 14 395 passed quality criteria, and 90% of accepted peaks were assigned to known background or reference phases." (Abstract, p. 1; Sec. 3.3, p. 7)

**Internal evidence.** The numbers in Sec. 3.3 are mutually consistent: 14 395/17 143 = 83.97% ("84.0%"); 12 958/14 395 = 90.02% ("90.0%"); 14 395 − 12 958 = 1437 (stated unexplained). The abstract's "90% of accepted peaks" is, in the body, "90.0% of the accepted first-pass peaks", of which the text names only tungsten (see D-02); the abstract's "known background or reference phases" is therefore tungsten and, if anything, two neon peaks. Fig. 4b displays the assigned points. The 90% is a count of peaks matched to library lines; no ground truth is available for correctness, so it measures how much the library explains, not accuracy. The paper does not present it as accuracy.

**Literature.** Not applicable.

**Alternatives.** A high assigned fraction is expected when tungsten has ten or more strong lines in every frame (Fig. 4b), and says little on the sparse sample-bearing frames (4%).

**Standard practice.** Counts of this kind need no uncertainty; what the criteria "quality" and "assigned" mean is the gap (P-9). Thresholds are not given.

**Strongest reading.** The software's reported counts are internally consistent, and the library explains about 90% of accepted peaks, mostly tungsten.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 7 (recomputed ratios); Fig. 4b
- **Summary:** Reported counts reproduce from each other; the 90% reflects library coverage, not accuracy.

### D-02: Marker versus gasket tungsten

**Claim (verbatim).** "Of these assignments, 6626 were attributed to the tungsten pressure marker and 6330 to tungsten from the gasket." (Sec. 3.3, p. 7)

**Internal evidence.** 6626 + 6330 = 12 956, two fewer than the 12 958 assignments stated in the preceding sentence; the remaining two are not accounted for (possibly the neon assignments in Fig. 4b, which the text does not count). Marker and gasket are both tungsten, so the same lattice matches both; how the matcher tells them apart is not described. Fig. 4b's legend has "W" and "W (gradient)" and no "marker/gasket"; whether these correspond is not stated. In Fig. 4b nearly all points are "W (gradient)" (green) and few "W" (blue), which does not look like a 6626:6330 split. Sec. 3.4 says only gasket tungsten was used for the pressure comparison.

**Literature.** Not applicable.

**Alternatives.** The labels may be assigned by pressure offset from the ruby value, in which case "marker" and "gasket" are inferred, not observed.

**Standard practice.** Two populations of one phase need the rule that separates them (P-9, P-16).

**Strongest reading.** About 12 956 of the 12 958 assignments are tungsten; the division into marker and gasket is not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 7 (sum 12 956 vs 12 958); Fig. 4b legend p. 8
- **Would settle it:** The rule separating marker from gasket tungsten and the counts per phase label including neon.
- **Summary:** The tungsten counts sum to 12 956, not 12 958, and the marker/gasket separation is unexplained.

### D-03: Re-fit recovers 1569 obscured peaks

**Claim (verbatim).** "Re-fitting after subtraction recovered 1569 additional peaks that had been obscured by the dominant known phases." (Sec. 3.3, p. 7; Fig. 4a; Sec. 5)

**Internal evidence.** The count is consistent (1437 + 1569 = 3006). The only illustration is Fig. 4a, one frame at 15 GPa, which shows one re-fitted peak (an orange circle at q ≈ 5.00 Å⁻¹, read at 300 dpi, ±0.01). It lies 0.07 Å⁻¹ above the assigned tungsten (211) line at 4.93 Å⁻¹, about one peak width, on the shoulder of a dispersion-shaped residual (amplitude ≈ ±0.5 counts at ×25 scale, against a 150-count peak). The residual panel shows similar derivative-shaped structures at the other assigned lines (q ≈ 2.85, 5.7, 6.37, 7.54), the usual mark of a small position or width mismatch between data and subtracted model. In Fig. 4c, about 30 of 38 plotted cluster markers (29–31 depending on a 0.04–0.05 Å⁻¹ cut-off) lie within about 0.04 Å⁻¹ of an assigned-tungsten marker at the same pressure, and 24 of 26 at ≥ 17 GPa (see D-05 for the method). So a large part of what was "recovered" appears at positions of already-assigned lines. The paper does not distinguish genuine weak reflections from subtraction residuals, for example by testing that recovered peaks do not scale in position or intensity with the subtracted phase, or by injecting synthetic weak peaks into a frame and counting recoveries.

**Literature.** None cited.

**Alternatives.** (i) Residuals of imperfect tungsten subtraction (position, width or profile mismatch), (ii) tungsten from a second pressure population, (iii) real sample or cell reflections hidden under tungsten lines. Nothing in the paper excludes (i) or (ii); (iii) is what the claim states.

**Standard practice.** A recovery step is validated with injected peaks or with a known weak reflection (P-8, P-11, P-25; C-004 is a general example of reporting accuracy against labelled patterns).

**Strongest reading.** The refit stage returned 1569 additional peak detections that passed the quality criteria; that they are real reflections hidden by tungsten is shown for none, and the one frame shown has its recovered peak 0.07 Å⁻¹ from an assigned line.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a p. 8 (residual shape, position of re-fitted peak); Fig. 4b–c p. 8 (coincidence with assigned lines, measured)
- **Would settle it:** Injection of synthetic weak peaks at known positions beside and on top of the tungsten lines in real frames, with the recovery and false-detection rates; or identification of at least one recovered peak in a UOTe-bearing frame that the manual analysis also found.
- **Summary:** The refit adds 1569 detections; they are not shown to be real, and the one example sits on the shoulder of a tungsten residual.

### D-04: Tracks and clusters

**Claim (verbatim).** "These were linked into 187 tracks and grouped into 104 co-occurring clusters, of which 22 contained at least three tracks." (Sec. 3.3, p. 7)

**Internal evidence.** Counts only. Fig. 4c names eight clusters with "n" values 13–18; "n" is not defined (frames or tracks?). If n counted frames, clusters with "at least three tracks" are not identifiable from the figure. Tracks (187) and clusters (104) do not tell how many are sample-associated. The clustering algorithm and thresholds are not given.

**Literature.** Not applicable.

**Alternatives.** Not applicable to a count.

**Standard practice.** A clustering step needs its criteria (P-9).

**Strongest reading.** The software produced these counts; their meaning is not defined in the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 7; Fig. 4c legend
- **Summary:** The counts are stated and not contradicted by Fig. 4c; what n means is undefined.

### D-05: Clusters as candidate sample or unknown-phase features

**Claim (verbatim).** "groups persistent unexplained reflections for follow-up as candidate sample-associated or unknown-phase features." (Abstract, p. 1; Sec. 2.4; Sec. 3.3; Fig. 4c)

**Internal evidence.** The paper's own wording is hedged ("candidate", "not as crystallographic identifications", Sec. 2.4 and the Fig. 4 caption), and Sec. 4 asks that clusters be read conservatively. The hedge does not settle whether the clusters are *unexplained*. Cluster-marker positions in Fig. 4c were compared with assigned-tungsten marker positions in Fig. 4b by locating marker centres in the 300 dpi crops (axes calibrated from tick marks; position uncertainty ≈ ±0.03 Å⁻¹ in q, ±0.3 GPa): of 38 distinct cluster markers, about 30 lie within 0.04 Å⁻¹ (29–31 depending on the 0.04–0.05 Å⁻¹ cut-off) of an assigned-tungsten marker at the same pressure; of the other 8, two lie at q ≈ 1.5 Å⁻¹ (below the tungsten lines) and six lie 0.05–0.07 Å⁻¹ from one. At 50.7 GPa the five clustered points (q = 5.81, 6.50, 7.69, 8.73, 9.21 Å⁻¹) sit on assigned-tungsten points (5.80, 6.50, 7.68, 8.70, 9.17). Above 17 GPa, 24 of 26 markers coincide. A marker at q ≈ 5.0 Å⁻¹ stays at 4.97–5.00 Å⁻¹ from 5 to 41 GPa while the tungsten (211) line moves from ≈ 4.9 to 5.0 Å⁻¹, a pressure dependence not expected of a compressing sample phase (hypothesis; sensitive to whether the tracked point is one feature). None of the 22 clusters is matched to a UOTe reflection of the manual analysis, and Fig. 3 is not linked to Fig. 4c.

**Literature.** Not applicable.

**Alternatives.** (i) Subtraction residuals of tungsten (see D-03), (ii) a second tungsten population (pressure gradient), (iii) other cell components (not in the five-entry library), (iv) sample reflections. The paper does not exclude (i)–(iii).

**Standard practice.** An "unexplained" label needs a check that the features are not at positions of library phases, plus a link to known sample peaks (P-8, P-12).

**Strongest reading.** The software groups co-occurring residual peaks into tracks and clusters, and some features near 1.5 Å⁻¹ and in the low-pressure range may be of interest. That the clusters at higher pressure are not leftovers of the tungsten assigned in Fig. 4b is not shown, and none of them is shown to be sample-associated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03
- **Basis:** paper: Fig. 4b and 4c p. 8, measured coincidence; Sec. 2.4 p. 5
- **Would settle it:** For each of the 22 clusters, the offset from the nearest predicted reflection of every library phase at that pressure, and the match of the cluster d-spacings to the manual UOTe reflection list.
- **Summary:** Most clustered points in Fig. 4c coincide in q with assigned tungsten points, and none is linked to UOTe.

### D-06: Tractable set, coherent unexplained reflections, traceable record

**Claim (verbatim).** "SeriesXRD therefore converts large, background-dominated diffraction series into a tractable set of phase assignments and coherent unexplained reflections while retaining a traceable record of each decision." (Abstract, p. 1; Sec. 3.5)

**Internal evidence.** "Tractable" is supported by the numbers: 1288 frames reduce to 187 tracks and 22 clusters of at least three tracks (Sec. 3.3). The phase assignments are tungsten and neon (Fig. 4b). "Coherent unexplained reflections" rests on D-05. "A traceable record of each decision" rests on the statements that fits are "retained with quality flags rather than silently discarded" (Sec. 2.2) and that the result "can be inspected through the fitted peaks, assignments, subtracted patterns and residual tracks" (Sec. 3.5); no example of this record (a file, a table, a frame with its decisions) is shown. The statement that the record exists is a description of software features and is plausible; the repository was not reachable.

**Literature.** Not applicable.

**Alternatives.** Not applicable to the first part; see D-05 for the second.

**Standard practice.** An audit-trail claim is normally shown with an example (P-2, P-10).

**Strongest reading.** The software reduces the series to a short list of tungsten and neon assignments and a few dozen residual groups; whether those groups are unexplained and what the record contains are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-05
- **Basis:** paper: Secs. 2.2, 3.3, 3.5; Fig. 4
- **Would settle it:** One worked example of the exported record for a single frame, and the resolution of D-05.
- **Summary:** The reduction in volume is shown; "coherent unexplained" depends on D-05 and the record is not shown.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03, D-05
- Registry changes made in this phase: none
