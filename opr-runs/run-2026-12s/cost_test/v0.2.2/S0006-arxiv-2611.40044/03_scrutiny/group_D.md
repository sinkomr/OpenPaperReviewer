# Group D

### D-01: Switching threshold of 3×10^11 A/m²

**Claim (verbatim).** "we have determined that the threshold for switching circulation in large-magnetization modulations of these particular wires is 3 × 10^11 A/m²." (Sec. 3.3, p. 14)

**Internal evidence.** The threshold is said to come from static imaging before and after nanosecond pulses on 'these particular wires', with a pointer to Álvaro Gómez et al. 2022. No static data are shown in the paper. The test current of Fig. 4 is 3.6×10^11 A/m², 20 % above the threshold. The Oersted field at 3×10^11 A/m² for r = 67.5 nm is µ0 J r/2 = 12.7 mT (calculation).

**Literature.** Álvaro Gómez et al. 2022 (C-026, Phys. Rev. B 106, 054433) exists (record confirmed by Crossref) but was not opened; it concerns the micromagnetics of chemical modulations in general, and the threshold for these particular wires may not be in it.

**Alternatives.** A different threshold for this device would change the overdrive and the interpretation of the timing in D-02.

**Standard practice.** The threshold measurement would normally be shown at least as an inset or in a supplement.

**Strongest reading.** The evidence is in material not supplied here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 14
- **Would settle it:** The static before-after images and the switching probability versus current density for the wire of Fig. 4.
- **Summary:** The threshold comes from static data not shown and from a paper not opened.

### D-02: Switching of the modulation circulation within a few hundred picoseconds

**Claim (verbatim).** "This series shows that switching of circulation at the modulation is achieved in a few hundreds of picoseconds (Figure 4)." (Sec. 3.3, p. 14; Fig. 4)

**Internal evidence.** Fig. 4: eight frames, 100 ps apart, 0 to 700 ps, for 3.6×10^11 A/m² (3 ns pulse). Reading the embedded frames (grey levels at the modulation, Phase 7): at 0–200 ps the modulation shows a dark spot above a bright spot, weaker at 200 ps; the contrast is faint at 300 and 400 ps; at 500–700 ps the pair has reversed (bright above, dark below, the dark spot strong), with the same colour scale (±15 %) throughout. The polarity of the spot pair is therefore reversed between the 200 ps and 500 ps frames, i.e. within an interval of at most 300 ps (frame spacing 100 ps). This is consistent with 'a few hundreds of picoseconds'. Three caveats come from the paper itself: (i) the series ends at 700 ps although the pulse lasts 3 ns, and no frame later in the pulse or after it is shown, so the final state is only the 500–700 ps state; (ii) the generator's rise time is 'slightly below a nanosecond' and the current edge at the sample is not shown, so what 'time 0' means and how much of the delay to switching is the edge are not known; (iii) at 3.6 versus 3×10^11 A/m² the current crosses the threshold late in a rise of up to about 1 ns, so the onset may be set by the edge; conversely, if frame 0 is the start of the pulse, the current is still rising when the reversal is complete near 500 ps, and the paper does not say how this fits the static threshold. The statement does not say whether it describes the latency or the duration of switching; the images give an upper bound on the duration (between 200 and 500 ps).

**Literature.** Baumgartner et al. 2017 (C-005) report a pulse rise time of about 150 ps, which makes the switching dynamics visible within a sub-ns pulse; the reviewed paper's edge is slower and unreported at the sample. The companion paper (C-007) shows time-resolved ptychography of coherent circulation reversal at 240 ps steps in a wire of 'similar characteristics'.

**Alternatives.** A slow current edge would delay and spread the observable switching; averaging over pulses with switching-time jitter would blur the transition (D-03) but would not create a reversal that is not there. A thermal assist from heating would shorten the apparent delay (Joule heating of order 15 K, A-08 calculation, is small).

**Standard practice.** A careful time-resolved switching measurement reports the current waveform at the sample next to the images and defines time zero (P-25), and shows the final state from static images (P-6). The first is missing, which limits what 'a few hundreds of picoseconds' means but not that a reversal occurs.

**Strongest reading.** The modulation's circulation contrast reverses between the 200 ps and 500 ps frames after the start of the series, so switching takes at most about 300 ps once it starts; the time from the electrical edge is not defined.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. 3.3 p. 14; C-005; C-007
- **Summary:** The spot-pair polarity reverses between 200 and 500 ps in Fig. 4; time zero and the edge shape are not defined.

