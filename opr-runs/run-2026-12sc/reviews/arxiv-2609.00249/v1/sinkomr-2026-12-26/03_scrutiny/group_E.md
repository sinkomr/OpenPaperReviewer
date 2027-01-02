# Group E scrutiny

### E-01: Shift restores continuity

**Check.** Figs. 9, 10 and 11 show the staircase removed in the displayed detectors, apart from the transition samples treated next.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in the example timestreams.

### E-02: Gap filling and Fourier artefacts

**Claim (verbatim).** "This procedure avoids the introduction of artificial features in subsequent Fourier analyses, since flagged samples are excluded from the sky projection." (Sec. 4.2, p17)

**Internal evidence.** Fig. 10 shows fills that look like their surroundings. No power spectrum is compared, and exclusion from projection is a separate matter from what the fill does to a Fourier filter; no test shows the latter (P-21).

**Literature.** [36] was sought and not reached [C-009].

**Alternatives.** A wrong offset leaves a step that no gap fill removes; drift inside long gaps.

**Standard practice.** A spectrum before and after, or an injection into clean data.

**Strongest reading.** Filling with matched noise is a sensible way to limit ringing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; Fig. 10
- **Would settle it:** Power spectra of clean data with artificial gaps filled this way.
- **Summary:** No spectral test is shown.

### E-03: Tree stage concentrates amplitudes

**Claim (verbatim).** "In both observing campaigns, the DT-based estimates are more strongly concentrated around the expected amplitude corresponding to a single flux quantum." (Sec. 4.2, p18)

**Internal evidence.** Bar heights read from Fig. 12. 2023: yes (135 against 96 in the peak bin; 83 % against 76 % within 4.2–5.3×10^5). 2025: only the peak bin is higher (98 against 82). Within 4.2–5.3×10^5 there are 227 of 329 with the tree (69 %) and 232 of 312 without (74 %); below 4.0×10^5, 30 with and 22 without. So within the plotted range the 2025 with-tree histogram is broader (interquartile range about 5.6 against 5.3×10^4 ADU, reviewer's interpolation) with a heavier low tail. The two histograms hold different numbers of events (2023: 278 with, 310 without, the latter more than the 291 events of Fig. 7; 2025: 329 and 312), and events outside 0.3–1.0×10^6 are not shown, so they are not a paired comparison and the full tails cannot be compared.

**Literature.** Not needed.

**Alternatives.** A different set of accepted events with and without the tree (P-14).

**Standard practice.** Compare the same events, and give a width.

**Strongest reading.** The tree stage sharpens the 2023 distribution and raises the 2025 peak bin, which is about the range the dashed lines mark as expected (98 against 82). That narrower statement is what the figure establishes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Would settle it:** Paired amplitudes for the same events, with a width statistic per campaign.
- **Summary:** Holds for 2023; in 2025 only the peak bin is higher, and wider windows are not more concentrated.

### E-04: Tree stage improves amplitudes

**Claim (verbatim).** "This refinement significantly improves the robustness of amplitude estimation" (Sec. 5, p21)

**Internal evidence.** For 9 jumps in 4 detectors, z falls in every case (Table 2), and Fig. 11 shows visible residual steps without the tree in TES 56 and TES 255 that vanish with it. Fig. 12 supports a sharper distribution in 2023 but not 2025 (E-03). The baseline for comparison takes the difference of two single samples at the boundaries (p18), which any averaging estimator would beat. The formula that turns tree segments into an amplitude is not given, and slow drifts (TES 56 rises by about 40 ADU/s, read from Fig. 10) would bias a difference of whole-segment means.

**Literature.** No outside estimator is compared; segmentation by recursive splitting is a known family [C-007].

**Alternatives.** A median or mean over fixed windows either side might do as well as the tree (P-19).

**Standard practice.** A truth test and a comparison with a simple windowed-mean estimator are needed for the size of the gain (P-7, P-18). Nine jumps are about 1 % of the 648 events in Figs. 7 and 8.

**Strongest reading.** In the examples shown, level estimation with the tree gives smaller residual steps than two boundary samples.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 2; Figs. 11, 12
- **Would settle it:** Injected jumps of known size, scored for the tree, a windowed mean and boundary samples.
- **Summary:** Gain shown on nine jumps against a weak baseline; 2025 histogram does not show it.

### E-05: z-scores fall

**Check.** All nine rows of Table 2 have a lower z with the tree; the three with z > 2 fall to 0.06, 0.05 and 0.31.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table 2 shows it.

### E-06: Noise not reduced

**Check.** The correction adds constants, which cannot change the standard deviation of a window on one side of a jump. The statement holds by construction; the small differences in Table 2 reflect different window edges, so this is not an independent check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** True by construction.

### E-07: 4000-sample window

**Check.** One window size is used and no dependence on it is shown (P-13). z divides the residual by the per-sample scatter, so z < 0.5 still allows a step of half the noise.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.2; Table 2
- **Would settle it:** R_k for windows from a few hundred to several thousand samples.
- **Summary:** Adequacy of the window is not tested.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03, E-04, E-05
- Registry changes made in this phase: none
