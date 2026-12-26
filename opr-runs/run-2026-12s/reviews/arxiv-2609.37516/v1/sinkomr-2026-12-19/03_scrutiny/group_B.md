# Group B: Biased AFM and c-AFM on the leaky film

### B-01: Onset of roughening in the leaky film

**Claim (verbatim).** "upon applying a sample bias of 9 V (scan number 6), a pronounced increase in roughness is observed (Figure 2F-G), with the surface roughness rising sharply from ~2 Å to ~1.5 nm." (pp. 5-6)

**Internal evidence.** Read at 300 dpi, Fig. 2H gives about 1.2, 1.3, 1.2, 1.3 A for scans 1-4, 3.1 A at scan 5, 15.3 A at scan 6, 17.5, 20.5 and 22.5 A at scans 7-9. Fig. 2A gives scan 5 as -9 V and scan 6 as +9 V. Fig. 2E (scan 5, -9 V) already shows the lower half of the image roughened. The text says "No significant change ... up to scan number 5" and puts the onset at +9 V in scan 6. The baseline is about 1.2 A, not "~2 Å". The rise to 15 A at scan 6 agrees with "~1.5 nm".

**Alternatives.** The onset is at the first exposure to 9 V in either polarity; the polarity matters for the proposed reaction (see E-03) and the paper does not say which sign of "sample bias" is meant relative to the polarization or the tip.

**Standard practice.** Report the threshold with the polarity and the number of exposures (P-22, P-28).

**Strongest reading.** Roughening of the leaky film starts during the first exposure to |9| V (scan 5, -9 V) and is complete by scan 6 (+9 V), with RMS roughness rising from about 1.2 A to about 15 A.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A, 2E, 2H; text p. 5
- **Would settle it:** state the onset scan, its bias sign and the baseline roughness consistently in text and figure.
- **Summary:** Roughening is shown, but it starts at scan 5 (-9 V) from a baseline of about 1.2 A, not at +9 V from about 2 A.

### B-02: A previously unscanned region roughens at the threshold bias

**Check.** Fig. 2I-J: the dashed box is smooth in I and roughened like its surroundings after the next scan (J). This shows the roughening is a response to the scan bias and not a one-off event, in one region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2I-J shows the smooth box roughening on rescan at the threshold bias.

### B-03: Current is found only where the surface is changing

**Check.** In Fig. 2K (colour scale 0-55 nA) current appears only inside the dashed box, as sparse horizontal streaks along the fast-scan direction; there is none outside it, where the surface is already rough. The tip is the same in both areas within one frame, so the difference is spatial, not a change in tip state between frames. The streaks cover a small fraction of the box (a few percent by eye) while all of the box roughens (J), so the current is not proportional to the deformation, and the values near 30-50 nA lie against the top of the scale (possible saturation or compliance, not stated). The observation is as described, from one map.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I-K
- **Summary:** Fig. 2K shows current only in the region being roughened; one map, no stated compliance.

### B-04: Size of the roughening

**Check.** Fig. 2H and 3I show RMS roughness rising from about 1.2 A to 15 A at scan 6 and 22.5 A at scan 9, so "from few ångströms to >1.5 nm" holds (15.3 A at scan 6). The colour scale in Fig. 2E-G is +-0.5 nm and saturated, so the RMS value is the only quantitative height information; its scan size and flattening are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2H shows the roughness rising to 15-22 A after the threshold.

### B-05: Conduction is transient and tied to the roughening

**Claim (verbatim).** "this reveals that electrical conduction is transient and “leakage” is spatially correlated (Figure 2I-K) with surface roughening but diminishes once its complete." (p. 6)

**Internal evidence.** One current map (Fig. 2K) from one region, after one repeated scan. It shows that within that frame current is found only where the surface is changing and not where it had already changed. The current is measured by a Pt tip at a point contact, not through a capacitor; the capacitors on the leaky film, by contrast, show persistent strong leakage (9 of 9 leaky, rounded loops with current rising monotonically, Fig. S2A; 5 of 9 moderate devices "remained leaky").

**Literature.** Ref. 34 (C-002) reports conductive filaments from soft breakdown at high field, an ordinary breakdown picture (the review's reading: conduction could end once the filament region is destroyed; ref. 34 does not say so).

**Alternatives.** (1) A roughened or blistered surface changes the tip contact, so that a high contact resistance, not an insulating film, ends the current. (2) A blistered film is mechanically detached from the LSMO, which also stops current. (3) The conducting path is a local breakdown, which fails once the damage is complete. Nothing in the paper separates these from an intrinsic "reversion to an insulating state": no current-voltage curves taken on a roughened spot, no cross-section at a current-free roughened spot, no force or contact information.

**Standard practice.** A transient-conduction claim usually shows the current vs time at a fixed spot, I-V on the damaged area, and a check with a second tip (P-6, P-28).

**Strongest reading.** In one frame, c-AFM current flows only where the surface is roughening and not where it roughened earlier; whether the loss of current reflects the film becoming insulating, the contact changing, or the film detaching is not determined, and there is no evidence about transience in capacitors.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I-K; Fig. S2A; text p. 5; C-002
- **Would settle it:** I-V and current-time records on a roughened spot, a cross-section at a roughened spot that shows no current, and a second tip.
- **Summary:** One frame shows a spatial coincidence of current and roughening; the "transient, insulating once complete" reading is untested against contact and detachment.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-04, B-05
- Registry changes made in this phase: none
