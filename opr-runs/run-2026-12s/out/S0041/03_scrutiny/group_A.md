# Group A: Workflow design and method claims

### A-01: What the program does

**Claim (verbatim).** "The program suppresses azimuthally localized diamond scattering, subtracts background, fits and tracks reflections between frames, matches known phases using pressure-dependent lattice parameters, subtracts confidently assigned contributions, and groups persistent unexplained reflections for follow-up as candidate sample-associated or unknown-phase features." (Abstract, p. 1)

**Internal evidence.** Sec. 2 describes each stage; Fig. 1 is a schematic; Fig. 2 shows one frame with the mean channel m, the spot-suppressed channel r and s = m − r, where strong spikes at q ≈ 5.0 and 7.0 Å⁻¹ in m are reduced in r; Fig. 4a–c shows the outputs (assigned peaks, the subtracted frame, residual tracks). The pressure-dependent matching reproduces the tungsten lines in Fig. 4a: with a third-order Birch–Murnaghan EOS for tungsten (a0 = 3.165 Å, K0 ≈ 295 GPa, K0' ≈ 4.3, recalled and not verified in this run), the (110)–(420) lines at 15 GPa fall at 2.85, 4.03, 4.94, 5.70, 6.37, 6.98, 7.54, 8.06, 8.55, 9.01 Å⁻¹, against 2.85, 4.03, 4.93, 5.7, 6.37, 6.98, 7.54, 8.06, 8.55, 9.01 read from Fig. 4a (±0.03). Thresholds (quality flags, "minimum match and confidence criteria", clustering) are not given, and the code was not read.

**Literature.** The components are standard: SNIP baseline [4, 5], pseudo-Voigt fits, Birch–Murnaghan [6] and Vinet [7] EOS. Nothing here conflicts with established practice (general knowledge; [4]–[7] were checked for their bibliographic records only and not opened).

**Alternatives.** Not applicable to a description of design.

**Standard practice.** A description of an analysis program should let a reader repeat the analysis (P-9, P-28); here that rests on the repository, which was not reachable. The diamond-suppression step is not shown to remove diamond specifically; the Fig. 2 caption says it is not meant to classify every localized reflection as diamond.

**Strongest reading.** The paper describes a six-stage workflow and shows output of each stage for a real dataset. That the software does what is listed is established at the level of a method description.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. 2; Figs. 1, 2, 4
- **Summary:** The workflow is described and its stage outputs are shown; code, thresholds and parameters were not available to check.

### A-02: Localized-scattering channel

**Check.** Eq. (1) defines s as the difference of two integrated channels; Fig. 2 (lower panel) shows s isolating the spikes that m has and r lacks. This is a definition, and the figure agrees with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** s = m − r is a defined difference, and Fig. 2 shows it isolating spikes.

### A-03: Fallback to the less aggressive channel

**Claim (verbatim).** "the program also compares the mean and spot-suppressed channels and can revert to a less aggressive channel when suppression removes substantial sample intensity." (Sec. 2.1, pp. 3–4)

**Internal evidence.** Asserted. No criterion ("substantial"), no test frame, and no statement of whether the fallback triggered on the UOTe series. Sec. 4 (p. 9) repeats that the program "tests for this failure mode and can switch fitting channels". The UOTe flake is a thin, possibly near single-crystal sample measured with a 30 nm path, which is the case the paper itself names as problematic (Sec. 4).

**Literature.** None cited.

**Alternatives.** If the fallback did not trigger, or triggered too rarely, sample reflections that are azimuthally localized could be removed with the diamond spots. Nothing shown excludes this for the UOTe frames.

**Standard practice.** A safeguard is normally shown on a case where it matters (P-8, P-11).

**Strongest reading.** The software has a described fallback mechanism; its effectiveness is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.1, Sec. 4; no test shown
- **Would settle it:** The number of UOTe-bearing frames in which the fallback triggered, with the sample peaks recovered with and without it.
- **Summary:** The fallback is described but its criterion and effect are not shown on any frame.

### A-04: Series tracking reduces missed detections

**Claim (verbatim).** "This series-resolved treatment both reduces missed detections and provides the trajectories needed to distinguish persistent sample reflections from isolated artifacts." (Sec. 2.2, p. 4)

**Internal evidence.** Asserted. The paper reports no frame-by-frame (independent) analysis of the same frames, so "reduces" has no comparator. Fig. 4b shows tracks of tungsten reflections across pressure, which supports the statement that trajectories are provided; it does not show a reduction in misses.

**Literature.** None cited.

**Alternatives.** Any higher detection count in the series run could come from the other differences in the pipeline (baseline, refit after subtraction) and not from tracking.

**Standard practice.** A comparative claim needs the comparison (P-6, P-25), for example detection counts with and without the seeding from the previous frame on frames with known sample peaks.

**Strongest reading.** Tracking provides trajectories; a reduction in missed detections is a design intent, not a shown result.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.2; no comparison shown
- **Would settle it:** The same frames run with frame-by-frame peak finding and with tracking, counting detected manual-analysis sample peaks.
- **Summary:** The improvement over frame-by-frame fitting is asserted with no comparison.

### A-05: Ranker benchmarks

**Claim (verbatim).** "Additional synthetic and labelled-pattern benchmarks of the ranker are provided with the software and Supplementary Material." (Sec. 2.3, p. 5)

**Check.** The benchmarks are said to be in Supplementary Material that the arXiv listing does not carry (no ancillary files) and in the software repository, which could not be reached (HTTP 403 through the network proxy). The ranker is described as an acceleration step and not the basis of assignments, so no headline claim leans on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; supplementary material not supplied
- **Would settle it:** The supplementary benchmark tables, or the repository's benchmark scripts and outputs.
- **Summary:** The benchmarks are in material that was not available.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
