# Group B: Biased-scan topography and current

Passages re-read: pp. 5–7, 13; Figs. 2A–K and 3A–I (cropped at 300 dpi), S2A, S4.

### B-01: Onset of roughening at +9 V (scan 6)

**Claim (verbatim).** "No significant change in surface roughness is observed during the initial scans up to scan number 5 in AFM topography images (Figure 2B-E). However, upon applying a sample bias of 9 V (scan number 6), a pronounced increase in roughness is observed" (p. 6)

**Internal evidence.** Fig. 2A gives the sequence −2, +2, −5, +5, −9, +9, −9, −9, −9 V, so scan 5 is −9 V and scan 6 is +9 V. Panel 2E, labelled "Scan 5 (−9 V)", shows strong granular roughening over roughly the lower half of the frame, with contrast that saturates the ±0.5 nm colour scale. The upper half is as smooth as scans 1–4. Fig. 2H gives RMS ≈1.2 Å for scans 1–4, ≈3.1 Å for scan 5 (a whole-frame average that dilutes the roughened half) and ≈15.3 Å for scan 6. So the roughening begins during the −9 V scan, which the text includes among the scans with "no significant change". After scan 6, roughening keeps rising during three further scans at −9 V (scans 7–9).

**Literature.** Not needed for the observation. The polarity matters for the mechanism: with the tip grounded and the sample (LSMO) at −9 V, LSMO is the cathode and the tip side the anode. An oxygen-evolution (oxidation) reaction at the LSMO/YHO interface, as proposed on p. 11, needs LSMO to be the anode, as in the oxygen-migration polarity of [C-001].

**Alternatives.** If the slow-scan direction ran so that the lower half of 2E was recorded last, the onset lies within scan 5 at −9 V. Either way the onset is not at +9 V.

**Standard practice.** P-16, P-18, P-24: biased-tip experiments normally separate the two polarities (e.g. a series at one polarity only), since the electrochemistry differs between them.

**Strongest reading.** Roughening starts at |V| = 9 V, first during a −9 V scan, increases sharply in the following +9 V scan, and continues at −9 V.

**Severity (Phase 7).** Lowered from Major to Minor: the largest jump (Fig. 2H, ≈3.1 → ≈15.3 Å) is in the +9 V scan 6, and the conclusions use the 9 V threshold magnitude (p. 6), not the onset polarity, which E-06 weighs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A, Fig. 2E, Fig. 2H, p. 6
- **Would settle it:** unipolar biased-scan series (−9 V only and +9 V only) on fresh areas of the leaky film, with the slow-scan direction stated
- **Summary:** Fig. 2E shows roughening during the −9 V scan 5, not first at +9 V; the polarity at onset bears on the proposed interfacial reaction.

### B-02: Roughness from ~2 Å to ~1.5 nm

**Claim (verbatim).** "with the surface roughness rising sharply from ~2 Å to ~1.5 nm. The roughness continues to increase with subsequent scans under bias." (p. 6)

**Internal evidence.** Fig. 2H reads 1.2 ± 0.1 Å for scans 1–4, 15.3 Å at scan 6, then 17.5, 20.5 and 22.5 Å. The sharp rise to ≈1.5 nm and the continued increase are as stated. The starting value is ≈1.2 Å, not ~2 Å (the 2.4 Å of Fig. 1D is a different measurement). How RMS was computed (area, flattening) is not stated (P-9).

**Literature.** Not needed.

**Alternatives.** Saturation of the topography colour scale does not affect RMS values computed from the data.

**Standard practice.** P-9: the RMS definition and flattening would normally be given.

**Strongest reading.** RMS rises from ≈1.2 Å to ≈15 Å between scans 4 and 6 and to ≈22 Å by scan 9.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2H
- **Would settle it:** the RMS values tabulated with the analysis area and flattening
- **Summary:** The rise to ~1.5 nm and further increase match Fig. 2H; the starting RMS is ≈1.2 Å, not ~2 Å.

### B-03: Leaky devices roughen and blister

**Claim (verbatim).** "In contrast, leaky devices display pronounced surface roughening and blister formation" (Abstract S6, p. 1)

