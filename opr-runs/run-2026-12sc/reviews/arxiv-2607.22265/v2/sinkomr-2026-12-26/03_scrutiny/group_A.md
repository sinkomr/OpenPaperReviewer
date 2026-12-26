# Phase 3: Group A, Films and materials characterization

### A-01: Heating enlarges grains

**Claim (verbatim).** "we engineer the aluminum microstructure by heating during deposition, increasing grain size and reducing grain boundary density" (Abstract)

**Internal evidence.** Fig. 2 shows surface features coarsening monotonically, and Fig. 3 quantifies it. Fig. 4(b) shows micrometre-scale cross-section with grains a few hundred nanometres wide at 300 °C. The trend is far larger than any plausible segmentation bias.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-11, P-17.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3
- **Summary:** AFM shows the expected coarsening with substrate temperature

### A-02: Average grain sizes

**Claim (verbatim).** "The average grain size, extracted from the AFM images, increases from approximately 100 nm at room temperature to 200, 380, and 570 nm at 100, 200, and 300 ◦ C" (§2.1, Fig. 3)

**Internal evidence.** The labels of Fig. 3 match the text. The method segments tapping-mode topography by watershed and takes the maximum bounding dimension, which is larger than an equivalent diameter. Grain counts and tip radius are not given.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** Surface hillocks may contain several grains or one grain several hillocks; nothing in the paper excludes this except the three boundaries seen in one cross-section.

**Standard practice.** Crystallographic grain mapping (P-17).

**Strongest reading.** The AFM feature size grows from about 100 to about 570 nm in this definition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4; Fig. 3
- **Would settle it:** EBSD or plan-view TEM grain maps of the four films, with grain counts.
- **Summary:** AFM surface features, sized by maximum dimension, are not verified as crystallographic grains

### A-03: Grain size of 1.2 µm

**Claim (verbatim).** "increase the average grain size to 1.2 µm" (§1)

**Internal evidence.** §1 states 1.2 µm; §2.1 and Fig. 3 give 570 nm for the hottest film, a factor of 2.1 lower. 1.2 µm lies near the upper tail of the 300 °C distribution.

**Literature.** No outside source bears on this beyond the paper.

**Alternatives.** None that changes the verdict.

**Standard practice.** Checklist items P-10.

**Strongest reading.** Average feature size 570 nm at 300 °C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §1 vs §2.1 and Fig. 3
- **Would settle it:** A corrected value.
- **Summary:** The paper's own Fig. 3 and §2.1 give 570 nm

### A-04: Oxide-free substrate–metal interface

**Claim (verbatim).** "Energy-dispersive X-ray spectroscopy (EDS) confirms that the SM interface is free of oxide, with oxidation confined to the top of the aluminum film at the metal–air (MA) interface." (§2.1, Fig. 4)

**Internal evidence.** The evidence is an EDS map and line profile. §2.1 gives a spatial resolution of 20 nm. An interfacial oxide of thickness t averaged over 20 nm appears diluted by about t/20, so 1 nm gives about 5% of a bulk-oxide signal, which the noisy oxygen trace of Fig. 4(c) does not resolve. The line profile has no units or counting uncertainty. The same trace does show the native oxide at the MA surface, but only as a small bump just above the noise, so a thinner buried layer would be hard to see.

**Literature.** Ref. [41] found an oxygen peak at the substrate–metal interface of aluminium on silicon after oxide removal, using ToF-SIMS [C-001]. Nanometre-resolution STEM-EELS is what resolved interface oxides in [43] [C-003].

**Alternatives.** An oxide below the detection limit; none of the data exclude it.

**Standard practice.** Sensitivity limit for oxygen stated (P-18).

**Strongest reading.** No oxygen excess is detectable at the substrate–metal interface at 20 nm resolution.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §2.1 (20 nm resolution); C-001; C-003
- **Would settle it:** STEM-EELS across the interface and several grain boundaries at sub-nanometre resolution, or ToF-SIMS depth profiles.
- **Summary:** A 20 nm EDS map cannot exclude an oxide one or a few nanometres thick

### A-05: No detectable oxide at one boundary

**Check.** Fig. 4(b) shows the oxygen map over one boundary with no visible line of signal. As worded this is a non-detection at 20 nm, for one boundary. It does not show that no oxide is there (see A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Stated as a non-detection at the stated resolution

### A-06: Heating roughens the films

**Check.** Fig. 10 gives average roughness 2 to 22 nm and the larger metric 23 to 165 nm; Fig. 2 colour scales grow likewise. The metric called peak-to-peak in §2.4 and Fig. 10 is defined in §4 as a row-wise Rt averaged over lines, which is not the global height range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both AFM scales and bar chart show it

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: see the Depends on lines of the registry
- Registry changes made in this phase: none
