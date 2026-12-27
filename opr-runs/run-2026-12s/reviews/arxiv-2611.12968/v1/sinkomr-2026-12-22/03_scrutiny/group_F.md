# Group F: Framing and significance

### F-01: Wafer-scale p-type FeFETs

**Claim (verbatim).** "we report wafer scale 2D semiconductor-based FeFETs with Hf0.5 Zr0.5 O2 (HZO) gate stack showing unusual p-type charge transport" (Abstract)

**Internal evidence.** MoO3 is deposited on 6-inch wafers, which are then diced into 40 × 150 mm pieces for sulfurization; the film is wet-transferred. No wafer map, transferred area, yield or die positions are given (Fig. 6 has 45 devices). p-type conduction at negative gate bias is shown (Figs 4, 6).

**Literature.** None.

**Alternatives.** Devices may come from a small region.

**Standard practice.** Spatial statistics are needed for wafer scale (P-9).

**Strongest reading.** p-type FeFETs from large-area grown MoS2, with 45 devices characterised. 'Wafer-scale' could be read as describing the material (title; p23), but p6 also speaks of wafer-scale FeFETs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p23-24, Fig. 6
- **Would settle it:** A map of device metrics over the transferred area, with yield.
- **Summary:** Film growth is large-area and devices are p-type; wafer-scale device fabrication or uniformity is not shown.

### F-02: Window of 4.4 V as the device property

**Claim (verbatim).** "exhibit a large hysteresis with a memory window spanning 4.4 V under a operating voltage of ±3.8 V" (Abstract; title; Conclusion)

**Internal evidence.** Fig. 6d supports about 4.4 V median at VDS = 2 V (D-05). The abstract omits that condition. Fig. 4 shows almost no window at VDS 1.5 V and below (±4 V before annealing, ±3 V after; ±3.8 V not shown), while retention and speed are read at 0.5 V. The value is at or slightly above the ideal ferroelectric-only figure near 4.0-4.1 V. The paper states VDS = 2 V in the Fig. 6 caption, but abstract and conclusion omit it.

**Literature.** Toprasertpong et al. [C-001]: ferroelectric window tends to 2·Ec·t.

**Alternatives.** See C-03.

**Standard practice.** State the drain bias and criterion (P-10, P-11).

**Strongest reading.** A constant-current hysteresis near 4.4 V under ±3.8 V sweeps at VDS = 2 V.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4d,e; Fig. 6d; C-001
- **Would settle it:** Window versus drain bias on the same devices.
- **Summary:** Shown at VDS = 2 V only; in the lower-VDS sweeps shown (±3 and ±4 V) the hysteresis nearly disappears.

### F-03: BEOL compatibility

**Claim (verbatim).** "The demonstrated MoS2 and HZO-based FeFET shows great potential for on-chip complementary metal-oxide semiconductor (CMOS)-back-end-of-line (BEOL) compatible circuits" (Abstract; title; p21)

**Internal evidence.** Gate stack anneal 350 °C and contact anneal 300 °C fit common BEOL budgets; MoS2 growth at 970 °C is off-wafer and relies on PMMA transfer, not demonstrated on CMOS.

**Literature.** Lee et al. [C-002] report a direct process below 300 °C for comparison.

**Alternatives.** Not applicable.

**Standard practice.** State the transfer route as the condition.

**Strongest reading.** Compatible in thermal budget if a manufacturable transfer is available.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p6-8, p24; C-002
- **Summary:** As worded (potential), device-side steps are low temperature; transfer is the condition.

### F-04: First wafer-scale p-type MoS2 FeFET with ALD films

**Claim (verbatim).** "we show stable p-type FeFET operation from wafer-scale MoS2 based devices for the first time where both MoS2 and HZO are fabricated with industry-compatible ALD processes." (Introduction, p6)

**Internal evidence.** MoS2 is ALD MoO3 sulfurized at up to 970 °C (p23-24). Wafer scale is limited as in F-01.

**Literature.** A brief web search in this run found no earlier wafer-scale p-type MoS2 FeFET; search results only, so priority is not confirmed.

**Alternatives.** Not applicable.

**Standard practice.** None.

**Strongest reading.** An early report of p-type FeFETs using ALD-derived MoS2 and ALD HZO.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p23-24
- **Would settle it:** A systematic prior-art search; reword to ALD-precursor-derived MoS2.
- **Summary:** No earlier example was found in a brief search; MoS2 itself is not deposited by ALD but converted from ALD MoO3.

### F-05: Prior work all monolayer n-type

**Claim (verbatim).** "In all previous reports, a monolayer MoS2 is used as the channel with devices showing n-type conduction and hysteresis." (Introduction, p6)

**Internal evidence.** Table 1 lists few-layer (ref 58), 4 L (ref 49) and about 19 L (ref 85) MoS2 devices.

**Literature.** Zhang et al. [C-003] used few-layer exfoliated MoS2.

**Alternatives.** None.

**Standard practice.** P-8.

**Strongest reading.** Most earlier reports are n-type; not all used monolayers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; C-003
- **Would settle it:** Reword the sentence.
- **Summary:** Table 1 lists few-layer, 4-layer and 19-layer MoS2 FeFETs.

### F-06: Array-level advantages

**Claim (verbatim).** "These 1T memory cells can simplify the dense 3D integrated array architecture and offer additional practical functionalities, such as fast programming and erasing of large data arrays" (Abstract)

**Internal evidence.** Only discrete transistors are characterised.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Array disturb and block erase data.

**Strongest reading.** A general expectation for 1T FeFETs, not a result here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: whole results section
- **Would settle it:** A small array with disturb and block-erase measurements.
- **Summary:** No array, block operation or 3D structure is measured.

### F-07: Better stress stability than Si FeFETs

**Claim (verbatim).** "These results demonstrate better stability of the device under repeated gate bias stress compared to Si-FeFETs." (Results, p20)

**Internal evidence.** No numbers or reference accompany the sentence; the device reaches 1e7 cycles with degradation (E-04).

**Literature.** The introduction cites Si FeFET reliability works [refs 31-36], not opened here, without a quantitative comparison.

**Alternatives.** Different cycling conditions alone can change endurance by orders of magnitude.

**Standard practice.** Matched conditions.

**Strongest reading.** Nothing comparative is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p20
- **Would settle it:** A table of Si FeFET endurance at matched voltage and pulse width.
- **Summary:** No Si FeFET data or matched conditions are given.

## Group F summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