**Internal evidence.** The roughening is shown for one area of bare film "adjacent to a leaky electrode" that was scanned with a biased tip (p. 6; Fig. 2). The blisters are shown in a cross-section of an "electrically scanned leaky region" (Fig. 5C, S7). No capacitor of a leaky film is imaged after P–E cycling, with or without its W electrode removed. The number of scanned areas behind Fig. 2 and of lamellae behind Fig. 5C is not stated (P-20). Against the ferroelectric film, the contrast is clear: there the RMS stays ≤3.6 Å at ±10 V over 14 scans (Fig. 3H), while the leaky film reaches 15–22 Å at ±9 V (B-07).

**Literature.** Tip-driven ionic motion and electrochemical reactions in poor ionic conductors at high field are an established phenomenon [C-006]. The tip geometry differs from a capacitor: ambient surface, water meniscus, and a field concentrated under a ~10–50 nm contact.

**Alternatives.** (i) The tip geometry produces reactions that do not occur under a W electrode (surface electrochemistry with adsorbed water; oxygen exchange with air). Nothing in the paper tests this. (ii) The electric field under the tip is not comparable to that in the devices: 9 V across 7–10 nm is 9–13 MV/cm before tip enhancement, against 6–13 MV/cm in the P–E loops (S2, S5). The two regimes overlap.

**Standard practice.** P-6, P-13, P-14: a device-level claim normally rests on device-level evidence, here imaging of cycled capacitors after electrode removal or cross-sections of cycled capacitors.

**Strongest reading.** On one leaky film, bare-film areas next to leaky electrodes roughen to nanometre scale under ±9 V tip scanning, and a cross-section of such an area shows blister-like interfacial deformation. On one ferroelectric film, the same treatment at up to ±10 V does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** B-01
- **Basis:** paper: Fig. 2, Fig. 5C, Fig. S7, p. 6
- **Would settle it:** AFM and cross-sectional STEM of leaky capacitors after P–E cycling, with the W electrode removed for AFM
- **Summary:** Roughening and blisters are shown for tip-scanned bare film next to leaky electrodes on one film, not for leaky devices.

### B-04: Current localized to actively deforming regions

**Claim (verbatim).** "The corresponding conductive AFM (c-AFM) maps reveal that conductivity (green to yellow regions in Figure 2K, corresponding to 30-50nA current) is localized only within the regions undergoing active deformation during the scan, whereas regions that were roughened in earlier scans no longer exhibit measurable current." (p. 6)

**Internal evidence.** In Fig. 2I the previously unscanned strip is smooth; in 2J, after the full-area scan, it is roughened. In 2K, current appears as sparse horizontal streaks up to ≈55 nA, concentrated inside the strip, with a few isolated spots outside it. The map uses a linear 0 pA–55 nA scale, so "no measurable current" outside the strip means below roughly 1 nA at this display, not below the pA level of Fig. S4. The threshold voltage and polarity used for 2I–K are not stated. Only one such experiment is shown.

**Literature.** Not needed.

**Alternatives.** Loss of current over already-roughened areas could also come from poorer tip contact on a rough surface, or from electrical isolation of blistered (delaminated) film. Neither is excluded, but both still fit the observation as stated.

**Standard practice.** P-7, P-9, P-20: the bias, the current-amplifier range and the number of repeats would normally be stated.

**Strongest reading.** As written, for one experiment, at the sensitivity of a 0–55 nA map.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I–K
- **Summary:** Fig. 2K shows nA-level current only within the strip roughened during that scan, at the sensitivity of a 0–55 nA map.

### B-05: Conduction is transient and diminishes once roughening is complete

**Claim (verbatim).** "Interestingly, this reveals that electrical conduction is transient and "leakage" is spatially correlated (Figure 2I-K) with surface roughening but diminishes once its complete." (p. 6)

**Internal evidence.** This rests on the single map in Fig. 2K (B-04). No current map is shown for the earlier roughening scans (5–9), no repeat scan of the strip at the same bias, and no current-vs-time trace, so "diminishes once its complete" is inferred from areas roughened in earlier scans, not from the same area followed in time. At device level, the leaky capacitor in Fig. S2A shows two overlapping leaky loops, i.e. leakage that persists over repeated cycles.

