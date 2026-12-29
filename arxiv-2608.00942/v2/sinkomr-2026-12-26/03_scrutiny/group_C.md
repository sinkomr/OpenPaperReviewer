# Phase 3: Group C, High-pressure results

### C-01: Phase agrees with sideband amplitude

**Claim (verbatim).** "Measurements of the temperature dependence of the phase angle were consistent with those of the side band amplitude, consistent with measurements on other systems [32, 39]." (III, p. 4)

**Internal evidence.** Only phase is shown for the 20/80 samples. In the deposit (C-001), |V|(T) at 43-60 GPa has no broad maximum of the kind the 50/50 runs show (figures/raw_sideband_amplitude.png). It does have small features where the phase does: a step near 249 K at 43 GPa and a slight slope change near 224 K at 60 GPa (recorded temperatures), a few per cent at most.

**Literature.** Refs [32, 39] not opened.

**Alternatives.** Shared steps in both channels can be circuit or thermal effects. The authors could reply that for the smallest samples drive levels were set to favour the phase (p. 3); that explains a weak amplitude, and leaves the agreement unshown.

**Standard practice.** Both channels should be shown. (P-5, P-11, P-24)

**Strongest reading.** Both channels have small features in places; neither the figures nor the deposit show an amplitude maximum that confirms an assigned Tc.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-001
- **Would settle it:** Amplitude and phase at 43-60 GPa on recorded temperature, with the assigned Tc marked on both.
- **Summary:** No amplitude is shown, and the deposited amplitude has only small steps or slope changes, not the broad maximum the criterion needs.

### C-02: Phase-angle Tc values at 43-60 GPa

**Claim (verbatim).** "Arrows indicate assigned Tc values using the criteria of Chen et al. [5]." (Fig. 4a caption, p. 5)

**Internal evidence.** The deposit (C-001) stores Tcell and Tblock for each 6.25 s row. Minus the deposited phase plus a constant offset reproduces the digitised Fig. 4a traces, noise spikes included (scale 0.97-1.00, residual 0.4-0.75°), when rows are placed on an evenly spaced grid from about 1-3 K below the first reading to below the last. On recorded temperatures an offset and straight line leave 2.7-7.9°. The rows plotted at 150, 162, 184 and 194 K were recorded at about 265, 235, 239 and 224 K (±2 K; Tblock within 0.5 K). See figures/fig4a_temperature_axis.png. No such processing is described.

**Literature.** No outside source needed.

**Alternatives.** No other temperature column is in the workbooks, and none was found by name in the project files. Against recorded temperature the phase shows no clear break at 43 or 55 GPa; at 50 and 60 GPa it turns near 235 and 224 K, without the amplitude criterion being met.

**Standard practice.** Measured temperature on the axis is the minimum requirement. (P-4, P-5, P-8, P-10, P-14)

**Strongest reading.** The deposited phase has slope changes at other temperatures; the plotted Tc values do not follow from it. Part of each bend at 43-55 GPa reflects the warming slowing down.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 5; C-001
- **Would settle it:** The published traces replotted against the recorded thermometer readings, with the processing stated; then a repeat with field dependence.
- **Summary:** The plotted temperature axis is not the recorded one: the rows marked as Tc were recorded at about 224-265 K.

### C-03: Tc reaches 190 K at 60 GPa

**Claim (verbatim).** "As pressure is increased beyond the previous limit [5], the data provides evidence that Tc increases to 190 K at 60 GPa." (III, p. 4; Abstract; Conclusions)

**Internal evidence.** No plotted point is at 190 K: Fig. 5 shows 187 and 175 K at 60 GPa; Fig. 4a marks 194 K and Fig. 4b 178.5 K. The 194 K value comes from the grid-placed phase trace (C-02). The sideband amplitude shows no broad maximum (C-01). The RF step (C-04) does lie at 175-178 K on recorded Tcell (Tblock 169-171 K), but it is one run of 740 rows with a 127-141 K gap, Tcell and Tblock differing by 6.7 K, and no field test. No uncertainty on 190 K is given.

**Literature.** Previous Bi-2223 reports reach about 136-140 K near 36-40 GPa (paper Fig. 5; C-009).

**Alternatives.** Instrumental phase drift; an electrical contact or coupling jump in the RF circuit.

