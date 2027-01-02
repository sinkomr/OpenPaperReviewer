# Scrutiny, group C: Embedding-based screening

### C-01: Unsupervised screening

**Claim (verbatim).** "pretrained DINOv3 embeddings, principal component analysis, and clustering screen a complete growth recording to identify candidate visual-state transitions without manually annotated growth states" (Abstract)

**Internal evidence.** Fig. 4 shows two clusters and a single dominant switch at 1006 s in 6,270 frames; 25,078 frames at 14.33 fps is 1750 s, consistent with the stated 1749 s.

**Literature.** Refs. 22 and 38 are the model and toolkit; records match; their text was not needed.

**Alternatives.** A mean-intensity or dark-pixel-fraction trace might find the same step (P-18); that bears on how much the embedding adds, not on whether it found it.

**Standard practice.** More than one recording and a simple baseline would be good to have.

**Strongest reading.** As written, for this recording; 'candidate' is apt.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p. 14
- **Summary:** On the one recording, clustering without labels finds a transition at the growth step.

### C-02: PC1

**Check.** Separation along PC1 is visible; the 66.1 % cannot be recomputed without embeddings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a shows separation along PC1.

### C-03: Transition time

**Check.** Fig. 4b shows one switch near 1006 s and one brief reversal near 1390 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Shown directly.

### C-04: Coincidence with temperature

**Claim (verbatim).** "dominant transition at 1006 s, which coincides with the Zone 2 temperature peak (850 °C)" (Fig. 4 caption)

**Internal evidence.** Fig. S2: ramp ends at about 962 s, plateau to about 1027 s. The body text says, correctly, that the transition coincides with the dwell.

**Literature.** Not applicable.

**Alternatives.** The delay is more naturally tied to sulfur arrival or nucleation incubation than to reaching a temperature; nothing here distinguishes them.

**Standard practice.** Overlay the logged temperature on the cluster trace.

**Strongest reading.** The transition occurs during the 850 °C dwell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2; p. 15
- **Would settle it:** Cluster label and logged temperature on one time axis.
- **Summary:** Zone 2 reached 850 °C at about 962 s; 1006 s lies inside the plateau, some 45 s later.

### C-05: Agreement with segmentation

**Check.** Confirmed from Fig. 3e. The two analyses share the video, so this is a consistency check, not an independent measurement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3e; Fig. 4b
- **Summary:** 1006 s lies between onset near 995 s and the peak rate at 1008 s.

### C-06: Pooling robustness

**Check.** Stated without a figure or table. Stride, number of components and k were not reported as varied, apart from the silhouette scan.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 15
- **Would settle it:** The three label traces in a supplementary figure.
- **Summary:** No data are shown for the comparison.

### C-07: Less manual review

**Claim (verbatim).** "reducing the need for manual review or growth-state annotation" (p. 15)

**Internal evidence.** One recording, one dominant step.

**Literature.** Related precedents are cited for RHEED and video.

**Alternatives.** Illumination or focus changes could also create clusters, which the paper notes (p. 15).

**Standard practice.** Several recordings, including a run without growth (P-4, P-12).

**Strongest reading.** For this video no annotation was needed to locate the growth step.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Would settle it:** Application to further recordings, including a failed growth.
- **Summary:** No annotation was used; a general saving in review is shown on one recording only.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