**Literature.** Not needed.

**Alternatives.** As in B-04: contact loss on rough or delaminated areas would also make current vanish where roughening is complete.

**Standard practice.** P-20: repeating the strip experiment and rescanning the same strip would test transience directly.

**Strongest reading.** In one experiment, nA-level current flowed only where roughening was in progress during that scan, and not over areas roughened earlier.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-04
- **Basis:** paper: Fig. 2K; Fig. S2A
- **Would settle it:** a rescan of the same strip at the same bias with a logarithmic current amplifier, repeated on several areas
- **Summary:** Transience is inferred from one map comparing different areas; it is not followed in time, and device leakage in Fig. S2A persists.

### B-06: Ferroelectric region: weak roughening, no current

**Claim (verbatim).** "In contrast to the leaky region, the surface roughness in this area shows only a weak dependence on the applied sample bias … The roughness as a function of scan number (Figure 3H) shows only a slight increase, from ~1.8 Å to ~3.5 Å. The corresponding conductive AFM maps show no measurable current (Figure S4)." (pp. 6–7)

**Internal evidence.** Fig. 3H reads 1.25 Å at scan 1, 1.37–1.58 Å for scans 2–9, then 1.86, 1.69, 2.24, 2.07 and 3.55 Å for scans 10–14 (±0.03 Å). The endpoint ~3.5 Å matches; the start is ≈1.25 Å, not ~1.8 Å. Fig. S4 shows a featureless map between 0 and 10 pA ("<10 pA"). Its bias is "described in the Methods", but the Methods give none.

**Literature.** Not needed.

**Alternatives.** None needed for the observation.

**Standard practice.** P-16: the S4 bias should be stated.

**Strongest reading.** RMS stays between ≈1.25 and 3.55 Å over 14 scans up to ±10 V, and the current stays below 10 pA under unstated bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3H, Fig. S4
- **Would settle it:** the bias of the S4 map and the tabulated RMS values
- **Summary:** Weak roughening and no current are shown; the quoted starting RMS (~1.8 Å) differs from Fig. 3H (≈1.25 Å) and the S4 bias is not given.

### B-07: Leaky vs ferroelectric comparison

**Claim (verbatim).** "The leaky region exhibits a pronounced increase in roughness … In contrast, the ferroelectric region shows only a modest increase in roughness, remaining confined to the ångström scale even with similar scanning protocol." (p. 7)

**Internal evidence.** The protocols are not the same. The leaky sequence (Fig. 2A) runs ±2, ±5, ±9 V then −9 V ×3, 9 scans in all; the ferroelectric sequence (Fig. 3A) runs ±2/4, ±7, ±8, then ±10 V ×3, 14 scans. Fig. 3I compares them by scan number, so at scans 5–6 the leaky film had ±9 V and the ferroelectric ±7 V. The conclusion survives this: the ferroelectric film reaches −10 V at scan 9 and ±10 V by scan 14 with RMS ≤3.6 Å, at least as hard a treatment as the leaky film's. The green points in Fig. 3I (≈1.85 and 1.7 Å at scans 8–9) do not match Fig. 3H for the same scans (≈1.52 and 1.58 Å) (P-19). This is small, but it means 3I is not a straight replot of 3H. One area per film is shown.

**Literature.** Not needed.

**Alternatives.** Tip condition and humidity on the two days are not stated. Neither would plausibly turn a 10× difference in RMS into none.

**Standard practice.** P-7, P-20: identical protocols and several areas per film would be expected, but the contrast is large enough to stand on what is shown.

**Strongest reading.** As written: the ferroelectric area stays at the ångström scale under an equal or harsher protocol, while the leaky area roughens to >1.5 nm.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** B-02, B-06
- **Basis:** paper: Fig. 2A, 2H, 3A, 3H, 3I
- **Summary:** The ferroelectric area stays at the ångström scale even at ±10 V, so the contrast holds although the protocols differ.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04, B-07
- Registry changes made in this phase: none