### D-03: Hints about the switching mechanism from the contrast change

**Claim (verbatim).** "For instance, the width (measured along the wire axis) and magnitude of the contrast appear smaller during 200 ps, providing hints about the detailed switching mechanism." (Sec. 3.3, p. 14; Fig. 4)

**Internal evidence.** The contrast of the modulation is weak at 300–400 ps (Fig. 4). The text reads the smaller width and magnitude as 'hints about the detailed switching mechanism'. No width or magnitude is quantified.

**Literature.** Not applicable.

**Alternatives.** A stroboscopic image averages many pulses. If the switching time varies from pulse to pulse (thermal activation near threshold, 20 % overdrive), the average passes through a low-contrast state even if each event is sharp. The paper does not separate this from an intrinsic intermediate state. Sec. 3.2 notes non-reproducibility for the DW experiment (p. 12), but Sec. 3.3 does not.

**Standard practice.** A claim about the intermediate state requires evidence that the process is reproducible from pulse to pulse (P-26), for instance a delay scan at a higher overdrive or a switching-probability measurement.

**Strongest reading.** The contrast is low between 300 and 400 ps; whether that is an intermediate magnetic state or averaging over variable switching times is not decided.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Sec. 3.3 p. 14, Sec. 3.2 p. 12
- **Would settle it:** Delay scans at several current densities, and a pulse-to-pulse repeatability test (for instance single-event images or the dependence of the contrast minimum on current).
- **Summary:** The low-contrast interval is visible; its origin (intrinsic state or timing jitter) is not separated, and the sentence is hedged as hints.

### D-04: Real-time dynamics of circulation switching not previously reported

**Claim (verbatim).** "Although switching has been reported for current pulses down to the nanosecond time scale, their real-time dynamics has not been reported so far." (Sec. 3.3, p. 14)

**Internal evidence.** The statement is about the literature. The companion paper that the reviewed paper cites (C-007, End Matter, Fig. 6) shows time-resolved ptychography frames, 240 ps apart, of an ac-excited wire at 3×10^10 and 4.9×10^10 A/m² and says that 'coherent reversal can occur at large current'. That is real-time imaging of circulation reversal in a wire of 'similar characteristics' (its diameter is not stated there), which is not the modulation switching of Fig. 4 but is within 'circulation switching' as the sentence is worded; the preceding sentence of the paper gives a Bloch-point wall and a chemical modulation only as examples ('e.g.'). Schöbitz et al. 2021 (APL 118; arXiv:2102.03067, C-014, not cited by the paper) reports time-resolved STXM of Oersted-field-induced tilting and wall breathing in cylindrical nanowires, which is not switching.

**Literature.** C-006 reports switching of circulation by pulses down to ns without real-time imaging. C-007 and C-014 are as above. I did not search further, so the absence claim cannot be confirmed in full.

**Alternatives.** Not applicable.

**Standard practice.** A statement of novelty should be limited to what the cited literature allows.

**Strongest reading.** The real-time dynamics of circulation switching at a chemical modulation have not been reported before in the sources I opened; time-resolved images of coherent circulation reversal in a plain wire of similar characteristics exist in the companion paper.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.3 p. 14; C-007; C-006; C-014
- **Would settle it:** A literature search for time-resolved imaging of circulation reversal in cylindrical wires and tubes, and the wording narrowed to the modulation case.
- **Summary:** True for modulation switching in the sources opened; the companion paper shows real-time circulation reversal in a plain wire.

### D-05: 30 : 1 advantage of the 8-bunch mode

**Check.** Recomputed: in the 8-bunch mode the period is 147.64 ns (Table 1); a process of about 1 ns sampled evenly across a 147.64 ns period would receive 1/147.64 of the full-filling photons, so the gain in useful photons is 147.64 divided by the fivefold lower total flux (500 mA / 100 mA), 147.64/5 = 29.5, i.e. about 30. This agrees with the paper's 30 : 1, and uses the stated numbers; it is the advantage over a comparison measurement with the same period and 100 % duty, which the paper says it makes with STXM in full filling (Finizio 2018 style) and which a 2D camera cannot do.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed 147.64/5 = 29.5, matching 30 : 1.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