**Standard practice.** Claims above 164 K need at least a reproducible, field-dependent transition on a calibrated axis. (P-3, P-10, P-11, P-21, P-22)

**Strongest reading.** No Tc above about 141 K is established by these data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b, 5; C-001
- **Would settle it:** A transition at 60 GPa on a measured temperature axis, seen in amplitude and phase, shifting with magnetic field, and reproduced in a second loading.
- **Summary:** The phase value uses a temperature axis that is not the recorded one, the amplitude shows no maximum, and the RF step at about 178 K is one run without controls.

### C-04: RF corroborates the other methods

**Claim (verbatim).** "Measurements performed on 20/80 Bi-2223 / KCl mixtures exhibit magnetic field expulsion in agreement with other techniques (Fig. 4 b)" (III, p. 4)

**Internal evidence.** In the deposit (C-001) "signal-norm" at 0.1 GPa is −3.96 × raw + 1.475, at 48 GPa 19.0 × raw + 0.08 and at 60 GPa 9.5 × raw − 0.88: the sign is reversed at 0.1 GPa only, so the raw voltage rises below that transition and falls below the high-pressure ones. The 25 GPa file starts at 127.5 K, so the plotted step near 117 K is not in it. At 48 GPa the raw trace has a second step, of similar size and opposite sense, near 284 K, outside the plotted range (which ends near 282 K), at the start of the cooling run; its background is visibly curved although the plot is flat above Tc and the caption states linear baselines. The 0.1, 48 and 60 GPa figure traces follow recorded Tcell; the 60 GPa jump is abrupt and present. The plotted 60 GPa trace runs to about 240 K, the deposited one stops at 226 K.

**Literature.** [16] (C-013) shows the method with field dependence in hydrides.

**Alternatives.** Switching or contact jumps in an RF circuit; thermometer offset.

**Standard practice.** Field dependence and a null run are normal. (P-7, P-16, P-19, P-25)

**Strongest reading.** Step-like changes are present; their origin is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-001
- **Would settle it:** RF traces with an empty-cell control, field dependence, the same sign convention, and the full temperature range.
- **Summary:** The RF steps are not shown to be superconducting and the processing differs from run to run.

### C-05: RF values 2-5 K lower

**Claim (verbatim).** "Tc values from RF methods were systematically 2-5 K lower than those observed using both the standard AC susceptibility setup and the double modulated technique, a difference that we attribute to backgrounds under the latter methods." (III, p. 4)

**Internal evidence.** Read ±1 K: 60 GPa RF 178.5 K against phase 194.0 K (15.5 K). 48 GPa RF 144 K against a phase interpolation of about 158 K. 0.1 GPa RF 98 K against about 109 K. Only near 25 GPa (117 K against about 120 K) is the difference in the stated range. No 48 GPa point appears in Fig. 5.

**Literature.** Not applicable.

**Alternatives.** The attribution to backgrounds is not tested.

**Standard practice.** Matched-pressure comparison is needed. (P-4, P-11)

**Strongest reading.** The methods differ by up to about 15 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 4b, 5
- **Would settle it:** A table of Tc from each method at matched pressures with uncertainties.
- **Summary:** The plotted differences are about 15 K at 60 GPa and about 11 K at ambient.

### C-06: All data deposited

**Claim (verbatim).** "Data Availability All data supporting this study has been uploaded to an online repository [67]." (p. 8)

**Internal evidence.** The deposit (C-001) holds AC (16-39 GPa), modulation (4.5-60 GPa), RF (0.1-60 GPa) and 50/50 workbooks. Not found in the workbooks read: traces for most Fig. 5 points, methanol/ethanol runs, the 25 GPa RF range below 127.5 K, the 60 GPa RF range above 226 K (plotted to about 240 K), the 6 GPa RF set named in the caption, DFT files. The .ogwu project files were searched for column names only; their data blocks were not decoded.

**Literature.** Not applicable.

**Alternatives.** Some may be inside the undecoded project files.

**Standard practice.** FAIR-style completeness. (P-1, P-15)

**Strongest reading.** Much of the raw data for the plotted traces is public, which made this check possible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** Deposit the missing traces, the temperature processing and the DFT inputs.
- **Summary:** Main high-pressure traces are deposited; several datasets behind figures are not.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
