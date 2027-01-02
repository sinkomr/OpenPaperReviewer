# Group B: Sources and intensities

### B-01: Independence of the two inputs

**Claim (verbatim).** "For the HOM interference measurements, two independent WCP sources, denoted as WCP A and B, are generated using the laser source, intensity modulator, and variable optical attenuator" (§3, p. 3; title)

**Internal evidence.** §2 describes one distributed-feedback laser, and §3 says both WCPs are generated using 'the laser source' of §2. No second laser, phase randomizer or decorrelating delay is described. The laser linewidth is 100 kHz, so its coherence time is microseconds; two arms of nominally equal 50 km length do not by themselves decorrelate the phase.

**Literature.** The works the paper relies on for HOM with weak coherent states use phase-randomized states [C-001, C-003], and Eq. 4 assumes them.

**Alternatives.** Slow fibre phase drift over the acquisition may average the relative phase, and the measured threshold visibility near 46 % indicates that it was largely averaged. Averaging is not the same as independent or per-pulse randomized sources.

**Standard practice.** A careful demonstration states the source arrangement and shows the phase is uniform (P-18).

**Strongest reading.** Two separately prepared pulse trains, probably from one laser, were interfered with a relative phase that averaged out well enough to give a near-50 % threshold dip.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2 p. 3, §3 p. 3, Fig. 2a; C-001; C-003
- **Would settle it:** A description of the sources: number of lasers and modulators, how the relative optical phase is randomized, and a measurement showing that no first-order interference remains.
- **Summary:** Two pulse trains are interfered, but one laser is described and no phase randomization or independence test is given.

### B-02: Where the mean photon numbers are defined

**Claim (verbatim).** "These mean photon numbers are set at the input to each 50 km fiber, before transmission." (§3, p. 5)

**Internal evidence.** Two numbers test this. (i) At the 3000 ps points a HIGH response needs two photons in one pulse. For Poisson light with x detected photons per detector, shared between two well separated pulses, and HIGH only for two or more in one pulse, the two-detector HIGH fraction is 0.130 at x = 0.26; the measured far value at μ = 0.56 is 0.131 (Fig. 2d). So each detector receives about 0.26 detected photons per pulse pair, that is about half of the 0.56 of one input after all losses. With the 0.2 dB/km the paper assumes elsewhere, 50 km is 10 dB, giving x of at most about 0.056 and a far HIGH fraction of about 0.03. (ii) Y11,far = 0.448 (Fig. 4b) is the chance that one photon at each input gives a coincidence; for a 50:50 splitter it is at most 0.5η², so it needs η ≈ 0.95 per arm if p_n in Eq. 4 refers to μ at the fibre input.

**Literature.** No outside source is needed beyond Poisson counting.

**Alternatives.** The quoted μ may instead be the value after the fibre, the fibres may not have been in the path (Fig. 2a draws none), or Eq. 4 may use detected photon numbers ('effective photon-number statistics', S3, not supplied). After-pulses or noise would not plausibly give a HIGH fraction that follows Poisson scaling across all five μ. The text rules none of these out.

**Standard practice.** Input powers and losses are normally tabulated for such a measurement (P-16).

**Strongest reading.** The μ values are consistent with being defined much nearer the detectors than the fibre input.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §3 p. 5, Fig. 3c, Fig. 4b, §4 p. 11 (0.2 dB/km)
- **Would settle it:** The optical power at the combiner inputs and detectors for each μ, the measured fibre loss, and the definition of the 'effective photon-number statistics' of S3.
- **Summary:** The measured HIGH fraction and Y11 near 0.45 need far less loss than 50 km of fibre gives.

## Group B summary

- Verdicts: 0 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02
- Registry changes made in this phase: none
